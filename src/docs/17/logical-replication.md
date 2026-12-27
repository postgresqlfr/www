---
title: "Chapitre 29. Réplication logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Réplication logique</span><div class="supported-versions">Supported Versions: <a href="../18/logical-replication.html">18</a> / <strong>17</strong> / <a href="../16/logical-replication.html">16</a> / <a href="../15/logical-replication.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="wal-internals.html" title="28.6. Vue interne des journaux de transaction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-publication.html" title="29.1. Publication">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">28.6. Vue interne des journaux de transaction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.1. Publication</td></tr></table></div></div>

## Chapitre 29\. Réplication logique { id="LOGICAL-REPLICATION" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="logical-replication-publication.html">29.1. Publication</a></span></dt><dt><span class="sect1"><a href="logical-replication-subscription.html">29.2. Abonnement</a></span></dt><dd><dl><dt><span class="sect2"><a href="logical-replication-subscription.html#LOGICAL-REPLICATION-SUBSCRIPTION-SLOT">29.2.1. Gestion des slots de réplication</a></span></dt><dt><span class="sect2"><a href="logical-replication-subscription.html#LOGICAL-REPLICATION-SUBSCRIPTION-EXAMPLES">29.2.2. Exemples : Mettre en place la réplication logique</a></span></dt><dt><span class="sect2"><a href="logical-replication-subscription.html#LOGICAL-REPLICATION-SUBSCRIPTION-EXAMPLES-DEFERRED-SLOT">29.2.3. Exemples : Création de slot de réplication différée</a></span></dt></dl></dd><dt><span class="sect1"><a href="logical-replication-failover.html">29.3. Failover en réplication logique</a></span></dt><dt><span class="sect1"><a href="logical-replication-row-filter.html">29.4. Filtres de lignes</a></span></dt><dd><dl><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-RULES">29.4.1. Règles des filtres de lignes</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-RESTRICTIONS">29.4.2. Restrictions de l'expression</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-TRANSFORMATIONS">29.4.3. Transformations d'un UPDATE</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-PARTITIONED-TABLE">29.4.4. Tables partitionnées</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-INITIAL-DATA-SYNC">29.4.5. Synchronisation initiale des données</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-COMBINING">29.4.6. Combiner plusieurs filtres de lignes</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-EXAMPLES">29.4.7. Exemples</a></span></dt></dl></dd><dt><span class="sect1"><a href="logical-replication-col-lists.html">29.5. Listes de colonnes</a></span></dt><dd><dl><dt><span class="sect2"><a href="logical-replication-col-lists.html#LOGICAL-REPLICATION-COL-LIST-EXAMPLES">29.5.1. Exemples</a></span></dt></dl></dd><dt><span class="sect1"><a href="logical-replication-conflicts.html">29.6. Conflits</a></span></dt><dt><span class="sect1"><a href="logical-replication-restrictions.html">29.7. Restrictions</a></span></dt><dt><span class="sect1"><a href="logical-replication-architecture.html">29.8. Architecture</a></span></dt><dd><dl><dt><span class="sect2"><a href="logical-replication-architecture.html#LOGICAL-REPLICATION-SNAPSHOT">29.8.1. Instantané initial</a></span></dt></dl></dd><dt><span class="sect1"><a href="logical-replication-monitoring.html">29.9. Supervision</a></span></dt><dt><span class="sect1"><a href="logical-replication-security.html">29.10. Sécurité</a></span></dt><dt><span class="sect1"><a href="logical-replication-config.html">29.11. Paramètres de configuration</a></span></dt><dd><dl><dt><span class="sect2"><a href="logical-replication-config.html#LOGICAL-REPLICATION-CONFIG-PUBLISHER">29.11.1. Publieurs</a></span></dt><dt><span class="sect2"><a href="logical-replication-config.html#LOGICAL-REPLICATION-CONFIG-SUBSCRIBER">29.11.2. Abonnés</a></span></dt></dl></dd><dt><span class="sect1"><a href="logical-replication-quick-setup.html">29.12. Démarrage rapide</a></span></dt></dl></div><p>
  La réplication logique est une méthode permettant de répliquer des données au
  niveau objet ainsi que les modifications apportées à ces objets, ceci basé sur
  leur identité de réplication (habituellement la clé primaire). L'utilisation
  du terme de <span class="quote">« <span class="quote">réplication logique</span> »</span> est faite en opposition à la
  réplication physique, cette dernière utilisant l'adresse exacte des blocs couplée
  avec une réplication octet par octet. PostgreSQL supporte ces deux méthodes,
  référez-vous à l'article <a class="xref" href="high-availability.html" title="Chapitre 26. Haute disponibilité, répartition de charge et réplication">Chapitre 26</a>. La réplication
  logique permet un contrôle fin des données au niveau de la réplication et de
  la sécurité.
 </p><p>
  La réplication logique utilise un système de
  <em class="firstterm">publication</em> / <em class="firstterm">abonnement</em> avec un
  ou plusieurs <em class="firstterm">abonnés</em> qui s'abonnent à une ou plusieurs
  <em class="firstterm">publications</em> d'un nœud particulier. Les abonnés
  récupèrent les données des publications auxquelles ils sont abonnés et peuvent
  éventuellement renvoyer ces informations, ce qui permet un système de
  réplication en cascade dans le cas de configurations plus complexes.
 </p><p>
  La réplication logique d'une table commence en général en prenant un
  instantané des données sur la base publiée et en le copiant vers la base
  abonnée. Une fois cette étape réalisée, les changements sur la base publiée
  sont envoyés à la base abonnée en temps réel. La base abonnée applique les
  modifications dans le même ordre qu'elles auront été réalisées de façon à ce
  que la cohérence transactionnelle soit garantie pour les publications d'un
  seul abonnement. Cette méthode de réplication porte parfois le nom de
  réplication transactionnelle.
 </p><p>
  Les cas typiques d'utilisation de la réplication logique peuvent être les
  suivants :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Envoyer immédiatement les changements réalisés sur une base de données, ou
     sur un sous-ensemble de ces données, de façon incrémentale à une base de
     données abonnée;
    </p></li><li class="listitem"><p>
     Déclencher des triggers pour des changements spécifiques lorsqu'ils
     apparaissent sur la base de données abonnée ;
    </p></li><li class="listitem"><p>
     Réaliser la consolidation de plusieurs bases de données au sein d'une seule
     (par exemple pour répondre à des problématiques analytiques) ;
    </p></li><li class="listitem"><p>
     Répliquer entre des versions majeures différentes de PostgreSQL ;
    </p></li><li class="listitem"><p>
     Répliquer des instances PostgreSQL sur des plateformes différentes (par
     exemple de Linux à Windows) ;
    </p></li><li class="listitem"><p>
     Donner accès à des données répliquées à différents groupes d'utilisateurs ;
    </p></li><li class="listitem"><p>
     Partager un sous-ensemble de données entre plusieurs bases de données.
    </p></li></ul></div><p>
 </p><p>
  Une base de données abonnée se comporte comme n'importe quelle autre base de
  données d'une instance PostgreSQL et peut être utilisée comme base de données
  de publication pour d'autres base de données en lui définissant ses propres
  publications. Lorsque la base abonnée est considérée comme une base en
  lecture seule par l'application, il ne va pas y avoir de problèmes de conflits.
  D'un autre côté, s'il y a des écritures provenant soit de l'application soit
  d'un autre abonnement sur le même ensemble de tables, des conflits peuvent
  survenir.
 </p></div>
