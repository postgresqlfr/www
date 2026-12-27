# doc

## Historique

Entre 2003 et 2026, la documentation PostgreSQL
était traduite en français par Guillaume Lelarge (gleu) avec
l'aide de contributeurs et contributrices occasionnels.

La chaine de traduction était alors

source anglais (SGML) -- trad --> source français (XML docbook) -- xslt --> HTML

Cette documentation est produite dans un format que l'on va
ici nommer le "format gleu"

## Fonctionnement

La "doc" est composé de 5 à 6 versions incrémentales.
Une nouvelle version est publiée chaque année.



## Conversion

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

Le script `custom/scripts/convert_doc.py` gère la conversion.
Elle est fait une fois lorsqu'une version est archivée
