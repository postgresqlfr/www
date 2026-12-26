# Blog

# Historique

Le section actualité du site était jusqu'ici hébergée dans un
site à part entière ( https://blog.postgressql.fr ) 

Le site fonctionnait

* drupal
* dotclear
* jekyll

## Design actuel

* Le dépot blog.postgresql.fr est abandonné
* Le blog est géré par zensical
* Le blog contient tous les articles parus depuis 2004
* Les anciennes URL ne sont pas respectées
* Le champs `redirect_from` de jekyll sont ignorés et laissés tel quel


## Conversion depuis le format jekyll

* Ajouter un champs date en se basant sur le nom du fichier
