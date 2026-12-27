"""Generate the list of supported PostgreSQL releases for the home page.

Reads versions.json on postgresql.org and writes a Markdown list, newest
major version first, to be included in a box on the home page. The link to
the French documentation is left out until that translation is published.

Usage:  uv run custom/scripts/latest_release.py [output]
"""

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

VERSIONS_URL = "https://www.postgresql.org/versions.json"
OUTPUT = Path(sys.argv[1] if len(sys.argv) > 1 else "src/includes/latest_releases.md")


def fetch_releases():
    """Supported releases as (major, minor) integers, newest first."""
    request = urllib.request.Request(VERSIONS_URL, headers={"User-Agent": "latest_release.py"})
    with urllib.request.urlopen(request, timeout=30) as response:
        versions = json.load(response)
    # Supported versions are all >= 10, so "major" is a plain integer.
    releases = [
        (int(v["major"]), int(v["latestMinor"])) for v in versions if v["supported"]
    ]
    if not releases:
        raise ValueError("no supported version found")
    return sorted(releases, reverse=True)


def has_french_docs(major):
    """False only if docs.postgresql.fr answers 404 for this version."""
    request = urllib.request.Request(
        f"https://docs.postgresql.fr/{major}/",
        headers={"User-Agent": "latest_release.py"},
        method="HEAD",
    )
    try:
        with urllib.request.urlopen(request, timeout=10):
            return True
    except urllib.error.HTTPError as exc:
        return exc.code != 404
    except OSError:  # site unreachable: assume the page exists
        return True


def render(releases):
    lines = []
    for major, minor in releases:
        english = f"https://www.postgresql.org/docs/{major}/"
        if has_french_docs(major):
            docs = f"[Documentation](https://docs.postgresql.fr/{major}/) ([EN]({english}))"
        else:
            docs = f"[Documentation (EN)]({english})"
        lines.append(
            f"* [PostgreSQL {major}.{minor}](https://www.postgresql.org/download/) . {docs}\n"
        )
    return "".join(lines)


def main():
    try:
        releases = fetch_releases()
    except Exception as exc:  # network or parse error
        if OUTPUT.exists():
            print(f"latest_release: cannot read versions ({exc}), keeping {OUTPUT}",
                  file=sys.stderr)
            return 0
        print(f"latest_release: cannot read versions ({exc})", file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(releases), encoding="utf-8")
    print(f"latest_release: wrote {len(releases)} releases to {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
