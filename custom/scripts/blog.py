"""One-off migration of the blog.postgresql.fr posts (Jekyll) to Zensical.

See design/blog.md. The blog.postgresql.fr repository is abandoned: its posts
were converted once with this script and are now kept in this repository,
under src/blog/posts/. This script is not part of the build.

For each Jekyll post <source>/YYYY/_posts/YYYY-MM-DD-slug.md it writes
<output>/YYYY/YYYY-MM-DD-slug.md, identical except for a `date` field added
to the front matter (taken from the file name; Zensical's blog plugin
requires it). Everything else, including `redirect_from`, is left as is.

Usage:  uv run custom/scripts/blog.py <jekyll-repository> [output]
"""

import calendar
import re
import sys
from pathlib import Path

FILENAME_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-.+\.md$")
FRONT_MATTER_RE = re.compile(r"\A---[ \t]*\n(.*?\n)?---[ \t]*\n", re.DOTALL)


def post_date(path):
    """Date from the file name, moved to the month's last day if invalid."""
    year, month, day = (int(x) for x in FILENAME_RE.match(path.name).groups())
    last_day = calendar.monthrange(year, month)[1]
    if day > last_day:
        print(f"blog: {path}: invalid date, using {year}-{month:02}-{last_day}",
              file=sys.stderr)
        day = last_day
    return f"{year}-{month:02}-{day:02}"


def convert(path, output):
    text = path.read_text(encoding="utf-8")
    date = post_date(path)
    match = FRONT_MATTER_RE.match(text)
    if match is None:
        text = f"---\ndate: {date}\n---\n{text}"
    elif re.search(r"^date:", match.group(1) or "", re.MULTILINE):
        pass  # already has a date
    else:
        # Add the date at the end of the front matter (after the opening
        # "---" line when the front matter is empty).
        end = match.end(1) if match.group(1) else text.index("\n") + 1
        text = f"{text[:end]}date: {date}\n{text[end:]}"
    target = output / path.parent.parent.name / path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    source = Path(sys.argv[1])
    output = Path(sys.argv[2] if len(sys.argv) > 2 else "src/blog/posts")
    posts = sorted(p for p in source.glob("*/_posts/*.md") if FILENAME_RE.match(p.name))
    if not posts:
        print(f"blog: no posts found in {source}", file=sys.stderr)
        return 1
    for path in posts:
        convert(path, output)
    print(f"blog: wrote {len(posts)} posts to {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
