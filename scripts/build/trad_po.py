"""Shared by the translation scripts (see design/docs.md): paths, the
segmentation of the DocBook sources, and the order of the PO files.

A segment is the inline content of a block element (<para>, <title>,
<entry>...): its text, with the inline tags. The content of <programlisting>,
<screen>... is not translated.

The PO files are ordered in 3 parts, each with a comment on top: missing
translations, translations to review (fuzzy), done. A maintainer runs it from
time to time, since an entry does not move by itself when it is translated:

Usage:  uv run scripts/build/trad_po.py sort (--all | FILE...)
FILE is the name of a source file without its extension, e.g. advanced.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

import polib

CURRENT = "19"
PREVIOUS = "18"
WORK = Path("_docs_fr")
TRAD = Path("trad")
GLEU = Path("pgdocs_fr/postgresql")
EDIT_URL = "https://github.com/postgresqlfr/www/edit/main/trad/{}.po"


def sources(version):
    return WORK / f"postgres-{version}" / "doc" / "src" / "sgml"


# Elements whose inline content is a segment, or that only hold other blocks.
LEAF = {
    "para", "simpara", "title", "subtitle", "titleabbrev", "term", "entry",
    "member", "refpurpose", "refentrytitle", "attribution", "glossterm",
    "primary", "secondary", "tertiary", "see", "seealso", "glosssee",
    "glossseealso", "citetitle",
}
CONTAINER = {
    "book", "part", "reference", "chapter", "appendix", "preface", "article",
    "sect1", "sect2", "sect3", "sect4", "sect5", "section", "simplesect",
    "refentry", "refsect1", "refsect2", "refsect3", "refsynopsisdiv",
    "refnamediv", "refmeta", "itemizedlist", "orderedlist", "variablelist",
    "varlistentry", "listitem", "simplelist", "table", "informaltable",
    "tgroup", "thead", "tbody", "row", "note", "tip", "warning", "caution",
    "important", "example", "informalexample", "figure", "procedure", "step",
    "substeps", "glosslist", "glossentry", "glossdef", "glossary", "glossdiv",
    "formalpara", "blockquote", "footnote", "mediaobject", "imageobject",
    "calloutlist", "callout", "bibliography", "bibliodiv", "biblioentry",
    "biblioset", "abstract", "partintro", "indexterm", "sidebar",
}
BLOCK = LEAF | CONTAINER
# Their content is kept as it is, untranslated.
VERBATIM = {"programlisting", "screen", "synopsis", "literallayout",
            "cmdsynopsis", "funcsynopsis", "colspec", "spanspec"}

TOKEN_RE = re.compile(
    r"<!--.*?-->|<!\[CDATA\[.*?\]\]>|<\?.*?\?>|<![^>]*>|<[^>]*>|[^<]+", re.DOTALL)
TAG_RE = re.compile(r"<(/?)([A-Za-z][\w.-]*)[^>]*?(/?)>\Z", re.DOTALL)
MARKUP_RE = re.compile(r"<[^>]*>")
ENTITY_RE = re.compile(r"&[\w.-]+;")


@dataclass
class Segment:
    path: tuple     # names of the enclosing block elements
    start: int      # position of the segment in the source
    end: int
    line: int

    def raw(self, source):
        return source[self.start:self.end]

    def msgid(self, source):
        return " ".join(self.raw(source).split())


def segments(source):
    """The segments of a source file, in order."""
    found = []
    stack = []
    run = None       # start of the current inline run
    verbatim = None  # name of the verbatim element we are in, and its depth
    depth = 0

    def flush(position):
        nonlocal run
        if run is not None:
            text = source[run:position]
            start = run + len(text) - len(text.lstrip())
            end = run + len(text.rstrip())
            # Entity references alone (&version;, included files...) are not text.
            plain = ENTITY_RE.sub("", MARKUP_RE.sub("", text))
            if re.search(r"[^\W\d_]", plain):
                found.append(Segment(tuple(stack), start, end,
                                     source.count("\n", 0, start) + 1))
        run = None

    for match in TOKEN_RE.finditer(source):
        token = match.group()
        position = match.start()
        tag = TAG_RE.match(token)
        if verbatim:
            if tag and tag.group(2) == verbatim:
                if tag.group(1):
                    depth -= 1
                    if depth == 0:
                        verbatim = None
                elif not tag.group(3):
                    depth += 1
            continue
        if token.startswith("<!") or token.startswith("<?"):
            flush(position)  # comments, CDATA...: kept out of the segments
            continue
        if tag:
            closing, name, empty = tag.groups()
            if name in VERBATIM:
                flush(position)
                if not empty:
                    verbatim, depth = name, 1
                continue
            if name in BLOCK:
                flush(position)
                if closing:
                    if stack and stack[-1] == name:
                        stack.pop()
                elif not empty:
                    stack.append(name)
                continue
        if run is None:
            if not token.strip():
                continue
            run = position
    flush(len(source))
    return found


def read(path):
    return path.read_text(encoding="utf-8")


ID_RE = re.compile(r'\bid="([^"]+)"')


def po_names():
    """The source files that have a PO file, e.g. advanced, ref/select."""
    return sorted(str(p.relative_to(TRAD).with_suffix("")) for p in TRAD.rglob("*.po"))


def page_owners(root, names):
    """{page: file}: a page belongs to the file that defines its id (the
    stylesheets name the pages after the ids, in lower case)."""
    owner = {}
    for name in names:
        path = root / f"{name}.sgml"
        if path.exists():
            for element_id in ID_RE.findall(read(path)):
                owner.setdefault(f"{element_id.lower()}.html", name)
    # The book itself (postgres.sgml) is the home page of the documentation.
    if "postgres" in names:
        owner["index.html"] = "postgres"
    return owner


def po_path(name):
    return TRAD / f"{name}.po"


MARK = "=" * 70
PARTS = [
    ("1. TRADUCTIONS MANQUANTES",
     "Passages jamais traduits : écrire la traduction dans msgstr."),
    ("2. TRADUCTIONS À RELIRE (fuzzy)",
     "Traduction reprise d'une version précédente, mais le texte anglais a\n"
     "changé depuis. La ligne « #| msgid » montre l'ancien texte anglais :\n"
     "comparer avec msgid, corriger msgstr, puis supprimer la ligne « #, fuzzy »."),
    ("3. TRADUCTIONS TERMINÉES",
     "Rien à faire, sauf pour corriger une traduction."),
]


def part(entry):
    if entry.fuzzy:
        return 1
    return 2 if entry.translated() else 0


def first_line(entry):
    return min((int(line) for _, line in entry.occurrences if line.isdigit()), default=0)


def strip_banner(entry):
    """Remove the banner written by sort_po, keep the translator comments."""
    lines = entry.tcomment.split("\n") if entry.tcomment else []
    if lines and lines[0] == MARK and MARK in lines[1:]:
        lines = lines[lines.index(MARK, 1) + 1:]
    entry.tcomment = "\n".join(lines)


def sort_po(po):
    """Order the entries in 3 parts (missing, fuzzy, done), each in the order
    of the document, with a comment that explains it on top of each part."""
    active = [e for e in po if not e.obsolete]
    obsolete = [e for e in po if e.obsolete]
    for entry in active:
        strip_banner(entry)
    active.sort(key=lambda e: (part(e), first_line(e)))
    seen = set()
    for entry in active:
        index = part(entry)
        if index in seen:
            continue
        seen.add(index)
        title, text = PARTS[index]
        count = sum(1 for e in active if part(e) == index)
        banner = [MARK, f"{title} : {count} passages", text, MARK]
        entry.tcomment = "\n".join(banner + ([entry.tcomment] if entry.tcomment else []))
    po[:] = active + obsolete


def do_sort(name):
    po = polib.pofile(str(po_path(name)), wrapwidth=79)
    sort_po(po)
    po.save()
    counts = [sum(1 for e in po if not e.obsolete and part(e) == i) for i in range(3)]
    print(f"trad: {po_path(name)}: {counts[0]} missing, {counts[1]} fuzzy, {counts[2]} done")


def main():
    if len(sys.argv) < 3 or sys.argv[1] != "sort":
        print(__doc__.split("Usage:")[1].strip(), file=sys.stderr)
        return 2
    try:
        names = sys.argv[2:]
        if names == ["--all"]:
            names = sorted(str(p.relative_to(TRAD).with_suffix("")) for p in TRAD.rglob("*.po"))
        for name in names:
            do_sort(name)
    except OSError as exc:
        print(f"trad: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
