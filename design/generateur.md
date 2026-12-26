# Générateur de site

## Pourquoi Zensical

Le site est construit avec [Zensical](https://zensical.org/), le successeur de
MkDocs développé par l'équipe de Material for MkDocs. C'est un générateur
orienté documentation : navigation, recherche intégrée, table des matières,
encadrés (notes, avertissements) et thème clair/sombre fonctionnent sans
configuration particulière, ce qui correspond bien à un site dont la plus
grande partie est la documentation de PostgreSQL. Son cœur est écrit en Rust
et il met en cache les pages déjà rendues, ce qui le rend rapide : le site
complet, avec les quelque 1 170 pages de la documentation, se construit en
deux minutes environ, et beaucoup moins quand peu de pages changent. Il reste
compatible avec l'écosystème Python-Markdown, ce qui nous permet d'écrire
de petites extensions en Python (`pgdoc_html.py` pour intégrer les pages HTML
de la documentation, avec leur titre et leur table des matières) et des
scripts simples lancés avec uv (`planete.py`).

## Problèmes rencontrés avec Hugo

Hugo, avec le thème Hextra, a été essayé puis abandonné, car chaque étape
demandait de connaître des règles peu intuitives. D'abord, les pages de la
documentation n'étaient tout simplement pas générées, sans aucun message
d'erreur : un fichier `index.md` (au lieu de `_index.md`) transforme un
dossier en « page bundle », et tous les fichiers qu'il contient deviennent
des pièces jointes au lieu d'être des pages. Ensuite, le HTML brut contenu
dans les fichiers Markdown est supprimé par défaut et il faut activer
l'option `markup.goldmark.renderer.unsafe` pour l'afficher. Enfin, une fois
les pages générées, le build prenait près de 9 minutes (530 s) : la barre
latérale d'Hextra reconstruit l'arbre complet du site sur chaque page, soit
un coût qui croît avec le carré du nombre de pages. Il a fallu exclure les
pages de la documentation de la barre latérale par une règle `cascade`
(l'option `hide` seule ne suffisait pas, le menu mobile parcourant toujours
tout le site) pour descendre à 43 s, au prix de la navigation. Ces réglages,
découverts un à un en lisant le code du theme hextra, ont conduit à préférer
zensical qui marche directemet, sans configuration avancée et a un propose
thème par défaut fonctionnel. 
