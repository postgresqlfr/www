"""Python-Markdown extension: keep only the <body> content of raw HTML pages.

The PostgreSQL docs in src/docs/<version>/ are full DocBook HTML documents
saved as .md. This strips the XML declaration, DOCTYPE, <html>, <head> and
<body> wrappers so that only the page content is inserted into the theme.
Pages that are not full HTML documents are left untouched.

It also uses the document's <title> as the page title, and builds the page's
table of contents from its HTML headings (the toc extension only sees
Markdown headings).
"""

import html
import re

from markdown import Extension
from markdown.extensions.toc import nest_toc_tokens
from markdown.postprocessors import Postprocessor
from markdown.preprocessors import Preprocessor

try:
    from zensical.extensions.context import ContextPreprocessor
except ImportError:  # plain Python-Markdown, outside Zensical
    ContextPreprocessor = None

TITLE_RE = re.compile(r"<title\b[^>]*>(.*?)</title>", re.DOTALL | re.IGNORECASE)
BODY_RE = re.compile(r"<body\b[^>]*>(.*?)(?:</body>|\Z)", re.DOTALL | re.IGNORECASE)
WRAPPER_RE = re.compile(
    r"<\?xml[^>]*\?>|<!DOCTYPE[^>]*>|</?html\b[^>]*>|<head\b.*?</head>|</?body\b[^>]*>",
    re.DOTALL | re.IGNORECASE,
)
HEADING_RE = re.compile(r"<h([1-6])\b([^>]*)>(.*?)</h\1>", re.DOTALL | re.IGNORECASE)
ID_ATTR_RE = re.compile(r"\bid=\"([^\"]+)\"")
# The section <div id="..."> that a heading opens, e.g.
# <div class="sect2" id="X"><div class="titlepage"><div><div><h3 ...>
SECTION_ID_RE = re.compile(r'<div\b[^>]*\bid="([^"]+)"[^>]*>(?:\s*<div\b[^>]*>)*\s*$')
# Headings of note/tip/warning boxes are not sections.
ADMONITION_RE = re.compile(
    r'<div class="(?:note|tip|warning|caution|important)"[^>]*>\s*$'
)
ID_LINK_RE = re.compile(r'<a\b[^>]*class="id_link"[^>]*>.*?</a>', re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")


class StripHtmlWrapper(Preprocessor):
    def run(self, lines):
        text = "\n".join(lines)
        if "<html" not in text[:2000] and "</body>" not in text[-200:]:
            return lines
        self.set_title(text)
        match = BODY_RE.search(text)
        if match:
            text = match.group(1)
        text = WRAPPER_RE.sub("", text)
        text = self.build_toc(text)
        return text.strip().split("\n")

    def build_toc(self, text):
        """Collect the section headings for the table of contents, giving an
        id to those that have none. The first heading is the page title and
        is left out."""
        tokens = []
        used = set(ID_ATTR_RE.findall(text))
        out = []
        pos = 0
        first = True
        for match in HEADING_RE.finditer(text):
            level, attrs, inner = match.groups()
            before = text[max(0, match.start() - 300):match.start()]
            if first:
                first = False
                continue
            if ADMONITION_RE.search(before):
                continue
            name = " ".join(html.unescape(TAG_RE.sub("", ID_LINK_RE.sub("", inner))).split())
            if not name:
                continue
            own_id = ID_ATTR_RE.search(attrs)
            section = SECTION_ID_RE.search(before)
            if own_id:
                anchor = own_id.group(1)
            elif section:
                anchor = section.group(1)
            else:
                anchor = f"pgdoc-{len(tokens) + 1}"
                while anchor in used:
                    anchor += "-"
                used.add(anchor)
                out.append(text[pos:match.start()])
                out.append(f'<h{level} id="{anchor}"{attrs}>{inner}</h{level}>')
                pos = match.end()
            tokens.append(
                {
                    "level": int(level),
                    "id": anchor,
                    "name": name,
                    "html": html.escape(name),
                    "data-toc-label": "",
                }
            )
        out.append(text[pos:])
        self.md.pgdoc_toc_tokens = nest_toc_tokens(tokens)
        return "".join(out)

    def set_title(self, text):
        """Use the document's <title> as the page title, unless the page
        already has one from front matter or the nav."""
        match = TITLE_RE.search(text)
        if not match or ContextPreprocessor is None:
            return
        context = ContextPreprocessor.from_markdown(self.md)
        if context is None or context.page.title_override is not None:
            return
        if "title" in context.page.meta:
            return
        title = " ".join(html.unescape(match.group(1)).split())
        if title:
            context.page.title = title
            context.page.rendered_metadata_title = title


class SetToc(Postprocessor):
    """Replace the (empty) table of contents of the toc extension, which
    runs before postprocessors, with the one built from HTML headings."""

    def run(self, text):
        tokens = getattr(self.md, "pgdoc_toc_tokens", None)
        if tokens:
            self.md.toc_tokens = tokens
        return text


class PgDocHtmlExtension(Extension):
    def extendMarkdown(self, md):
        self.md = md
        md.pgdoc_toc_tokens = None
        # Run before Python-Markdown stashes raw HTML blocks (priority 20).
        md.preprocessors.register(StripHtmlWrapper(md), "pgdoc_html", 40)
        md.postprocessors.register(SetToc(md), "pgdoc_toc", 0)
        md.registerExtension(self)

    def reset(self):
        self.md.pgdoc_toc_tokens = None


def makeExtension(**kwargs):
    return PgDocHtmlExtension(**kwargs)
