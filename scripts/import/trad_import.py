"""Create the PO files trad/foo.po (see design/docs.md), once.

For each source file of the current version, the passages are looked for in
the English sources of the previous version and their French translation in
the "format gleu" (gleu/pgdocs_fr), matched by their structure. The passages
whose English text changed are marked fuzzy, except when only their tags
changed: the translation is then adapted.

Usage:  uv run scripts/import/trad_import.py [--force] (--all | FILE...)
FILE is the name of a source file without its extension, e.g. advanced.
"""

import argparse
import difflib
import sys
from pathlib import Path

import polib

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "build"))
from trad_po import (CURRENT, GLEU, MARKUP_RE, PREVIOUS, po_path,  # noqa: E402
                     read, segments, sort_po, sources)

FUZZY_CUTOFF = 0.8


def align(english, french):
    """{English msgid: French text}, the segments being matched by structure."""
    en_source, fr_source = read(english), read(french)
    en, fr = segments(en_source), segments(fr_source)
    matcher = difflib.SequenceMatcher(None, [s.path for s in en], [s.path for s in fr],
                                      autojunk=False)
    pairs = {}
    for block in matcher.get_matching_blocks():
        for i in range(block.size):
            source = en[block.a + i].msgid(en_source)
            pairs.setdefault(source, fr[block.b + i].msgid(fr_source))
    return pairs, len(en)


def retag(old, new, translation):
    """The translation of `old` adapted to `new`, when the two differ only
    by their tags (e.g. <classname> became <structname>); None otherwise."""
    if MARKUP_RE.sub("", old) != MARKUP_RE.sub("", new):
        return None
    old_tags, new_tags = MARKUP_RE.findall(old), MARKUP_RE.findall(new)
    if len(old_tags) != len(new_tags):
        return None
    mapping = {}
    for a, b in zip(old_tags, new_tags):
        if mapping.setdefault(a, b) != b:
            return None  # the same tag became two different ones
    return MARKUP_RE.sub(lambda m: mapping.get(m.group(), m.group()), translation)


SKIP = {"filelist", "postgres-full", "version"}


def all_names():
    """The source files of the current version, e.g. advanced, ref/select."""
    root = sources(CURRENT)
    names = sorted(str(p.relative_to(root).with_suffix("")) for p in root.rglob("*.sgml"))
    return [n for n in names if Path(n).name not in SKIP and Path(n).name != "allfiles"]


def load_memories():
    """{file: {English msgid: French}} for each file of the previous version
    that gleu translated."""
    memories = {}
    root = sources(PREVIOUS)
    for english in sorted(root.rglob("*.sgml")):
        name = str(english.relative_to(root).with_suffix(""))
        french = GLEU / f"{name}.xml"
        if french.exists():
            memories[name], _ = align(english, french)
    return memories


def do_import(name, force, memories, everything):
    """`memories` from load_memories(); `everything` merges them, to find the
    passages that moved to another file (func.sgml was split in func/*.sgml)."""
    target = po_path(name)
    if target.exists() and not force:
        print(f"trad: {target} already exists, skipped (--force to overwrite)")
        return
    # Fuzzy matches are looked for in the same file, or in the file it came from.
    memory = memories.get(name) or memories.get(str(Path(name).parent)) or {}
    source_file = sources(CURRENT) / f"{name}.sgml"
    source = read(source_file)
    po = polib.POFile(wrapwidth=79)
    po.metadata = {
        "Project-Id-Version": f"PostgreSQL {CURRENT}",
        "Language": "fr",
        "MIME-Version": "1.0",
        "Content-Type": "text/plain; charset=UTF-8",
        "Content-Transfer-Encoding": "8bit",
    }
    entries = {}
    keys = list(memory)
    for segment in segments(source):
        msgid = segment.msgid(source)
        occurrence = (f"{name}.sgml", str(segment.line))
        if msgid in entries:
            entries[msgid].occurrences.append(occurrence)
            continue
        entry = polib.POEntry(msgid=msgid, occurrences=[occurrence],
                              comment="/".join(segment.path))
        if msgid in everything:
            entry.msgstr = everything[msgid]
        else:
            close = difflib.get_close_matches(msgid, keys, n=1, cutoff=FUZZY_CUTOFF)
            if close:
                retagged = retag(close[0], msgid, memory[close[0]])
                if retagged:
                    entry.msgstr = retagged
                else:
                    entry.msgstr = memory[close[0]]
                    entry.previous_msgid = close[0]
                    entry.flags.append("fuzzy")
        entries[msgid] = entry
        po.append(entry)
    if not len(po):
        print(f"trad: {name}: nothing to translate, skipped")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    sort_po(po)
    po.save(str(target))
    fuzzy = len(po.fuzzy_entries())
    print(f"trad: {target}: {len(po)} segments, {len(po.translated_entries())} "
          f"translated, {fuzzy} fuzzy")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true", help="overwrite existing PO files")
    parser.add_argument("--all", action="store_true", help="all the source files")
    parser.add_argument("names", nargs="*", metavar="FILE")
    args = parser.parse_args()
    names = all_names() if args.all else args.names
    if not names:
        parser.error("give FILE names or --all")
    try:
        memories = load_memories()
        everything = {}
        for memory in memories.values():
            for msgid, msgstr in memory.items():
                everything.setdefault(msgid, msgstr)
        for name in names:
            do_import(name, args.force, memories, everything)
    except (OSError, ValueError) as exc:
        print(f"trad: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
