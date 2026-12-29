"""Build the translated documentation (see design/docs.md).

Write the French SGML files to _docs_fr/src (from the English sources and
trad/*.po), convert them to HTML with the PostgreSQL stylesheets, then to
Markdown pages in src/docs/<version>. Untranslated passages stay in English,
in red; src/docs/todo.md lists the pages that have some.

Usage:  uv run scripts/build/trad_build.py (--all | FILE...)
FILE is the name of a source file without its extension, e.g. advanced.
"""

import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import polib
from lxml import etree

import gleu_html
from trad_po import (CURRENT, EDIT_URL, LEAF, WORK, page_owners, po_names, po_path, read,
                     segments, sources)

ENGLISH_URL = f"https://www.postgresql.org/docs/{CURRENT}/"
PO_URL = "https://github.com/postgresqlfr/www/blob/main/trad/{}.po"
STYLESHEETS = Path(__file__).resolve().parent / "trad"


def translate(name):
    """The French source, and the number of untranslated segments."""
    source = read(sources(CURRENT) / f"{name}.sgml")
    po = polib.pofile(str(po_path(name)))
    translations = {e.msgid: e.msgstr for e in po.translated_entries()}
    fuzzy = {e.msgid for e in po.fuzzy_entries()}
    out = []
    position = 0
    missing = 0
    for segment in segments(source):
        out.append(source[position:segment.start])
        position = segment.end
        text = translations.get(segment.msgid(source))
        if text:
            out.append(text)
            continue
        missing += 1
        raw = segment.raw(source)
        if segment.path and segment.path[-1] in LEAF:
            # Fuzzy: shown like the others, but counted apart in todo.md.
            role = "untranslated fuzzy" if segment.msgid(source) in fuzzy else "untranslated"
            raw = f'<phrase role="{role}">{raw}</phrase>'
        out.append(raw)
    out.append(source[position:])
    return "".join(out), missing


def generate_tables(src):
    """The tables that the PostgreSQL build generates from its source files
    (see doc/src/sgml/Makefile): error codes, keywords, wait events..."""
    sgml = sources(CURRENT)
    top = sgml.parent.parent.parent
    catalog = top / "src/backend/catalog"
    features = [catalog / "sql_feature_packages.txt", catalog / "sql_features.txt"]
    commands = {
        "features-supported": [sgml / "mk_feature_tables.pl", "YES", *features],
        "features-unsupported": [sgml / "mk_feature_tables.pl", "NO", *features],
        "errcodes-table": [sgml / "generate-errcodes-table.pl",
                           top / "src/backend/utils/errcodes.txt"],
        "keywords-table": [sgml / "generate-keywords-table.pl", sgml],
        "targets-meson": [sgml / "generate-targets-meson.pl", sgml / "targets-meson.txt"],
    }
    for name, command in commands.items():
        with open(src / f"{name}.sgml", "w", encoding="utf-8") as out:
            subprocess.run(["perl", *map(str, command)], stdout=out, check=True)
    # This one writes wait_event_types.sgml in the current directory.
    activity = top / "src/backend/utils/activity"
    subprocess.run(["perl", str((activity / "generate-wait_event_types.pl").resolve()), "--docs",
                    str((activity / "wait_event_names.txt").resolve())],
                   cwd=src, check=True)


def prepare_tree():
    """_docs_fr/src: the English sources, set up for a French build."""
    src = WORK / "src"
    if src.exists():
        shutil.rmtree(src)
    shutil.copytree(sources(CURRENT), src)
    (src / "version.sgml").write_text(
        f'<!ENTITY version "{CURRENT}">\n<!ENTITY majorversion "{CURRENT}">\n')
    generate_tables(src)
    book = read(src / "postgres.sgml")
    book = book.replace('<book id="postgres">', '<book id="postgres" lang="fr">', 1)
    book = book.replace("<title>PostgreSQL &version; Documentation</title>",
                        "<title>Documentation PostgreSQL &version;</title>", 1)
    (src / "postgres.sgml").write_text(book, encoding="utf-8")
    shutil.copy(STYLESHEETS / "pgfr.xsl", src / "pgfr.xsl")
    style = read(src / "stylesheet.xsl")
    chunk = '<xsl:import href="http://docbook.sourceforge.net/release/xsl/current/xhtml/chunk.xsl"/>'
    style = style.replace(chunk, chunk + '\n<xsl:import href="pgfr.xsl"/>', 1)
    (src / "stylesheet.xsl").write_text(style, encoding="utf-8")
    # The speedup stylesheet hardcodes the language of the generated text.
    speedup = read(src / "stylesheet-speedup-common.xsl")
    speedup = speedup.replace('<xsl:template name="l10n.language">en</xsl:template>',
                              '<xsl:template name="l10n.language">fr</xsl:template>', 1)
    (src / "stylesheet-speedup-common.xsl").write_text(speedup, encoding="utf-8")
    return src


def root_id(source):
    match = re.search(r'<(?:chapter|appendix|sect1|refentry|part|preface)\b[^>]*\bid="([^"]+)"',
                      source)
    if not match:
        raise ValueError("no root element with an id")
    return match.group(1)


def html_pages(src, name, rootid=None):
    """Run the stylesheets on the book, or only on the element `rootid`."""
    html = WORK / "html" / name
    if html.exists():
        shutil.rmtree(html)
    html.mkdir(parents=True)
    # The catalog maps the DocBook URLs to the copies stored next to it.
    os.environ["XML_CATALOG_FILES"] = str(STYLESHEETS / "catalog.xml")
    parser = etree.XMLParser(load_dtd=True, attribute_defaults=True, resolve_entities=True,
                             no_network=True, strip_cdata=True)
    params = {"pg.version": CURRENT, "base.dir": f"{html.resolve()}/"}
    if rootid:
        params["rootid"] = rootid
    transform = etree.XSLT(etree.parse(str(src.resolve() / "stylesheet.xsl"), parser))
    # The stylesheets write the pages themselves, in base.dir.
    transform(etree.parse(str(src.resolve() / "postgres.sgml"), parser),
              **{name: etree.XSLT.strparam(value) for name, value in params.items()})
    for message in transform.error_log:
        print(f"trad: {message.message}", file=sys.stderr)
    return {p.name: read(p) for p in sorted(html.glob("*.html"))}


ID_RE = re.compile(r'\bid="([^"]+)"')


def all_names():
    """The source files that have a PO file, e.g. advanced, ref/select."""
    return sorted(str(p.relative_to(Path("trad")).with_suffix("")) for p in Path("trad").rglob("*.po"))


def split_by_file(src, names, pages):
    """{file: {page: HTML}}, see page_owners."""
    owner = page_owners(src, names)
    built = {name: {} for name in names}
    for page, text in pages.items():
        if page in owner:
            built[owner[page]][page] = text
    return built


LINK_RE = re.compile(r'href="([\w.-]+\.html)(#[^"]*)?"')


UNTRANSLATED = 'class="untranslated'
FUZZY = 'class="untranslated fuzzy"'
TODO = gleu_html.DOCS / "todo.md"


def untranslated_banner(name, missing):
    return (f'<div class="admonition warning untranslated-page"><p class="admonition-title">'
            f'Traduction incomplète</p><p>Cette page n\'est pas complètement traduite '
            f'({missing} passages en anglais, en rouge). '
            f'<a href="{EDIT_URL.format(name)}">Proposer une traduction sur GitHub</a>.'
            f'</p></div>\n\n')


def write_pages(name, pages, published):
    """Write the pages, and return [(page, title, untranslated passages)]
    for the pages that are not completely translated."""
    target = gleu_html.DOCS / CURRENT
    target.mkdir(parents=True, exist_ok=True)
    others = gleu_html.pages_by_version()
    others.pop(CURRENT, None)
    versions = {CURRENT: set(published), **others}

    def link(match):
        page, anchor = match.group(1), match.group(2) or ""
        if page in published:
            return match.group(0)
        return f'href="{ENGLISH_URL}{page}{anchor}"'

    todo = []
    for page, text in pages.items():
        text = LINK_RE.sub(link, text)
        line = gleu_html.versions_line(page, CURRENT, versions)
        links = [("solid/globe", "Version originale",
                  gleu_html.ORG_URL.format(version=CURRENT, page=page)),
                 ("brands/github", "Traduction", PO_URL.format(name))]
        md = gleu_html.convert_page(page, text, line, links, CURRENT, EDIT_URL.format(name))
        # Only the pages that show passages in English get the banner.
        missing = text.count(UNTRANSLATED)
        if missing:
            head, sep, body = md.partition("\n---\n\n")
            md = head + sep + untranslated_banner(name, missing) + body
            title = " ".join(html.unescape(gleu_html.TITLE_RE.search(text).group(1)).split())
            fuzzy = text.count(FUZZY)
            todo.append((page, title, missing - fuzzy, fuzzy))
        (target / page.replace(".html", ".md")).write_text(md, encoding="utf-8")
    return todo


def write_todo(todo):
    """src/docs/todo.md: the pages that have passages to translate."""
    missing = sum(t[3] for t in todo)
    fuzzy = sum(t[4] for t in todo)
    lines = [
        "---", "title: Pages à traduire", "---", "",
        "# Pages à traduire", "",
        f"Cette page liste les pages de la [documentation de PostgreSQL {CURRENT}]"
        f"({CURRENT}/index.md) qui contiennent encore des passages en anglais, affichés",
        "en rouge. Elle est mise à jour à chaque publication du site.", "",
    ]
    if not todo:
        lines.append("Toutes les pages sont traduites. Merci à toutes et à tous !")
        TODO.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return
    lines += [
        f"**{len(todo)} pages** à compléter : **{missing} passages à traduire** et "
        f"**{fuzzy} passages à relire**.", "",
        "## Comment participer", "",
        "1. Choisissez une page dans le tableau ci-dessous.",
        "2. Cliquez sur son fichier PO : GitHub l'ouvre dans son éditeur (un compte",
        "   GitHub est nécessaire).",
        "3. En haut du fichier, la partie *TRADUCTIONS MANQUANTES* contient les passages",
        "   à traduire : écrivez la traduction dans la ligne `msgstr`, en gardant les",
        "   balises (`<literal>`, `<xref .../>`...) telles quelles.",
        "4. La partie *TRADUCTIONS À RELIRE* contient les passages dont le texte anglais",
        "   a changé : comparez l'ancien texte (lignes `#|`) et le nouveau (`msgid`),",
        "   corrigez la traduction, puis supprimez la ligne `#, fuzzy`.",
        "5. Proposez la modification : GitHub crée une *pull request*, qui sera relue",
        "   puis intégrée.", "",
        "Pour employer les mêmes termes que le reste de la documentation, appuyez-vous",
        f"sur le [glossaire]({CURRENT}/glossary.md).", "",
        "## Liste des pages", "",
        "| Page | À traduire | À relire | Fichier PO |",
        "| --- | --: | --: | --- |",
    ]
    for name, page, title, page_missing, page_fuzzy in todo:
        md = f"{CURRENT}/{page.replace('.html', '.md')}"
        lines.append(f"| [{title}]({md}) | {page_missing} | {page_fuzzy} | "
                     f"[trad/{name}.po]({EDIT_URL.format(name)}) |")
    TODO.write_text("\n".join(lines) + "\n", encoding="utf-8")


def do_build(names, everything=False):
    src = prepare_tree()
    results = {}
    for name in names:
        french, missing = translate(name)
        (src / f"{name}.sgml").write_text(french, encoding="utf-8")
        results[name] = missing
    if everything:
        # The whole book in one run: much faster than one run per file.
        built = split_by_file(src, names, html_pages(src, "all"))
    else:
        built = {name: html_pages(src, name, root_id(read(src / f"{name}.sgml")))
                 for name in names}
    published = {page for pages in built.values() for page in pages}
    todo = []
    for name in names:
        pages = write_pages(name, built[name], published)
        todo += [(name, *page) for page in pages]
        print(f"trad: {name}: {len(built[name])} pages, {len(pages)} incomplete, "
              f"{results[name]} untranslated segments")
    write_todo(todo)
    print(f"trad: {TODO}: {len(todo)} pages to translate")
    current = gleu_html.DOCS / "current"
    if current.is_symlink() or not current.exists():
        if current.is_symlink():
            current.unlink()
        current.symlink_to(CURRENT)


def main():
    names = sys.argv[1:]
    everything = names == ["--all"]
    if everything:
        names = po_names()
    if not names or names[0].startswith("-"):
        print(__doc__.split("Usage:")[1].strip(), file=sys.stderr)
        return 2
    try:
        do_build(names, everything)
    except (OSError, ValueError, subprocess.CalledProcessError, etree.LxmlError) as exc:
        print(f"trad: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
