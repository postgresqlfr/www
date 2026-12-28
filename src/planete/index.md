---
title: Planète PostgreSQL
---

# Planète PostgreSQL

Les derniers articles des blogs francophones consacrés à PostgreSQL.

Flux Atom : <https://postgresqlfr.github.io/planete/feed.atom>


## [Traqueur et travailleur bloqué](http://pgphil.ovh)

*pgphil.ovh — 2026/12/28 19:10*

Démonstration d'une fonctionnalité améliorée du traqueur dans l'analyse des verrous : propagation des bloqueurs finaux d'un worker enfant (ici le REPACK decoding worker de PostgreSQL 19) vers la session cliente leader [Lire plus…](http://pgphil.ovh)

## [PostgreSQL Conference Europe 2026](https://www.loxodata.com/post/pgconf-eu-2026-report/)

*www.loxodata.com — 2026/12/22 10:00*

Retour sur la PostgreSQL Conference Europe 2026 Cette année, la PostgreSQL Conference Europe 2026 s’est déroulée à Valencia, en Espagne. Cet événement autour de PostgreSQL rassemble le plus grand nombre de participants en Europe. La liste des conférences est disponible sur le site de l’événement : https://2026.pgconf.eu/. Les supports de présentation, ainsi que les enregistrements vidéo sont également mis à disposition dans la mesure du possible. Les conférences sont réparties dans différentes salles, avec 5 conférences simultanées, dont deux réservées aux sponsors. Nous résumons ici nos notes à propos des présentations auxquelles nous avons assisté. Fonctionnalités Designing a new SQL… [Lire plus…](https://www.loxodata.com/post/pgconf-eu-2026-report/)

## [Plongez dans le monde de CloudNativePG #14 - resourcesUpdateStrategy: inPlace expliqué](https://blog.dalibo.com//2026/12/21/cnpg-14.html)

*blog.dalibo.com — 2026/12/21 07:00*

Lyon, le 21 décembre 2026 CloudNativePG ou comment embarquer un éléphant sur un porte-conteneurs ! Jusqu’ici, la modification des quantités de RAM ou de CPU sur nos Clusters entraînait systématiquement le redémarrage des instances. Depuis la version 1.35 de Kubernetes, une nouvelle fonctionnalité (In-Place Pod Resize) nous permet de limiter ce comportement ! Voyons comment CloudNativePG en tire partie 🔍. Comportement actuel Si vous utilisez CloudNativePG actuellement, vous savez que si un changement survient sur le paramètre requests.cpu ou limits.memory d’un Cluster, les instances de celui-ci doivent redémarrer. L’opérateur fait en sorte de le faire en mode Rolling Update. C’est… [Lire plus…](https://blog.dalibo.com//2026/12/21/cnpg-14.html)

## [Traqueur et verrouillage passé](http://pgphil.ovh/traqueur_19_13.php)

*pgphil.ovh — 2026/12/16 14:35*

Démonstration des fonctionnalités améliorées du traqueur : capacité de diagnostic d'un problème passé quasi identique à celle d'un problème en cours [Lire plus…](http://pgphil.ovh/traqueur_19_13.php)

## [Manuels Dalibo 26.11 : intégration de PostgreSQL 19](https://blog.dalibo.com//2026/12/16/manuels.html)

*blog.dalibo.com — 2026/12/16 07:00*

Saint-Étienne, le 16 décembre 2026 Lors de leur dernière mise à jour, les manuels Dalibo ont intégré PostgreSQL 19. Les voici, toujours en libre accès sous format PDF, ePub et html. Les Manuels Dalibo Administration DBA1 - Administration PostgreSQL : PDF, ePub, html DBA2 - Administration PostgreSQL Avancée : PDF, ePub, html DBA3 - Sauvegarde et Réplication avec PostgreSQL : PDF, ePub, html DBAADM - Administration PostgreSQL pour DBA expérimentés : PDF, ePub, html HAPAT - Haute disponibilité avec PostgreSQL : PDF, ePub, html CNPG1 - PostgreSQL dans Kubernetes avec CloudNativePG : PDF, ePub, html Développement DEV1 - Initiation au… [Lire plus…](https://blog.dalibo.com//2026/12/16/manuels.html)

## [PostgreSQL augmente la fréquence de publication des versions mineures](https://www.loxodata.com/post/pg-release-schedule-update/)

*www.loxodata.com — 2026/12/15 11:00*

Changement dans l’agenda des versions mineures Vous l’avez peut-être remarqué, mais le PGDG (PostgreSQL Global Development Group) vient de procéder à un changement majeur dans son calendrier de sortie des versions mineures. En effet, jusqu’à présent, on pouvait compter sur une version mineure par trimestre, soit quatre versions par année et par version majeure. Dorénavant, il faut compter sur six versions mineures par année, sortant les mois pairs. Cette année le calendrier est le suivant : 11 février 2027 8 avril 2027 10 juin 2027 12 août 2027 14 octobre 2027 9 décembre 2027 Pourquoi ? Le projet PostgreSQL vient… [Lire plus…](https://www.loxodata.com/post/pg-release-schedule-update/)

## [Traqueur et transactions préparées](http://pgphil.ovh/traqueur_19_10.php)

*pgphil.ovh — 2026/12/14 14:15*

Démonstration d'une fonctionnalité améliorée du traqueur, diagnostic d'un blocage (verrouillage) causé par une ou plusieurs transactions préparées [Lire plus…](http://pgphil.ovh/traqueur_19_10.php)

## [La performance de la migration](https://blog.dalibo.com//2026/12/14/performance-migration.html)

*blog.dalibo.com — 2026/12/14 07:00*

Paris, le 14 décembre 2026 Depuis septembre, PostgreSQL Migrator a fait l’objet de plusieurs versions mineures. Deux sujets majeurs de la migration ont grandement progressé : la compatibilité et la performance. Dans cet article, jetons un regard sur le sujet de la performance. Évaluer La performance dépend de beaucoup de facteurs. La structure des tables, le type de la donnée, le traitement à appliquer créent une infinité de possibilités. Avant d’optimiser, il faut identifier les différents scénarios et être capable de reproduire et de mesurer ces scénarios. À ce jour, nous distinguons quatre grands types de tables : Topologie Point… [Lire plus…](https://blog.dalibo.com//2026/12/14/performance-migration.html)

## [Traqueur](http://pgphil.ovh/traqueur_96_01.php)

*pgphil.ovh — 2026/12/13 23:00*

Version v11.00.00-alpha du traqueur pour PostgreSQL 15 à 19. Première version réalisée avec l'assistance de Qwen2.5-7B en local et de Google Gemini (code IA revu et validé pas à pas). Partitionnement natif systématique en mode batch, repository restreint JSON et rapport offline notamment pour les standby, ajout de blockers\_gid. [Lire plus…](http://pgphil.ovh/traqueur_96_01.php)

## [Détection de la corruption avec pgBackRest](http://pgphil.ovh/detection_corruption_pgbackrest_19_01.php)

*pgphil.ovh — 2026/12/07 12:15*

\2.60+ : un contournement pour sortir en erreur n'est plus nécessaire, démonstration. [Lire plus…](http://pgphil.ovh/detection_corruption_pgbackrest_19_01.php)

## [Traqueur, verrouillage et mise à jour à chaud (DDL)](http://pgphil.ovh/traqueur_17_01.php)

*pgphil.ovh — 2026/11/28 12:45*

Un cas d'usage du traqueur : diagnostiquer un blocage lors d'une mise à jour applicative (DDL) à chaud, quelques conseils pour y remédier [Lire plus…](http://pgphil.ovh/traqueur_17_01.php)

## [Retour sur le DevFest Toulouse 2026](https://www.loxodata.com/post/devfest-toulouse-2026/)

*www.loxodata.com — 2026/11/23 15:00*

Le DevFest Toulouse 2026, organisé par le GDG Toulouse, s’est tenu le jeudi 19 novembre au centre de congrès Diagora à Labège, dans l’Est Toulousain. Il y avait cette année huit salles en parallèle pour offrir des conférences sur des sujets techniques variés allant des langages de programmation, aux méthodes de développement, à l’infrastructure, au frontend et l’IA, ainsi que des ateliers. La salle des sponsors et communautés était bien garnie, notamment avec l’arrivée du Toulouse PostgreSQL User Group. Les conférences Comme toujours, il faut faire des choix dans la pléthore de conférences offertes. Pour la liste complète, je vous… [Lire plus…](https://www.loxodata.com/post/devfest-toulouse-2026/)

## [PostgreSQL 19](https://www.loxodata.com/post/postgresql-19/)

*www.loxodata.com — 2026/11/20 14:30*

Sortie de PostgresQL 19 Le PostgreSQL Global Development Group annonce le 19 novembre 2026 la publication de PostgreSQL 19, dernière version en date du système de gestion de bases de données open source de référence. L’utilisation de PostgreSQL dans des contextes où il est un élément critique progresse rapidement. PostgreSQL 19 répond à cette demande en simplifiant à la fois l’administration et les tâches de développement pour des charges de travail à grande échelle. Cette version introduit la commande REPACK (CONCURRENTLY) pour que les utilisateurs puissent optimiser les tables pour leur charge de travail courante sans interrompre les opérations en… [Lire plus…](https://www.loxodata.com/post/postgresql-19/)

## [Conversion avancée avec PostgreSQL Migrator](https://blog.dalibo.com//2026/11/18/conversion-avances-pgm.html)

*blog.dalibo.com — 2026/11/18 07:00*

Lille, le 18 novembre 2026 PostgreSQL Migrator est un produit issu des Dalibo Labs avec pour ambition de simplifier drastiquement la conversion et la copie des données vers PostgreSQL. L’outil est devenu depuis moins d’une année, le compagnon indispensable pour les chantiers de modernisation et de transition vers PostgreSQL que nous réalisons pour nos différents clients. Bien que l’outil puisse procéder à de nombreuses conversions de façon autonome, il reste possible de contrôler finement les transformations de composants à l’aide des règles de conversion. Les règles de conversion Un projet de migration est composé de plusieurs fichiers techniques : Les… [Lire plus…](https://blog.dalibo.com//2026/11/18/conversion-avances-pgm.html)

## [PostgreSQL 18.7 et autres correctifs et PostgreSQL 19 en RC2](https://www.loxodata.com/post/postgresql-19-rc2/)

*www.loxodata.com — 2026/11/17 14:30*

Le PGDG (PostgreSQL Global Development Group) a publié une mise à jour de toutes les versions supportées de PostgreSQL, incluant 18.7, 17.12, 16.16, 15.20 et 14.25, ainsi que la seconde Release Candidate de PostgreSQL 19. Cette publication corrige également 52 vulnérabilités de sécurité et plus de 140 bogues reportés dans les mois précédents. Plusieurs correctifs peuvent vous obliger à effectuer des opérations supplémentaires après la mise à jour. Ceux-ci sont décrits en détail ci-dessous. Reportez-vous à la section « Mise à jour » pour plus d’informations sur les opérations à effectuer après la mise à jour. Pour la liste complète… [Lire plus…](https://www.loxodata.com/post/postgresql-19-rc2/)

## [PostgreSQL Anonymizer 3.3 : une mise à jour de sécurité majeure](https://blog.dalibo.com//2026/11/16/postgresql_anonymizer_3.3.html)

*blog.dalibo.com — 2026/11/16 07:00*

Eymoutiers, le 16 novembre 2026 La version 3.3 de PostgreSQL Anonymizer est disponible ! Il s’agit d’une mise à jour de sécurité majeure qui corrige 12 vulnérabilités critiques. Dans certaines circonstances, ces failles pouvaient permettre à un utilisateur d’obtenir les privilèges superutilisateur ou à un rôle masqué de lire les données personnelles qu’il n’est pas censé voir. Nous recommandons à l’ensemble des utilisateurs de mettre à jour leurs instances le plus rapidement possible. 12 vulnérabilités corrigées Ces problèmes de sécurité ont été signalés par Alexander Kukushkin et Ilya Staroverov, que nous remercions chaleureusement pour leur travail et pour la qualité… [Lire plus…](https://blog.dalibo.com//2026/11/16/postgresql_anonymizer_3.3.html)

## [PostgreSQL Hebdo #129](https://sebastien.lardiere.net/blog/index.php/post/2026/11/13/PostgreSQL-Hebdo-129)

*Sébastien Lardière — 2026/11/13 17:44*

Lu ces dernières semaines : Postgres 19: How Our Advice Has Changed Since We Wrote It : PostgreSQL évolue, et les connaissances acquises à propos de bonnes pratiques doivent être remises en cause ; New system views in PostgreSQL 19 : De nouvelles vues dans le catalogue de PostgreSQL, dont une permettant de suivre la vie des tables du point de vue de l'autovacuum ; PostgreSQL system catalog changes across versions : une présentation très bien faite du catalogue de PostgreSQL, en fonction des versions ; Getting Ready for PostgreSQL 19 : article très complet sur les nouveautés de PostgreSQL… [Lire plus…](https://sebastien.lardiere.net/blog/index.php/post/2026/11/13/PostgreSQL-Hebdo-129)

## [PostgreSQL 19 en RC1](https://www.loxodata.com/post/postgresql-19-rc1/)

*www.loxodata.com — 2026/10/20 09:30*

Le PostgreSQL Global Development Group a annoncé la publication de la première Release Candidate de PostgreSQL 19. En tant que Release Candidate, la version de PostgreSQL 19 RC1 sera quasiment identique à la publication initiale de PostgreSQL 19, cependant, des corrections pourront être appliquées avant la mise à disposition de la version finale de PostgreSQL 19. La prochaine mise à jour planifiée pour les versions supportées de PostgreSQL, prévue le 12 novembre 2026, inclura un grand nombre de correctifs. Pour cette raison, l’équipe de publication a décidé d’intégrer ces correctifs dans PostgreSQL 19 avant sa sortie officielle. Cela signifie qu’une… [Lire plus…](https://www.loxodata.com/post/postgresql-19-rc1/)

## [Plongez dans le monde de CloudNativePG #13 - OOM Kill et QoS](https://blog.dalibo.com//2026/10/02/cnpg-13.html)

*blog.dalibo.com — 2026/10/02 07:00*

Lyon, le 2 octobre 2026 CloudNativePG ou comment embarquer un éléphant sur un porte-conteneurs ! Il faut s’attendre à de nombreux changements lorsqu’une instance est déployée dans Kubernetes. L’un d’eux concerne la gestion de la mémoire et plus spécifiquement le mécanisme d’éviction en cas de surconsommation mémoire. Regardons cela de plus près ! Good old days L’installation sur serveur physique et celle sur machine virtuelle étaient, jusqu’à peu, les méthodes privilégiées pour déployer PostgreSQL. Dans la majorité des cas, les machines utilisées étaient, et sont encore, dédiées à nos bases de données. Une machine = une instance PostgreSQL. Le principe… [Lire plus…](https://blog.dalibo.com//2026/10/02/cnpg-13.html)

## [Inspecter un catalogue avec pg\_migrate](https://fljd.in/2026/09/15/inspecter-un-catalogue-avec-pg_migrate/)

*Florent Jardin — 2026/09/15 16:00*

Au cours des dernières années, je me suis engagé à identifier les atouts et faiblesses des outils dédiés à la migration vers PostgreSQL. Plusieurs articles publiés par mes soins ont pavé le chemin vers une direction ambitieuse que j’entreprends depuis 2024 avec mes collègues Étienne Bersac et Pierre-Louis Gonon. … Et la première version stable de PostgreSQL Migrator est sortie le 4 septembre dernier. L’occasion de présenter des fonctionnalités que j’utilise au quotidien et ce qu’elles apportent par rapport aux autres outils. Dans cet article, je souhaite m’attarder sur l’une d’entre elles, particulièrement précieuse pour préparer une migration : le… [Lire plus…](https://fljd.in/2026/09/15/inspecter-un-catalogue-avec-pg_migrate/)
