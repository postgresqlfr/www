
PGDOCS_DIR=pgdocs_fr
PGDOCS_TAG?=master
PGDOCS_URL?=https://github.com/gleu/pgdocs_fr.git

##
## Convertir la doc au format markdown
##

$(PGDOCS_DIR): #: cloner le dépot de doc
	git clone --depth=1 $(PGDOCS_URL)

checkout: $(PGDOCS_DIR) #: mettre à jour le dépot de doc
	# fetch the tags
	git -C $(PGDOCS_DIR) fetch --depth=1 origin +refs/tags/*:refs/tags/*
	# switch to the tag
	git -C $(PGDOCS_DIR) checkout $(PGDOCS_TAG)

SGML2_STYLESHEET?=sgml2md/stylesheet.xsl

# Get all XML files from the postgresql directory and subdirectories
XML_FILES := $(shell find $(PGDOCS_DIR)/postgresql -name '*.xml')

# Transform the list to target .md files in src/docs (preserving directory structure)
MD_FILES := $(patsubst $(PGDOCS_DIR)/postgresql/%,src/docs/%,$(XML_FILES:.xml=.md))

# Convert all docs files
docs: $(MD_FILES)


src/docs/%.md: $(PGDOCS_DIR)/postgresql/%.xml
	@mkdir -p $(dir $@)
	-pandoc -f docbook -t markdown --standalone $^ > $@ 
#	xsltproc -stringparam profile.condition html --xinclude $(SGML2_STYLESHEET) $^ > $@

www/docs/%.md: $(PGDOCS_DIR)/postgresql/%.xml
	xsltproc $(SGML2_STYLESHEET) $^ > $@


##
## Site
## 

.PHONY: site serve planete versions
site: planete versions
	PYTHONPATH=custom/scripts uv run zensical build

serve: planete versions
	PYTHONPATH=custom/scripts uv run zensical serve

planete: #: générer la page Planète et la liste de la page d'accueil depuis le flux Atom
	uv run custom/scripts/planete.py src/planete/index.md 20 src/includes/planete_titles.md 5

versions: #: générer la liste des dernières versions de PostgreSQL pour la page d'accueil
	uv run custom/scripts/latest_release.py src/includes/latest_releases.md

##
## Nettoyage
##


clean:
	rm -fr $(PGDOCS_DIR) site
