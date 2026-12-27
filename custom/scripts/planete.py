"""Generate the Planète pages from the Planète PostgreSQL Atom feed.

Writes two Markdown files, newest entries first:

  - output (src/planete/index.md): the latest `count` entries, each with
    title, author, date, the first words of the article and a "Lire plus…"
    link;
  - titles_output (src/includes/planete_titles.md): only the title, date and
    link of the latest `titles_count` entries, to be included in a box on
    the home page.

Usage:  uv run custom/scripts/planete.py [output] [count] [titles_output] [titles_count]
"""

import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

FEED_URL = "https://postgresqlfr.github.io/planete/feed.atom"
OUTPUT = Path(sys.argv[1] if len(sys.argv) > 1 else "src/planete/index.md")
COUNT = int(sys.argv[2]) if len(sys.argv) > 2 else 20
TITLES_OUTPUT = Path(sys.argv[3] if len(sys.argv) > 3 else "src/includes/planete_titles.md")
TITLES_COUNT = int(sys.argv[4]) if len(sys.argv) > 4 else 5
EXCERPT_WORDS = 100
TIMEZONE = ZoneInfo("Europe/Paris")
NS = {"a": "http://www.w3.org/2005/Atom"}

HEADER = f"""\
---
title: Planète PostgreSQL
---

# Planète PostgreSQL

Les derniers articles des blogs francophones consacrés à PostgreSQL.

Flux Atom : <{FEED_URL}>
"""


class TextExtractor(HTMLParser):
    """Collect the visible text of an HTML fragment."""

    SKIP = {"script", "style", "figcaption"}
    # Block-level tags separate words; inline tags (a, em, code...) do not.
    BLOCK = {
        "address", "article", "aside", "blockquote", "br", "dd", "div", "dl",
        "dt", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header",
        "hr", "img", "li", "ol", "p", "pre", "section", "table", "td", "th",
        "tr", "ul",
    }

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skipping = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skipping += 1
        elif tag in self.BLOCK:
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skipping = max(0, self.skipping - 1)
        elif tag in self.BLOCK:
            self.parts.append(" ")

    def handle_data(self, data):
        if not self.skipping:
            self.parts.append(data)

    def text(self):
        return " ".join("".join(self.parts).split())


def html_to_text(fragment):
    parser = TextExtractor()
    parser.feed(fragment)
    parser.close()
    return parser.text()


def excerpt(text, title, words=EXCERPT_WORDS):
    """First `words` words of the text, without a leading copy of the title."""
    if title and text.lower().startswith(title.lower()):
        text = text[len(title):].lstrip(" :–-")
    tokens = text.split()
    if len(tokens) <= words:
        return " ".join(tokens)
    return " ".join(tokens[:words]).rstrip(",;:.") + "…"


MD_SPECIAL = re.compile(r"([\\`*_\[\]<>|~])")


def md_escape(text):
    """Escape Markdown inline syntax, and block syntax at the start."""
    text = MD_SPECIAL.sub(r"\\\1", text)
    return re.sub(r"^([#+\-=]|\d+[.)])", r"\\\1", text)


def fetch_entries():
    request = urllib.request.Request(FEED_URL, headers={"User-Agent": "planete.py"})
    with urllib.request.urlopen(request, timeout=30) as response:
        root = ET.fromstring(response.read())

    entries = []
    for entry in root.findall("a:entry", NS):
        date = entry.findtext("a:published", None, NS) or entry.findtext(
            "a:updated", None, NS
        )
        link = entry.find("a:link[@rel='alternate']", NS)
        if link is None:
            link = entry.find("a:link", NS)
        title = " ".join(html.unescape(entry.findtext("a:title", "", NS)).split())
        body = entry.findtext("a:summary", "", NS) or entry.findtext(
            "a:content", "", NS
        )
        entries.append(
            {
                "title": title,
                "author": entry.findtext("a:author/a:name", "", NS).strip(),
                "date": datetime.fromisoformat(date.replace("Z", "+00:00")),
                "link": link.get("href") if link is not None else "",
                "excerpt": excerpt(html_to_text(body), title),
            }
        )
    entries.sort(key=lambda e: e["date"], reverse=True)
    return entries


def render(entries):
    blocks = [HEADER]
    for e in entries:
        date = e["date"].astimezone(TIMEZONE).strftime("%Y/%m/%d %H:%M")
        link = e["link"].replace(" ", "%20").replace(")", "%29")
        byline = f"{md_escape(e['author'])} — {date}" if e["author"] else date
        block = [f"## [{md_escape(e['title'])}]({link})", "", f"*{byline}*", ""]
        if e["excerpt"]:
            block.append(f"{md_escape(e['excerpt'])} [Lire plus…]({link})")
        else:
            block.append(f"[Lire plus…]({link})")
        blocks.append("\n".join(block))
    return "\n\n".join(blocks) + "\n"


def render_titles(entries):
    """One line per entry: linked title and date."""
    lines = []
    for e in entries:
        date = e["date"].astimezone(TIMEZONE).strftime("%Y/%m/%d")
        link = e["link"].replace(" ", "%20").replace(")", "%29")
        lines.append(f"* [{md_escape(e['title'])}]({link}) — {date}")
    return "\n".join(lines) + "\n"


def write(path, text, count):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"planete: wrote {count} entries to {path}")


def main():
    try:
        entries = fetch_entries()
    except Exception as exc:  # network or parse error
        if OUTPUT.exists() and TITLES_OUTPUT.exists():
            print(f"planete: cannot read feed ({exc}), keeping {OUTPUT} and {TITLES_OUTPUT}",
                  file=sys.stderr)
            return 0
        print(f"planete: cannot read feed ({exc})", file=sys.stderr)
        return 1
    write(OUTPUT, render(entries[:COUNT]), len(entries[:COUNT]))
    write(TITLES_OUTPUT, render_titles(entries[:TITLES_COUNT]), len(entries[:TITLES_COUNT]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
