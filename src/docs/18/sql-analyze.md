---
title: "ANALYZE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ANALYZE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-analyze.html">17</a> / <a href="../16/sql-analyze.html">16</a> / <a href="../15/sql-analyze.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterview.html" title="ALTER VIEW"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER VIEW</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-analyze.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-begin.html" title="BEGIN">BEGIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ANALYZE"></a><div class="titlepage"></div><a id="id-1.9.3.46.1" class="indexterm"></a></div>

## <span class="refentrytitle">ANALYZE</span>

<div class="pgContent"><p>ANALYZE — Collecter les statistiques d'une base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ANALYZE [ ( <em class="replaceable"><code>option</code></em> [, ...] ) ] [ <em class="replaceable"><code>table_et_colonnes</code></em> [, ...] ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut valoir :</span>

    VERBOSE [ <em class="replaceable"><code>booléen</code></em> ]
    SKIP_LOCKED [ <em class="replaceable"><code>booléen</code></em> ]
    BUFFER_USAGE_LIMIT <em class="replaceable"><code>taille</code></em>

<span class="phrase">et <em class="replaceable"><code>table_et_colonnes</code></em> est :</span>

    [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
  </pre></div>

## Description { id="id-1.9.3.46.5" }

<div class="pgContent"><p>
   <code class="command">ANALYZE</code> collecte des statistiques sur le contenu des
   tables de la base de données et stocke les résultats dans le catalogue
   système <a class="link" href="catalog-pg-statistic.html" title="52.51. pg_statistic"><code class="structname">pg_statistic</code></a>.
   L'optimiseur de requêtes les utilise pour déterminer les plans d'exécution
   les plus efficaces.
  </p><p>
   Sans une liste de <em class="replaceable"><code>table_et_colonnes</code></em>, <code class="command">ANALYZE</code>
   examine chaque table et vue matérialisée de la base de données courante
   lisible par l'utilisateur courant. Avec cette liste,
   <code class="command">ANALYZE</code> n'examine que les tables de cette liste. Il est
   également possible de donner une liste de noms de colonnes pour une table,
   auquel cas seules les statistiques concernant ces colonnes sont collectées.
  </p></div>

## Paramètres { id="id-1.9.3.46.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">VERBOSE</code></span></dt><dd><p>
      L'affichage de messages de progression est activé au niveau
      <code class="literal">INFO</code>.
     </p></dd><dt><span class="term"><code class="literal">SKIP_LOCKED</code></span></dt><dd><p>
      Précise qu'une commande <code class="command">ANALYZE</code>, quand elle commence à
      travailler sur une relation, ne doit pas attendre la libération de verrous
      en conflit :si une relation ne peut être verrouillée immédiatement et
      sans attente, la relation est ignorée.  Notez que même avec cette option,
      <code class="command">ANALYZE</code> peut se retrouver bloqué en ouvrant les index
      d'une relation, ou en récupérant des échantillons de lignes de partitions,
      de tables héritant d'une autre, et de certains types de tables étrangères.
      Notez aussi que <code class="command">ANALYZE</code> traite habituellement toutes
      les partitions des tables partitionnées demandées, mais il ignorera toutes
      les partitions s'il y a un verrou en conflit sur la table partitionnée.
     </p></dd><dt><span class="term"><code class="literal">BUFFER_USAGE_LIMIT</code></span></dt><dd><p>
      Précise la taille du cache
      (<a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY" title="Stratégie d'accès aux buffers (Buffer Access Strategy">Buffer Access Strategy</a></em></a>)
      utilisé par la commande <code class="command">ANALYZE</code>. Cette taille est
      utilisée pour calculer le nombre de buffers du cache disque de PostgreSQL
      qui seront utilisés dans le cadre de cette stratégie. <code class="literal">0</code>
      désactive l'utilisation d'une <code class="literal">stratégie d'accès aux
      buffers</code>. Quand cette option n'est pas indiquée,
      <code class="command">ANALYZE</code> utilise la valeur provenant de
      <a class="xref" href="runtime-config-resource.html#GUC-VACUUM-BUFFER-USAGE-LIMIT">vacuum_buffer_usage_limit</a>. Des configurations plus
      hautes peuvent permettre d'exécuter <code class="command">ANALYZE</code> plus
      rapidement mais une configuration trop élevée pourraient causer l'éviction
      d'un trop grand nombre de blocs utiles. La valeur minimale est
      <code class="literal">128 ko</code> et la valeur maximale est
      <code class="literal">16 Go</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>booléen</code></em></span></dt><dd><p>
      Indique si l'option sélectionnée doit être activée ou désactivée. Vous
      pouvez écrire <code class="literal">TRUE</code>, <code class="literal">ON</code> ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur <em class="replaceable"><code>booléen</code></em> peut aussi
      être omise, auquel cas <code class="literal">TRUE</code> est supposé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>taille</code></em></span></dt><dd><p>
      Indique une quantité de mémoire en ko. Les tailles peuvent être
      indiquées sous la forme d'une chaîne de caractères contenant la taille
      numérique suivie d'une des unités de mémoire suivantes :
      <code class="literal">B</code> (octets), <code class="literal">kB</code> (kilo-octets),
      <code class="literal">MB</code> (méga-octets), <code class="literal">GB</code> (giga-octets)
      ou <code class="literal">TB</code> (tera-octets).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table à analyser.
      S'il n'est pas spécifié, toutes les tables standards, les tables
      partitionnées et les vues matérialisées dans la base de données courante
      sont analysées (mais pas les tables distantes). foreign tables). Si
      <code class="literal">ONLY</code> est indiqué avant le nom de la table, seule cette
      table est analysée. Si <code class="literal">ONLY</code> n'est pas indiquée, la table
      et ses enfants (héritage) ou partitions sont analysées. En option,
      <code class="literal">*</code> peut être indiquée après le nom de la table pour
      indiquer explicitement que les tables enfants (ou les partitions) sont à
      analyser.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne à analyser. Par défaut, toutes les colonnes le sont.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.46.7" }

<div class="pgContent"><p>
   Quand <code class="literal">VERBOSE</code> est spécifié, <code class="command">ANALYZE</code>
   affiche des messages de progression pour indiquer la table en cours de
   traitement. Diverses statistiques sur les tables sont aussi affichées.
  </p></div>

## Notes { id="id-1.9.3.46.8" }

<div class="pgContent"><p>
   Pour analyser une table, l'utilisateur doit avoir le droit
   <code class="literal">MAINTAIN</code> sur la table.
   Néanmoins, les propriétaires des bases ont le droit
   d'analyser toutes les tables situées dans leur bases, sauf les catalogues
   partagés. <code class="command">ANALYZE</code> ignorera toutes les
   tables pour lesquelles l'utilisateur n'a pas le droit d'analyse.
  </p><p>
   Les tables distantes sont analysées seulement lorsqu'elles sont explicitement
   ciblées. Certains wrappers de données distantes ne supportent pas encore
   <code class="command">ANALYZE</code>. Si le wrapper de la table distante ne supporte
   pas <code class="command">ANALYZE</code>, la commande affiche un message
   d'avertissement et ne fait rien de plus.
  </p><p>
   Dans la configuration par défaut de <span class="productname">PostgreSQL</span>,
   le démon autovacuum (voir <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a>) s'occupe de l'analyse
   automatique des tables lorsqu'elles sont chargées pour la première fois avec
   des données, puis à chaque fois qu'elles sont modifiées via les opérations
   habituelles. Quand l'autovacuum est désactivé,
   il est intéressant de lancer <code class="command">ANALYZE</code> périodiquement ou
   juste après avoir effectué de grosses modifications sur le contenu d'une table.
   Des statistiques à jour aident l'optimiseur à choisir le plan de
   requête le plus approprié et améliorent ainsi la vitesse du traitement
   des requêtes. Une stratégie habituelle pour les bases de données principalement
   en lecture consiste à lancer <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a> et
   <code class="command">ANALYZE</code> une fois par jour, au moment où le serveur est le
   moins sollicité.
   (Cela ne sera pas suffisant en cas de grosse activité en mise à jour.)
  </p><p>
   Lors de l'exécution d'<code class="command">ANALYZE</code>, le paramètre <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié temporairement en
   <code class="literal">pg_catalog, pg_temp</code>.
  </p><p>
   <code class="command">ANALYZE</code> ne requiert qu'un verrou en lecture sur la table
   cible. Il peut donc être lancé en parallèle à d'autres activités non DDL
   sur la table.
  </p><p>
   Les statistiques récupérées par <code class="command">ANALYZE</code> incluent
   habituellement une liste des quelques valeurs les plus communes dans chaque
   colonne et un histogramme affichant une distribution approximative des
   données dans chaque colonne. L'un ou les deux peuvent être omis si
   <code class="command">ANALYZE</code> les juge inintéressants (par exemple, dans une
   colonne à clé unique, il n'y a pas de valeurs communes) ou si le type de
   données de la colonne ne supporte pas les opérateurs appropriés. Il y a plus
   d'informations sur les statistiques dans le <a class="xref" href="maintenance.html" title="Chapitre 24. Planifier les tâches de maintenance">Chapitre 24</a>.
  </p><p>
   Pour les grosses tables, <code class="command">ANALYZE</code> prend aléatoirement
   plusieurs lignes de la table, au hasard, plutôt que d'examiner chaque ligne.
   Ceci permet à des tables très larges d'être examinées rapidement.  Néanmoins,
   les statistiques ne sont qu'approximatives et changent légèrement à chaque
   fois qu'<code class="command">ANALYZE</code> est lancé, même si le contenu réel de la
   table n'a pas changé. Cela peut résulter en de petites modifications dans les
   coûts estimés par l'optimiseur affichés par <a class="link" href="sql-explain.html" title="EXPLAIN"><code class="command">EXPLAIN</code></a>. Dans de rares
   situations, ce non-déterminisme entraîne le choix par l'optimiseur d'un plan
   de requête différent entre deux lancements d'<code class="command">ANALYZE</code>. Afin
   d'éviter cela, le nombre de statistiques récupérées par
   <code class="command">ANALYZE</code> peut être augmenté, comme cela est décrit
   ci-dessous.
  </p><p>
   L'étendue de l'analyse est contrôlée par l'ajustement de la variable de
   configuration <a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a> ou colonne par
   colonne en initialisant la cible des statistiques par colonne avec <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE ... ALTER COLUMN ... SET
   STATISTICS</code></a>. Cette valeur cible initialise le nombre maximum
   d'entrées dans la liste des valeurs les plus communes et le nombre maximum de
   points dans l'histogramme. La valeur cible par défaut est fixée à 100 mais
   elle peut être ajustée vers le haut ou vers le bas afin d'obtenir un bon
   compromis entre la précision des estimations de l'optimiseur, le temps pris
   par <code class="command">ANALYZE</code> et l'espace total occupé dans
   <code class="literal">pg_statistic</code>. En particulier, initialiser la cible des
   statistiques à zéro désactive la collecte de statistiques pour cette colonne.
   Cela peut s'avérer utile pour les colonnes qui ne sont jamais utilisées dans
   les clauses <code class="literal">WHERE</code>, <code class="literal">GROUP BY</code> ou
   <code class="literal">ORDER BY</code> des requêtes puisque l'optimiseur ne fait aucune
   utilisation des statistiques de ces colonnes.
  </p><p>
   La plus grande cible de statistiques parmi les colonnes en cours d'analyse
   détermine le nombre de lignes testées pour préparer les statistiques de la
   table. Augmenter cette cible implique une augmentation proportionnelle du
   temps et de l'espace nécessaires à l'exécution d'<code class="command">ANALYZE</code>.
  </p><p>
   Une des valeurs estimées par <code class="command">ANALYZE</code> est le nombre de
   valeurs distinctes qui apparaissent dans chaque colonne. Comme seul un
   sous-ensemble des lignes est examiné, cette estimation peut parfois être
   assez inexacte, même avec la cible statistique la plus large possible.  Si
   cette inexactitude amène de mauvais plans de requêtes, une valeur plus
   précise peut être déterminée manuellement, puis configurée avec <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE ... ALTER COLUMN ... SET
   (n_distinct = ...)</code></a>.
  </p><p>
   Si la table en cours d'analyse a des enfants en héritage,
   <code class="command">ANALYZE</code> récupère deux ensembles de statistiques : un
   sur les lignes de la table parent seule et un autre incluant les lignes du
   parent et de tous les enfants. Le deuxième ensemble de statistiques est
   nécessaire lors de l'optimisation de requêtes traitant l'arbre de tables comme
   un ensemble. Néanmoins, le processus autovacuum considérera les insertions et
   les mises à jour sur la table parent même quand il décicera de déclencher une
   analyse automatique pour cette table. Si cette table a peu d'insertion ou de
   mise à jour, les statistiques d'héritage ne seront pas à jour sauf si vous
   exécutez manuellement un <code class="command">ANALYZE</code>. Par défaut,
   <code class="command">ANALYZE</code> récupérera récursivement et mettra à jour les
   statistiques pour chaque table enfant (toujours dans le cas de l'héritage). Le
   mot clé <code class="literal">ONLY</code> peut être utilisé pour désactiver ce
   comportement.
  </p><p>
   Pour les tables partitionnées, <code class="command">ANALYZE</code> récupère des
   statistiques en utilisant un échantillon des lignes de toutes les partitions.
   Par défaut, <code class="command">ANALYZE</code> récupérer récursivement et mettra à
   jour les statistiques pour chaque partition. Le mot clé
   <code class="literal">ONLY</code> peut être utilisé pour désactiver ce comportement.
  </p><p>
   Le démon autovacuum ne traite pas les tables partitionnées, pas plus qu'il ne
   traite les parents en héritage si seules les tables filles sont modifiées.
   Il est généralement nécessaire d'exécuter périodiquement un
   <code class="command">ANALYZE</code> manuel pour conserver des statistiques à jour sur
   la hiérarchie de tables.
  </p><p>
   Si certaines tables filles ou partitions sont des tables externes dont les
   wrappers de données externes ne supportent pas <code class="command">ANALYZE</code>,
   ces tables sont ignorées lors de la récupération de statistiques pour
   l'héritage.
  </p><p>
   Si la table en cours d'analyse est entièrement vide,
   <code class="command">ANALYZE</code> n'enregistrera pas les nouvelles statistiques pour
   cette table. Toutes les statistiques existantes seront conservées.
  </p><p>
   Chaque processus exécutant <code class="command">ANALYZE</code> indiquera sa
   progression dans la vue <code class="structname">pg_stat_progress_analyze</code>.
   Voir <a class="xref" href="progress-reporting.html#ANALYZE-PROGRESS-REPORTING" title="27.4.1. Rapporter la progression d'ANALYZE">Section 27.4.1</a> pour les détails.
  </p></div>

## Compatibilité { id="id-1.9.3.46.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ANALYZE</code> dans le standard
   SQL.
  </p><p>
   La syntaxe suivante a été utilisée avant la version 11 de
   <span class="productname">PostgreSQL</span> et est toujours acceptée :
</p><pre class="synopsis">
ANALYZE [ VERBOSE ] [ <em class="replaceable"><code>table_et_colonnes</code></em> , ...] ]</pre><p>
  </p></div>

## Voir aussi { id="id-1.9.3.46.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a>, <a class="xref" href="app-vacuumdb.html" title="vacuumdb"><span class="refentrytitle"><span class="application">vacuumdb</span></span></a>, <a class="xref" href="runtime-config-vacuum.html#RUNTIME-CONFIG-RESOURCE-VACUUM-COST" title="19.10.2. Pause du VACUUM basée sur les coûts">Section 19.10.2</a>, <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a>, <a class="xref" href="progress-reporting.html#ANALYZE-PROGRESS-REPORTING" title="27.4.1. Rapporter la progression d'ANALYZE">Section 27.4.1</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterview.html" title="ALTER VIEW"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER VIEW</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-analyze.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-begin.html" title="BEGIN">BEGIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-analyze.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/analyze.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
