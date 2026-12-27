---
title: À propos de PostgreSQL
---

# :fontawesome-solid-circle-info: À propos de PostgreSQL

PostgreSQL est un puissant système de gestion de bases de données
relationnelles-objet, libre et open source, qui utilise et étend le langage
SQL et lui ajoute de nombreuses fonctionnalités permettant de stocker et de
faire évoluer en toute sécurité les charges de travail les plus complexes. Ses
origines remontent à 1986, avec le projet POSTGRES de l'université de
Californie à Berkeley, et il compte aujourd'hui plus de 40 ans de
développement actif.

PostgreSQL s'est forgé une solide réputation grâce à son architecture éprouvée,
sa fiabilité, l'intégrité des données qu'il garantit, la richesse de ses
fonctionnalités, son extensibilité et le dévouement de la communauté open
source qui le développe. Il fonctionne sur tous les principaux systèmes
d'exploitation et, conforme ACID depuis 2001, il est devenu la base de données
relationnelle open source de choix pour de nombreuses personnes et
organisations.

## :fontawesome-solid-list-check: Fonctionnalités

PostgreSQL offre de nombreuses fonctionnalités destinées à aider les
développeurs à construire des applications, les administrateurs à protéger
l'intégrité des données et à bâtir des environnements tolérants aux pannes,
et chacun à gérer ses données, quelle que soit leur volumétrie. En voici un
aperçu :

Types de données
: types primitifs (entier, numérique, chaîne, booléen), structurés (date et
  heure, tableau, intervalle, UUID), documents (JSON/JSONB, XML, clé-valeur
  avec hstore), géométriques (point, ligne, cercle, polygone) et types
  personnalisés.

Intégrité des données
: contraintes `UNIQUE` et `NOT NULL`, clés primaires et étrangères,
  contraintes d'exclusion, verrous explicites et verrous consultatifs.

Concurrence et performance
: indexation (B-tree, multicolonnes, sur expressions, partiels), index
  avancés (GiST, SP-GiST, KNN GiST, GIN, BRIN, filtres de Bloom), planificateur
  et optimiseur de requêtes sophistiqué, MVCC, parallélisation des requêtes,
  partitionnement de tables, compilation JIT des expressions et tous les
  niveaux d'isolation des transactions définis par le standard SQL, y compris
  `SERIALIZABLE`.

Fiabilité et reprise après sinistre
: journalisation des écritures (WAL), réplication asynchrone, synchrone et
  logique, restauration à un instant donné (PITR), serveurs de secours actifs
  et tablespaces.

Sécurité
: authentification (GSSAPI, SSPI, LDAP, SCRAM-SHA-256, certificats…), système
  de contrôle d'accès robuste, sécurité au niveau des colonnes et des lignes,
  authentification multifacteur par certificats.

Extensibilité
: procédures stockées et fonctions dans de nombreux langages (PL/pgSQL,
  Perl, Python, Tcl, et d'autres via des extensions), *foreign data wrappers*
  pour interroger d'autres bases ou flux de données comme des tables locales,
  types et opérateurs personnalisés, et un vaste écosystème d'extensions,
  dont [PostGIS](https://postgis.net) pour les données géospatiales.

Internationalisation et recherche plein texte
: prise en charge des jeux de caractères internationaux, collations ICU,
  collations insensibles à la casse et aux accents, et recherche plein texte.

La [matrice des fonctionnalités](https://www.postgresql.org/about/featurematrix/)
(en anglais) détaille les nouveautés de chaque version.

## :fontawesome-solid-scale-balanced: Conformité aux standards

PostgreSQL s'efforce de respecter le standard SQL, tant que cela ne contredit
pas des fonctionnalités traditionnelles ou ne conduit pas à de mauvais choix
d'architecture. Il prend en charge la grande majorité des fonctionnalités
obligatoires du standard SQL:2023 Core. Aucune base de données relationnelle
n'est aujourd'hui pleinement conforme à ce standard.

## :fontawesome-solid-server: Une base pour toutes les volumétries

PostgreSQL est utilisé aussi bien pour de petites applications que pour des
systèmes critiques à très grande échelle : il existe des clusters en
production gérant plusieurs dizaines de téraoctets de données, et des
systèmes spécialisés gérant des pétaoctets.

## :fontawesome-solid-unlock: Une licence libre

PostgreSQL est distribué sous la
[licence PostgreSQL](https://www.postgresql.org/about/licence/), une licence
libre et permissive proche des licences BSD et MIT. Vous pouvez l'utiliser, le
modifier et le distribuer gratuitement, quel qu'en soit l'usage, y compris
commercial.

## :fontawesome-solid-users: Une communauté mondiale

PostgreSQL n'appartient à aucune entreprise : il est développé par une
communauté mondiale de plus de 1 600 contributeurs, avec plus de 70 groupes
d'utilisateurs locaux et des centaines d'événements dans le monde. En France,
l'association [PostgreSQLFr](asso/index.md) fait vivre la communauté
francophone : traduction de la documentation, organisation du
[PG Day France](https://www.pgday.fr), groupes locaux et [support](support/index.md).

[:fontawesome-solid-book: Lire la documentation](https://docs.postgresql.fr){ .md-button .md-button--primary }
[:fontawesome-solid-download: Télécharger PostgreSQL](https://www.postgresql.org/download/){ .md-button }

*Page inspirée de [About PostgreSQL](https://www.postgresql.org/about/).*
