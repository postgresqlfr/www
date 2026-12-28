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

Usage:  uv run scripts/import/convert_doc.py [--force] VERSION...
"""

import argparse
import sys
import zipfile
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "build"))
from trad_po import CURRENT, EDIT_URL, page_owners, po_names, sources  # noqa: E402
from gleu_html import (DOCS, IMAGES, ORG_URL, VERSION_RE, archive_path,  # noqa: E402
                       convert_page, pages_by_version, versions_line)


def read_archive(archive, version, all_pages, owners):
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
                source = ORG_URL.format(version=version, page=path.name)
                links = [("solid/globe", "Version originale", source)]
                # The translation is edited in the PO files of the current
                # version, even for an archived version.
                owner = owners.get(path.name)
                po_edit = EDIT_URL.format(owner) if owner else None
                data = convert_page(info.filename, text, versions, links, version, po_edit).encode("utf-8")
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
    # Needs the sources of the current version (make trad-tools) to find the
    # PO file of each page; without them, the pages have no translation link.
    owners = page_owners(sources(CURRENT), po_names())
    files, pages = read_archive(archive_path(version), version, pages_by_version(), owners)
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
