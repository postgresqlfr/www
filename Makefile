
PGDOCS_DIR=pgdocs_fr
PGDOCS_URL?=https://github.com/gleu/pgdocs_fr.git

##
## Traduction de "format gleu" (gleu/pgdocs_fr), figée en version 18 :
## sert uniquement de mémoire de traduction à make trad-import
##

$(PGDOCS_DIR): #: cloner le dépôt de la traduction de gleu
	git clone --depth=1 $(PGDOCS_URL)

##
## Traduction de la doc (voir design/docs.md)
##

TRAD_DIR=_docs_fr
TRAD_FILES?=--all
PG_URL?=https://github.com/postgres/postgres.git

$(TRAD_DIR)/postgres-%: #: sources SGML de la branche REL_<version>_STABLE
	git clone --depth=1 --branch REL_$*_STABLE --filter=blob:none --sparse $(PG_URL) $@
	git -C $@ sparse-checkout set doc/src/sgml src/backend/catalog src/backend/utils/activity src/include/parser

trad-tools: $(TRAD_DIR)/postgres-19

trad-import: $(PGDOCS_DIR) $(TRAD_DIR)/postgres-18 trad-tools #: créer les fichiers trad/*.po manquants (tous les fichiers sgml)
	uv run scripts/import/trad_import.py --all

trad-sort: #: trier les fichiers trad/*.po (manquantes, fuzzy, terminées), à lancer de temps en temps
	uv run scripts/build/trad_po.py sort $(TRAD_FILES)

TRAD_BASE?=
trad-lint: #: vérifier les fichiers trad/*.po (XML, liens, entités) ; TRAD_BASE=origin/main pour ne voir que les changements
	@if command -v msgfmt >/dev/null; then for f in $$(find trad -name '*.po'); do msgfmt --check-format -o /dev/null $$f || exit 1; done; else echo 'msgfmt absent (paquet gettext) : contrôle syntaxique ignoré'; fi
	uv run scripts/build/trad_lint.py $(if $(TRAD_BASE),--base $(TRAD_BASE)) $(TRAD_FILES)

trad: trad-tools #: construire la doc traduite dans src/docs/19
	uv run scripts/build/trad_build.py $(TRAD_FILES)

##
## Site
## 

.PHONY: site serve planete versions trad trad-import trad-lint trad-sort trad-tools
site: planete versions trad
	uv run zensical build

serve: planete versions trad
	uv run zensical serve

planete: #: générer la page Planète et la liste de la page d'accueil depuis le flux Atom
	uv run scripts/build/planete.py src/planete/index.md 20 src/includes/planete_titles.md 5

versions: #: générer la liste des dernières versions de PostgreSQL pour la page d'accueil
	uv run scripts/build/latest_release.py src/includes/latest_releases.md

##
## Nettoyage
##


clean:
	rm -fr $(PGDOCS_DIR) $(TRAD_DIR) site
