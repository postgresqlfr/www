---
layout: post
title: "PostgreSQL.fr fait peau neuve"
author: "Damien Clochard"
categories: [Vie du site]
date: 2026-12-29
---

Le site de la communauté francophone de PostgreSQL est en travaux : une
nouvelle version est disponible en **bêta**, et nous avons besoin de vos retours !

<!-- Photo : Sergei Starostin, Pexels (licence Pexels, libre de droits)
     https://www.pexels.com/photo/house-renovation-27134625/ -->
![Un ouvrier rénove la façade d'un bâtiment, debout sur un échafaudage](../../../assets/images/renovation.jpg)

<!-- more -->

## Ce qui change

* **Un seul site** : le wiki, le blog et la documentation, jusqu'ici dispersés
  sur plusieurs sites, sont désormais réunis au même endroit.
* **Un design plus moderne**, plus proche de celui de
  [postgresql.org](https://www.postgresql.org) et mieux adapté aux smartphones.

Cette refonte s'inscrit dans un effort plus large de simplification de la
plateforme PostgreSQL.fr : moins d'outils à maintenir, et des contributions plus
faciles. Tout le contenu est maintenant dans un
[dépôt GitHub unique](https://github.com/postgresqlfr/www).

## Une traduction ouverte à tous

La traduction de la documentation change aussi de fonctionnement. À partir de
PostgreSQL 19, les textes à traduire sont stockés dans des fichiers PO, un
format courant pour la traduction de logiciels. Les passages qui ne sont pas
encore traduits apparaissent en anglais, en rouge, dans les pages du site.

Pour participer, un compte GitHub et un navigateur suffisent :

1. Choisissez une page dans la liste des [pages à traduire](../../../docs/todo.md).
2. Cliquez sur le fichier PO correspondant : il s'ouvre dans l'éditeur de GitHub.
3. Écrivez la traduction dans la ligne `msgstr`, sans modifier les balises.
4. Proposez votre modification : GitHub crée une *pull request*, qui est
   vérifiée automatiquement, puis relue et intégrée.

Même une seule phrase traduite ou relue est utile !

Un immense merci à **Guillaume Lelarge**, qui a porté cette traduction de 2003 à
2026, ainsi qu'à toutes les personnes qui y ont contribué.

## Donnez-nous votre avis

Le site est encore en bêta : certaines pages peuvent être incomplètes ou évoluer
dans les semaines à venir. Une erreur, une remarque, une idée d'amélioration ?

* [Consulter les tickets ouverts](https://github.com/postgresqlfr/www/issues)
* [Ouvrir une nouvelle issue](https://github.com/postgresqlfr/www/issues/new)
