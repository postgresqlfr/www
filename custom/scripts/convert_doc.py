"""Convert an archived PostgreSQL documentation ("format gleu") for Zensical.

Reads src/docs/<version>/pg<version>.zip and writes next to it:

  - one .md file per HTML page: the content of <body>, without the <head>
    and <body> tags. The page <title> goes to the front matter, and the
    section headings (<h2>, <h3>...) become Markdown headings (##, ###...),
    so that Zensical builds the table of contents. A line under the
    breadcrumbs links to the same page in the other versions;
  - the images used by the pages.

The stylesheets are left out: they were loaded by the <head>, and the site
has its own.

The versions are the ones that have an archive in src/docs. When a version is
added or removed, convert all of them again (--force) to update these links.

Usage:  uv run custom/scripts/convert_doc.py [--force] VERSION...
"""

import argparse
import html
import json
import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath

DOCS = Path("src/docs")
VERSION_RE = re.compile(r"\d+(\.\d+)?")
NAVIGATION = '<div class="navfooter">'
IMAGES = {".svg", ".png", ".jpg", ".jpeg", ".gif"}

TITLE_RE = re.compile(r"<title\b[^>]*>(.*?)</title>", re.DOTALL | re.IGNORECASE)
BODY_RE = re.compile(r"<body\b[^>]*>(.*)</body>", re.DOTALL | re.IGNORECASE)


HEADING_RE = re.compile(r"h[1-6]")
ID_LINK_RE = re.compile(r'<a\b[^>]*class="id_link"[^>]*>.*?</a>', re.DOTALL)
TAG_RE = re.compile(r"(<[^>]+>)")
MD_SPECIAL_RE = re.compile(r"([\\`*_{}\[\]#+\-.!|~^=:$])")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "wbr"}
# Their headings ("Note", "Astuce"...) are not section headings.
ADMONITIONS = {"note", "tip", "warning", "caution", "important"}


class Outline(HTMLParser):
    """Find the section headings, and the <div> tags that enclose them.

    `cuts` lists the pieces of the source to take out, in order, as
    (start, end, kind, value): kind is "heading" (value: level, inner HTML),
    "open" (value: the id of the <div>, or None) or "close".
    """

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.line_starts = [0] + [m.end() for m in re.finditer("\n", source)]
        self.stack = []
        self.cuts = []
        self.feed(source)
        self.close()
        if self.stack:
            raise ValueError(f"unclosed <{self.stack[-1]['tag']}>")
        self.cuts.sort(key=lambda cut: cut[0])

    def position(self):
        line, column = self.getpos()
        return self.line_starts[line - 1] + column

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        attrs = dict(attrs)
        start = self.position()
        element = {
            "tag": tag,
            "id": attrs.get("id"),
            "start": start,
            "inner": start + len(self.get_starttag_text()),
            "section": tag == "div" and attrs.get("class") not in ADMONITIONS,
            "split": False,
        }
        if HEADING_RE.fullmatch(tag) and all(e["section"] for e in self.stack):
            for parent in self.stack:
                parent["split"] = True
            element["heading"] = True
        self.stack.append(element)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1]["tag"] != tag:
            raise ValueError(f"unexpected </{tag}>")
        element = self.stack.pop()
        start = self.position()
        end = self.source.index(">", start) + 1
        if element.get("heading"):
            inner = self.source[element["inner"]:start]
            self.cuts.append((element["start"], end, "heading", (int(tag[1]), inner)))
        elif element["split"]:
            self.cuts.append((element["start"], element["inner"], "open", element["id"]))
            self.cuts.append((start, end, "close", None))


def heading_to_markdown(level, inner, anchor):
    """The inline tags are kept, the text between them is escaped."""
    parts = TAG_RE.split(ID_LINK_RE.sub("", inner))
    parts[::2] = [MD_SPECIAL_RE.sub(r"\\\1", part) for part in parts[::2]]
    text = " ".join("".join(parts).split())
    # Leave character references as they were (&#160; and the like).
    text = re.sub(r"&\\#(\w+);", r"&#\1;", text)
    return f"{'#' * level} {text}" + (f' {{ id="{anchor}" }}' if anchor else "")


def body_to_markdown(body):
    """Markdown headings, with the HTML between them in one <div> each."""
    blocks = []
    anchors = []  # ids of the removed <div> tags, not yet placed
    chunk = []

    def flush():
        content = "".join(chunk).strip()
        chunk.clear()
        if content:
            blocks.append(f'<div class="pgContent">{content}</div>')

    def add(text):
        if text.strip():
            chunk.extend(f'<a id="{anchor}"></a>' for anchor in anchors)
            anchors.clear()
        chunk.append(text)

    position = 0
    for start, end, kind, value in Outline(body).cuts:
        add(body[position:start])
        position = end
        if kind == "open" and value:
            anchors.append(value)
        elif kind == "heading":
            # The heading takes the id of the section that it opens.
            anchor = anchors.pop() if anchors else None
            chunk.extend(f'<a id="{other}"></a>' for other in anchors)
            anchors.clear()
            flush()
            blocks.append(heading_to_markdown(*value, anchor))
    add(body[position:])
    flush()
    return "\n\n".join(blocks)


def archive_path(version):
    return DOCS / version / f"pg{version}.zip"


def pages_by_version():
    """{version: names of its HTML pages}, the latest version first."""
    versions = [d.name for d in DOCS.iterdir()
                if VERSION_RE.fullmatch(d.name) and archive_path(d.name).exists()]
    versions.sort(key=lambda v: [int(n) for n in v.split(".")], reverse=True)
    pages = {}
    for version in versions:
        with zipfile.ZipFile(archive_path(version)) as z:
            pages[version] = {PurePosixPath(name).name for name in z.namelist()}
    return pages


def versions_line(page, version, pages):
    """Links to the page in the other versions, where it exists."""
    items = []
    for other, names in pages.items():
        if other == version:
            items.append(f"<strong>{other}</strong>")
        elif page in names:
            items.append(f'<a href="../{other}/{page}">{other}</a>')
    return f'<div class="supported-versions">Supported Versions: {" / ".join(items)}</div>'


def convert_page(name, text, versions=""):
    """Markdown page made from the title and the <body> of an HTML page.

    `versions` goes under the breadcrumbs, just before the navigation table.
    """
    title = TITLE_RE.search(text)
    body = BODY_RE.search(text)
    if not title or not body:
        raise ValueError(f"{name}: no <title> or no <body>")
    title = " ".join(html.unescape(title.group(1)).split())
    try:
        source = body.group(1).replace(NAVIGATION, versions + NAVIGATION, 1)
        content = body_to_markdown(source)
    except ValueError as exc:
        raise ValueError(f"{name}: {exc}") from exc
    # A JSON string is also a valid YAML string.
    return f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n\n{content}\n"


def read_archive(archive, version, all_pages):
    """Files to write, as {file name: bytes}. Nothing is written here, so an
    invalid page leaves the directory untouched."""
    files = {}
    pages = 0
    with zipfile.ZipFile(archive) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            # Only the file name is used: the archive cannot write elsewhere.
            path = PurePosixPath(info.filename)
            suffix = path.suffix.lower()
            if suffix == ".html":
                name = f"{path.stem}.md"
                text = z.read(info).decode("utf-8")
                versions = versions_line(path.name, version, all_pages)
                data = convert_page(info.filename, text, versions).encode("utf-8")
                pages += 1
            elif suffix in IMAGES:
                name, data = path.name, z.read(info)
            else:
                continue
            if name in files:
                raise ValueError(f"{info.filename}: duplicate file name")
            files[name] = data
    if not pages:
        raise ValueError("no HTML page found")
    return files, pages


def convert(version, force):
    directory = DOCS / version
    if not force and any(directory.glob("*.md")):
        raise ValueError(f"{directory} already has .md files, use --force to overwrite")
    files, pages = read_archive(archive_path(version), version, pages_by_version())
    for name, data in files.items():
        (directory / name).write_bytes(data)
    print(f"convert_doc: wrote {pages} pages and {len(files) - pages} images to {directory}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert src/docs/VERSION/pgVERSION.zip to Markdown pages."
    )
    parser.add_argument("versions", nargs="+", metavar="VERSION", help="e.g. 18")
    parser.add_argument("--force", action="store_true", help="overwrite existing pages")
    args = parser.parse_args()

    status = 0
    for version in args.versions:
        if not VERSION_RE.fullmatch(version):
            parser.error(f"invalid version: {version}")
        try:
            convert(version, args.force)
        except (OSError, ValueError, zipfile.BadZipFile) as exc:
            print(f"convert_doc: {version}: {exc}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
