"""Convert a page of the PostgreSQL documentation ("format gleu" HTML, the
output of the DocBook stylesheets) to a Markdown page for Zensical.

The content of <body>, without the <head> and <body> tags. The page <title>
goes to the front matter, and the section headings (<h2>, <h3>...) become
Markdown headings (##, ###...), so that Zensical builds the table of contents.
A line under the breadcrumbs links to the same page in the other versions.
The SQL examples become Markdown code blocks, coloured by Zensical.

Used by scripts/build/trad_build.py and scripts/import/convert_doc.py.
"""

import html
import json
import re
import zipfile
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath

DOCS = Path("src/docs")
VERSION_RE = re.compile(r"\d+(\.\d+)?")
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
        for kind, piece in split_sql(content) if content else []:
            piece = piece.strip()
            if kind == "code":
                blocks.append(piece)
            elif piece:
                blocks.append(f'<div class="pgContent">{piece}</div>')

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


PROGRAMLISTING_RE = re.compile(r'<pre class="programlisting">(.*?)</pre>', re.DOTALL)
# The examples have no language: a block is SQL when it starts with a command.
SQL_START_RE = re.compile(
    r"\s*(--|/\*|(ABORT|ALTER|ANALYZE|BEGIN|CALL|CHECKPOINT|CLOSE|CLUSTER|COMMENT|COMMIT"
    r"|COPY|CREATE|DEALLOCATE|DECLARE|DELETE|DISCARD|DO|DROP|END|EXECUTE|EXPLAIN|FETCH"
    r"|GRANT|IMPORT|INSERT|LISTEN|LOCK|MERGE|MOVE|NOTIFY|PREPARE|REASSIGN|REFRESH|REINDEX"
    r"|RELEASE|RESET|REVOKE|ROLLBACK|SAVEPOINT|SECURITY|SELECT|SET|SHOW|START|TABLE"
    r"|TRUNCATE|UNLISTEN|UPDATE|VACUUM|VALUES|WITH)\b)", re.IGNORECASE)
OPEN_TAG_RE = re.compile(r"<([a-zA-Z][\w-]*)\b[^>]*?(/?)>")
CLOSE_TAG_RE = re.compile(r"</([a-zA-Z][\w-]*)\s*>")


def sql_fence(inner):
    """A Markdown code block, coloured by Zensical (pymdownx.highlight).
    The inline tags (<em class="replaceable">...) are dropped. None when the
    block has to stay in HTML."""
    code = html.unescape(TAG_RE.sub("", inner)).strip("\n")
    # Callouts (id="co....") are anchors that the text links to: kept as HTML.
    if "```" in code or 'id="' in inner:
        return None
    return f"```sql\n{code}\n```"


def split_sql(content):
    """Split an HTML chunk around its SQL examples that are not nested in
    another element, so that they can be Markdown code blocks: a list of
    ("html", text) and ("code", fence)."""
    pieces = []
    position = 0
    depth = 0
    index = 0
    while index < len(content):
        if content.startswith('<pre class="programlisting">', index) and depth == 0:
            match = PROGRAMLISTING_RE.match(content, index)
            fence = SQL_START_RE.match(html.unescape(TAG_RE.sub("", match.group(1)))) \
                and sql_fence(match.group(1))
            if fence:
                pieces.append(("html", content[position:index]))
                pieces.append(("code", fence))
                position = index = match.end()
                continue
        close = CLOSE_TAG_RE.match(content, index)
        opening = None if close else OPEN_TAG_RE.match(content, index)
        if close:
            depth -= 1
            index = close.end()
        elif opening:
            if not opening.group(2) and opening.group(1).lower() not in VOID:
                depth += 1
            index = opening.end()
        else:
            index += 1
    pieces.append(("html", content[position:]))
    return pieces


NAVFOOTER_RE = re.compile(r'<div class="navfooter">.*?</table></div>', re.DOTALL)
NAV_LINK_RE = re.compile(r'<a accesskey="([puhn])" href="([^"]*)"(?: title="([^"]*)")?>')
ICONS = Path(__file__).resolve().parents[2] / ".venv"  # where uv installed the theme
ORG_URL = "https://www.postgresql.org/docs/{version}/{page}"


def icon(name):
    """A Font Awesome icon of the Zensical theme, inline, as the emoji
    extension writes them (class "twemoji")."""
    for svg in ICONS.glob(f"lib/python*/site-packages/zensical_ui/templates/.icons/"
                          f"fontawesome/{name}.svg"):
        code = re.sub(r"<!--.*?-->", "", svg.read_text(encoding="utf-8"), flags=re.DOTALL)
        return f'<span class="twemoji">{code}</span>'
    return ""


def navigation(nav, links):
    """A one-line navigation bar, instead of the table of the stylesheets:
    previous, home, up, the extra `links` [(icon, label, url)], next."""
    found = {key: (href, html.unescape(title or "")) for key, href, title
             in NAV_LINK_RE.findall(nav)}

    def link(key, icon_name, label, css, after=False):
        if key not in found:
            return f'<span class="{css}"></span>'
        href, title = found[key]
        text = html.escape(label or title)
        content = f"{text} {icon(icon_name)}" if after else f"{icon(icon_name)} {text}"
        return f'<a class="{css}" href="{href}" title="{html.escape(title)}">{content}</a>'

    middle = [link("h", "solid/house", "Sommaire", "pg-nav-home"),
              link("u", "solid/arrow-up", "Niveau supérieur", "pg-nav-up")]
    middle += [f'<a class="pg-nav-extra" href="{url}">{icon(name)} {html.escape(label)}</a>'
               for name, label, url in links]
    return ('<nav class="pg-nav">'
            + link("p", "solid/chevron-left", None, "pg-nav-prev")
            + f'<span class="pg-nav-middle">{"".join(middle)}</span>'
            + link("n", "solid/chevron-right", None, "pg-nav-next", after=True)
            + "</nav>")


COMMENT_URL = "https://www.postgresql.org/account/comments/new/{version}/{page}"


def correction(version, page, po_edit=None):
    """The "Proposer une correction" section that ends each page, as the
    "Submit correction" section of postgresql.org."""
    form = COMMENT_URL.format(version=version, page=page)
    items = [
        "<li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la "
        "documentation qui n'est pas correct, qui ne correspond pas à votre expérience "
        "de la fonctionnalité concernée ou qui demande à être précisé, utilisez "
        f'<a href="{form}">ce formulaire</a> pour signaler un problème de '
        "documentation au projet PostgreSQL (en anglais).</li>"]
    if po_edit:
        items.append(
            "<li><strong>Sur la traduction</strong> : si la traduction française est "
            f'fausse, maladroite ou incomplète, <a href="{po_edit}">modifiez le fichier '
            "de traduction</a> sur GitHub.</li>")
    # Not a heading: it stays out of the table of contents.
    return ('<div class="pg-correction"><p class="pg-correction-title">'
            f'Proposer une correction</p><ul>{"".join(items)}</ul></div>')


def convert_page(name, text, versions="", links=(), version=None, po_edit=None):
    """Markdown page made from the title and the <body> of an HTML page.

    `versions` goes under the breadcrumbs, just before the navigation bar;
    `links` are added to it, as [(icon, label, url)]. The bar is repeated at
    the end of the page, followed by the "Proposer une correction" section
    when `version` is given (`po_edit`: the link to edit the translation).
    """
    title = TITLE_RE.search(text)
    body = BODY_RE.search(text)
    if not title or not body:
        raise ValueError(f"{name}: no <title> or no <body>")
    title = " ".join(html.unescape(title.group(1)).split())
    try:
        nav = NAVFOOTER_RE.search(body.group(1))
        bar = navigation(nav.group(0), links) if nav else ""
        source = NAVFOOTER_RE.sub(lambda m: versions + bar, body.group(1), count=1)
        source += bar.replace('class="pg-nav"', 'class="pg-nav pg-nav-bottom"', 1)
        if version:
            source += correction(version, name.rsplit("/", 1)[-1], po_edit)
        content = body_to_markdown(source)
    except ValueError as exc:
        raise ValueError(f"{name}: {exc}") from exc
    # A JSON string is also a valid YAML string.
    return f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n\n{content}\n"
