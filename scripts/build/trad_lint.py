"""Vérifier les fichiers trad/*.po avant fusion d'une pull request.

Pour chaque entrée traduite (non fuzzy), le msgstr doit :
  - être du XML bien formé (une fois enveloppé dans une balise racine) ;
  - garder les mêmes attributs linkend, id et endterm que le msgid
    (sinon lien mort ou erreur xsltproc) ;
  - garder les entités du msgid (&version;, ...) ; en ajouter est permis
    (&nbsp; de la typographie française, par exemple).

Les entités typographiques (&mdash;, &zwsp;, ...) peuvent aussi disparaître.
Les balises de mise en forme (<literal>, <emphasis>, ...) et les url
(Wikipédia en français) peuvent varier : elles ne sont pas vérifiées.

Avec --base REF (en CI : origin/main), seules les entrées dont le msgstr
diffère de celui de REF sont vérifiées : une PR n'est pas bloquée par des
défauts déjà présents.

Usage: trad_lint.py [--base REF] (--all | FICHIER.po...)
"""

import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

import polib

TRAD = Path("trad")
ATTR_RE = re.compile(r'\b(linkend|id|endterm)="([^"]*)"')
ENTITY_RE = re.compile(r"&([\w.#-]+);")
XML_ENTITIES = {"lt", "gt", "amp", "quot", "apos"}
TYPO_ENTITIES = {"nbsp", "mdash", "ndash", "zwsp", "hellip", "laquo", "raquo"}


def attrs(text):
    return Counter(ATTR_RE.findall(text))


def entities(text):
    return Counter(e for e in ENTITY_RE.findall(text) if e not in XML_ENTITIES | TYPO_ENTITIES)


def diff(source, target, allow_extra=False):
    missing = sorted((source - target).elements())
    extra = sorted((target - source).elements())
    parts = []
    if missing:
        parts.append("manquant(s) : " + ", ".join(map(str, missing)))
    if extra and not allow_extra:
        parts.append("en trop : " + ", ".join(map(str, extra)))
    return " ; ".join(parts)


def well_formed(text):
    # Les entités DocBook ne sont pas connues du parseur XML : on les neutralise.
    text = ENTITY_RE.sub(lambda m: m[0] if m[1] in XML_ENTITIES else "_", text)
    try:
        ElementTree.fromstring(f"<x>{text}</x>")
    except ElementTree.ParseError as exc:
        return str(exc)
    return None


def check_entry(entry):
    errors = []
    if message := well_formed(entry.msgstr):
        errors.append(f"XML mal formé ({message})")
    if message := diff(attrs(entry.msgid), attrs(entry.msgstr)):
        errors.append(f"attributs {message}")
    if message := diff(entities(entry.msgid), entities(entry.msgstr), allow_extra=True):
        errors.append(f"entités {message}")
    return errors


def previous(path, base):
    """msgid -> msgstr du fichier dans la révision base (vide s'il n'existait pas)."""
    if base is None:
        return {}
    show = subprocess.run(["git", "show", f"{base}:{path.as_posix()}"],
                          check=False, capture_output=True, text=True)
    if show.returncode:
        return {}
    return {e.msgid: e.msgstr for e in polib.pofile(show.stdout) if not e.fuzzy}


def check_file(path, base=None):
    try:
        po = polib.pofile(str(path))
    except (OSError, ValueError) as exc:
        print(f"{path}: illisible : {exc}")
        return 1
    old = previous(path, base)
    count = 0
    for entry in po:
        if entry.obsolete or entry.fuzzy or not entry.msgstr:
            continue
        if old.get(entry.msgid) == entry.msgstr:
            continue
        for error in check_entry(entry):
            line = f":{entry.linenum}" if entry.linenum else ""
            print(f"{path}{line}: {error}")
            print(f"    msgid: {entry.msgid[:100]}")
            count += 1
    return count


def main():
    args = sys.argv[1:]
    base = None
    if args[:1] == ["--base"] and len(args) > 1:
        base, args = args[1], args[2:]
    if not args:
        print(__doc__.split("Usage:")[1].strip(), file=sys.stderr)
        return 2
    paths = sorted(TRAD.rglob("*.po")) if args == ["--all"] else [Path(a) if a.endswith(".po") else TRAD / f"{a}.po" for a in args]
    errors = sum(check_file(p, base) for p in paths)
    print(f"trad-lint: {len(paths)} fichier(s), {errors} erreur(s)", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
