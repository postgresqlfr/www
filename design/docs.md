# doc

## Historique

Entre 2003 et 2026, la documentation PostgreSQL
était traduite en français par Guillaume Lelarge (gleu) avec
l'aide de contributeurs et contributrices occasionnels.

La chaine de traduction était alors

source anglais (SGML) --(trad)--> source français (XML docbook) --(xslt)--> HTML

Cette documentation est produite dans un format que l'on va
ici nommer le "format gleu"

## Fonctionnement

La "doc" est composé de 5 à 6 versions incrémentales.
Une nouvelle version est publiée chaque année.

La dernière version est nommé 'current'. En décembre 2026, la version current est la version 19

La future version est nommée 'devel'.

Les urls de la docs françaises doivent correspondre à celle de la doc anglais

Par exemples :

* la traduction de https://www.postgresql.org/docs/19/sql-merge.html
* est disponible sur https://www.postgresql.fr/docs/19/sql-merge.html (domaine pas encore actif)

Contrairement à la doc anglaise, on active la coloration syntaxique des blocs SQL.

## Traduction de la branche current

La référence est le dossier ` doc / src / sgml / ` de la branche `REL_19_STABLE`

Pour chaque fichier foo.sgml :

* Un fichier trad/foo.po est créé.
* Il contient les élements à traduire.

une cible `make trad` permet de

* créer les fichiers sgml francisés (`_docs_fr/src/foo.sgml`)
* convertir les fichiers sgml en markdown (`src/docs/19/foo.md`)
* Les items PO non traduits sont laissés en anglais (en rouge)
* Quand une page contient des items non traduits, elle affiche un bandeau indiquant
  qu'elle n'est pas complètement traduite, avec le nombre de passages en anglais et
  un lien vers github pour éditer le fichier foo.po. Les pages entièrement traduites
  n'ont pas de bandeau.
* chaque page comporte un lien vers la page anglaise et un lien vers le fichier PO
  sur github
* générer la page `src/docs/todo.md` qui liste les pages contenant des passages à
  traduire : titre de la page (avec lien), nombre de passages à traduire, nombre de
  passages à relire (fuzzy), lien vers le fichier PO
* Les items PO marqués `fuzzy` (traduction reprise d'une version précédente dont le
  texte anglais a changé) sont traités comme non traduits : affichés en anglais, en
  rouge. Ils sont seulement comptés à part dans `todo.md`, comme passages à relire.

Note : un fichier sgml produit en général plusieurs pages, une par chapitre ou
section (ex : `advanced.sgml` donne `tutorial-advanced.md`, `tutorial-views.md`, ...).
Les pages sont nommées d'après les identifiants DocBook (attribut `id`), comme
sur postgresql.org, pour que les URLs correspondent. Le bandeau "traduction
incomplète" n'est affiché que sur les pages qui contiennent effectivement des
passages non traduits.

un lien symboliquee fait pointer `src/docs/current` vers `src/docs/19`

Les fichiers PO sont découpés en 3 parties, pour qu'un traducteur trouve
directement les passages à traiter sans chercher dans tout le fichier :

1. les traductions manquantes ;
2. les traductions à relire (fuzzy) ;
3. les traductions terminées.

Chaque partie commence par un commentaire qui l'explique. À l'intérieur d'une
partie, les entrées suivent l'ordre du document. Une entrée traduite ne change
pas de partie toute seule : un mainteneur lance de temps en temps `make trad-sort`
pour retrier les fichiers. Ce tri n'est pas fait par `make trad`, pour que le
build ne modifie pas les fichiers versionnés.

La conversion en HTML utilise la bibliothèque python `lxml` (installée par uv).
Les feuilles de style DocBook XSL 1.79.2 et la DTD DocBook XML 4.5 sont copiées
dans `scripts/build/trad/` (voir le fichier `README.md` de ce dossier).

## Vérification des fichiers PO

Chaque pull request qui modifie `trad/*.po` déclenche le workflow
`trad-lint.yml` :

- `msgfmt --check-format` (gettext) vérifie la syntaxe PO ;
- `scripts/build/trad_lint.py` vérifie que chaque msgstr est du XML bien
  formé, garde les `linkend`/`id`/`endterm` du msgid et ses entités
  (`&version;`...). Les balises de mise en forme, les url et les entités
  typographiques (`&nbsp;`, `&mdash;`...) peuvent varier.

En CI, seules les entrées modifiées par la PR sont vérifiées (`--base
origin/main`), pour ne pas bloquer une PR à cause de défauts déjà présents.
En local : `make trad-lint` (tout) ou `make trad-lint TRAD_BASE=origin/main`.

## Import des fichiers PO

Les fichiers PO sont initialisés en comparant les fichiers 

* `doc/src/sgml` dans la branch `REL_18_STABLE` dans le dépot git officiel
* et le dossier  `postgresql` dans la branche main de  https://github.com/gleu/pgdocs_fr/


## Conversion du format gleu

La doc au "format gleu" est disponible dans l'arborescence
du dépot ( e.g. `src/doc/18/pg18.zip` )

Ce format doit être adapté pour être intégré dans le site
produit par zensical.

Pour chaque page (ex: foo.html) :

* La renommer foo.md
* La balise <title> est converti en un champs frontmatter markdown (`title:`)
* supprimer le header <head>
* supprimer le tag <body> et garder le contenu
* Les titres <h2> sont convertis en titre markdown `##`
* garder le tableau de navigation du format gleu
* sous les breadcrumbs, ajouter une ligne `Supported Versions: 18 / 17 / 16 / 15`,
  avec les liens vers foo.html dans les autres version (si la page existe)

Le script `scripts/import/convert_doc.py` gère la conversion.
Elle est fait une fois lorsqu'une version est archivée
