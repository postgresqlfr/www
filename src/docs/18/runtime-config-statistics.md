---
title: "19.9. Statistiques d'exécution"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Statistiques d'exécution</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/runtime-config-statistics.html">17</a> / <a href="../16/runtime-config-statistics.html">16</a> / <a href="../15/runtime-config-statistics.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-logging.html" title="19.8. Remonter et tracer les erreurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-vacuum.html" title="19.10. Nettoyage (vacuum)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.8. Remonter et tracer les erreurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.10. Nettoyage (<code class="command">vacuum</code>)</td></tr></table></div></div>

## 19\.9\. Statistiques d'exécution { id="RUNTIME-CONFIG-STATISTICS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="runtime-config-statistics.html#RUNTIME-CONFIG-CUMULATIVE-STATISTICS">19.9.1. Statistiques cumulatives sur les requêtes et index</a></span></dt><dt><span class="sect2"><a href="runtime-config-statistics.html#RUNTIME-CONFIG-STATISTICS-MONITOR">19.9.2. Surveillance et statistiques</a></span></dt></dl></div></div>

### 19\.9\.1\. Statistiques cumulatives sur les requêtes et index { id="RUNTIME-CONFIG-CUMULATIVE-STATISTICS" }

<div class="pgContent"><p>
  Ces paramètres contrôlent le système de statistiques cumulatives.
  Lorsqu'il est activé, les données récupérées peuvent être
  visualisées à travers la
  famille de vues systèmes <code class="structname">pg_stat</code> et
  <code class="structname">pg_statio</code>. Consultez
  <a class="xref" href="monitoring.html" title="Chapitre 27. Superviser l'activité de la base de données">Chapitre 27</a> pour plus d'informations.
 </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-TRACK-ACTIVITIES"><span class="term"><code class="varname">track_activities</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACK-ACTIVITIES" class="id_link">#</a></dt><dd><a id="id-1.6.6.12.2.3.1.2.1" class="indexterm"></a><p>
     Active la collecte d'informations sur la commande en cours d'exécution dans
     chaque session, avec son identifiant et l'heure de démarrage de la
     commande. Ce paramètre est activé par défaut. Même si le paramètre est
     activé, cette information est seulement visible aux superutilisateurs, aux
     rôles ayant les droits du rôle <code class="literal">pg_read_all_stats</code> et au
     rôle propriétaire des sessions tracées (y compris celles appartenant à un
     rôle dont ils sont membres) ; de ce fait, cela ne représente pas une
     faille de sécurité. Seuls les superutilisateurs et les utilisateurs
     disposant des droits <code class="literal">SET</code> adéquats peuvent modifier ce
     paramètre.
    </p></dd><dt id="GUC-TRACK-ACTIVITY-QUERY-SIZE"><span class="term"><code class="varname">track_activity_query_size</code> (<code class="type">integer</code>)</span> <a href="#GUC-TRACK-ACTIVITY-QUERY-SIZE" class="id_link">#</a></dt><dd><a id="id-1.6.6.12.2.3.2.2.1" class="indexterm"></a><p>
     Indique la quantité de mémoire réservée pour enregistrer le texte de la
     commande en cours d'exécution pour chaque session active, pour le champ
     <code class="structname">pg_stat_activity</code>.<code class="structfield">query</code>.
     Si cette valeur est spécifiée sans unité, elle est comprise comme un
     nombre d'octets. La valeur par défaut est 1024 octets. Ce paramètre peut
     seulement être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-TRACK-COUNTS"><span class="term"><code class="varname">track_counts</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACK-COUNTS" class="id_link">#</a></dt><dd><a id="id-1.6.6.12.2.3.3.2.1" class="indexterm"></a><p>
     Active la récupération de statistiques sur l'activité de la base
     de données. Ce paramètre est activé par défaut car le processus
     autovacuum utilise les informations ainsi récupérées. Seuls les
     superutilisateurs et les utilisateurs disposant des droits
     <code class="literal">SET</code> adéquats peuvent modifier ce paramètre.
    </p></dd><dt id="GUC-TRACK-COST-DELAY-TIMING"><span class="term"><code class="varname">track_cost_delay_timing</code> (<code class="type">boolean</code>)
   <a id="id-1.6.6.12.2.3.4.1.3" class="indexterm"></a>
   </span> <a href="#GUC-TRACK-COST-DELAY-TIMING" class="id_link">#</a></dt><dd><p>
     Active le chronométrage des délais basés sur le coût du VACUUM (voir
     <a class="xref" href="runtime-config-vacuum.html#RUNTIME-CONFIG-RESOURCE-VACUUM-COST" title="19.10.2. Pause du VACUUM basée sur les coûts">Section 19.10.2</a>). Ce paramètre est
     désactivé par défaut, car il va demander la date et l'heure courante de
     façon répétée, ce qui pourrait occasionner une surcharge sur certaines
     plateformes. Vous pouvez utiliser l'outil
     <a class="xref" href="pgtesttiming.html" title="pg_test_timing"><span class="refentrytitle"><span class="application">pg_test_timing</span></span></a> pour mesurer cette surcharge sur votre système.
     Les informations mesurées sont enregistrées dans les vues
     <a class="link" href="progress-reporting.html#VACUUM-PROGRESS-REPORTING" title="27.4.5. Rapporter la progression du VACUUM"><code class="structname">pg_stat_progress_vacuum</code></a>,
     <a class="link" href="progress-reporting.html#ANALYZE-PROGRESS-REPORTING" title="27.4.1. Rapporter la progression d'ANALYZE"><code class="structname">pg_stat_progress_analyze</code></a>,
     ainsi que dans la sortie du <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> et
     <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a> quand l'option
     <code class="literal">VERBOSE</code> est utilisée, et par l'autovacuum pour les
     auto-vacuums et auto-analyzes quand
     <a class="xref" href="runtime-config-logging.html#GUC-LOG-AUTOVACUUM-MIN-DURATION">log_autovacuum_min_duration</a> est configuré.
     Seuls les superutilisateurs et les utilisateurs avec le droit <code class="literal">SET</code>
     approprié peuvent modifier ce paramétrage.
    </p></dd><dt id="GUC-TRACK-IO-TIMING"><span class="term"><code class="varname">track_io_timing</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACK-IO-TIMING" class="id_link">#</a></dt><dd><a id="id-1.6.6.12.2.3.5.2.1" class="indexterm"></a><p>
     Active le chronométrage des attentes d'entrées/sorties de la base de
     données. Ce paramètre est désactivé par défaut car il demandera sans cesse
     l'heure courante au système d'exploitation, ce qui peut causer une
     surcharge significative sur certaines plateformes. Vous pouvez utiliser
     l'outil <a class="xref" href="pgtesttiming.html" title="pg_test_timing"><span class="refentrytitle"><span class="application">pg_test_timing</span></span></a> pour mesurer la surcharge causée par
     le chronométrage sur votre système. Les informations de chronométrage des
     entrées/sorties sont affichées dans <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-DATABASE-VIEW" title="27.2.17. pg_stat_database">
     <code class="structname">pg_stat_database</code></a>, <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-IO-VIEW" title="27.2.13. pg_stat_io"><code class="structname">pg_stat_io</code></a>
     (si <code class="varname">object</code> ne vaut pas <code class="literal">wal</code>), dans la
     sortie de la fonction <a class="link" href="monitoring-stats.html#PG-STAT-GET-BACKEND-IO">
     <code class="function">pg_stat_get_backend_io()</code></a> (si
     <code class="varname">object</code> ne vaut pas <code class="literal">wal</code>), dans la
     sortie de <a class="xref" href="sql-explain.html" title="EXPLAIN"><span class="refentrytitle">EXPLAIN</span></a> quand l'option
     <code class="literal">BUFFERS</code> est utilisée, dans la sortie de <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> quand l'option <code class="literal">VERBOSE</code> est
     utilisée, par autovacuum pour les auto-vacuums et auto-analyzes quand <a class="xref" href="runtime-config-logging.html#GUC-LOG-AUTOVACUUM-MIN-DURATION">log_autovacuum_min_duration</a> est configurée, et par <a class="xref" href="pgstatstatements.html" title="F.32. pg_stat_statements -- récupérer les statistiques de planification et d'exécution de requêtes SQL">pg_stat_statements</a>. Seuls les superutilisateurs et les
     utilisateurs disposant des droits <code class="literal">SET</code> adéquats peuvent
     modifier cette configuration.
    </p></dd><dt id="GUC-TRACK-WAL-IO-TIMING"><span class="term"><code class="varname">track_wal_io_timing</code> (<code class="type">boolean</code>)
   <a id="id-1.6.6.12.2.3.6.1.3" class="indexterm"></a>
   </span> <a href="#GUC-TRACK-WAL-IO-TIMING" class="id_link">#</a></dt><dd><p>
     Active le chronométrage des attentes I/O pour les journaux de transactions. Ce
     paramètre est désactivé par défaut car il implique de nombreux appels
     supplémentaires au système d'exploitation, ce qui peut être consommateur
     de ressources pour la plateforme. Vous pouvez utiliser l'outil
     <span class="application">pg_test_timing</span> pour mesurer la surcharge du
     chronométrage sur votre système.
     Les informations de chronométrage sur les entrées/sorties disque sont
     affichées dans la vue <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-IO-VIEW" title="27.2.13. pg_stat_io">
     <code class="structname">pg_stat_io</code></a> quand le champ
     <code class="varname">object</code> vaut <code class="literal">wal</code> et dans la sortie
     de la fonction <a class="link" href="monitoring-stats.html#PG-STAT-GET-BACKEND-IO">
     <code class="function">pg_stat_get_backend_io()</code></a> quand le champ
     <code class="varname">object</code> vaut <code class="literal">wal</code>.
     Seuls les superutilisateurs et les utilisateurs disposant des droits
     <code class="literal">SET</code> adéquats peuvent modifier ce paramètre.
    </p></dd><dt id="GUC-TRACK-FUNCTIONS"><span class="term"><code class="varname">track_functions</code> (<code class="type">enum</code>)</span> <a href="#GUC-TRACK-FUNCTIONS" class="id_link">#</a></dt><dd><a id="id-1.6.6.12.2.3.7.2.1" class="indexterm"></a><p>
     Active le suivi du nombre et de la durée des appels aux fonctions.
     Précisez <code class="literal">pl</code> pour ne tracer que les fonctions
     de langages procéduraux, ou <code class="literal">all</code> pour suivre aussi
     les fonctions SQL et C. La valeur par défaut est <code class="literal">none</code>,
     qui désactive le suivi des statistiques de fonctions.
     Seuls les superutilisateurs et les utilisateurs disposant des
     droits <code class="literal">SET</code> adéquats peuvent modifier ce paramètre.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Les fonctions en langage SQL qui sont assez simples pour être
      <span class="quote">« <span class="quote">inlined</span> »</span>, c'est à dire substituées dans le code de la
      requête appelante, ne seront pas suivies, quelle que soit la valeur de
      ce paramètre.
     </p></div></dd><dt id="GUC-STATS-FETCH-CONSISTENCY"><span class="term"><code class="varname">stats_fetch_consistency</code> (<code class="type">enum</code>)
   <a id="id-1.6.6.12.2.3.8.1.3" class="indexterm"></a>
   </span> <a href="#GUC-STATS-FETCH-CONSISTENCY" class="id_link">#</a></dt><dd><p>
     Détermine le comportement quand des statistiques cumulatives sont accédées
     plusieurs fois dans une transaction. Si configuré à
     <code class="literal">none</code>, chaque accès récupère de nouveau les compteurs à
     partir de la mémoire partagée. Si configuré à <code class="literal">cache</code>, le
     premier accès aux statistiques pour un objet met en cache ces statistiques
     jusqu'à la fin de la transaction sauf si
     <code class="function">pg_stat_clear_snapshot()</code> est appelée. Si configuré à
     <code class="literal">snapshot</code>, le premier accès aux statistiques met en cache
     toutes les statistiques accessibles pour la base de données de connexion,
     jusqu'à la fin de la transaction, sauf si
     <code class="function">pg_stat_clear_snapshot()</code> est appelée. La valeur par
     défaut est <code class="literal">cache</code>.
    </p><div class="note"><h3 class="title">Note</h3><p>
      <code class="literal">none</code> est conseillé pour les systèmes de supervision. Si
      les valeurs ne sont accédées qu'une seule fois, cette configuration est
      plus efficace. <code class="literal">cache</code> assure que des accès répétées
      rapportent les mêmes valeurs, ce qui est important pour des requêtes
      impliquant, par exemple;, des jointures sur soi-même.
      <code class="literal">snapshot</code> peut être utile lors d'une inspection
      itérative des statistiques mais a une surcharge importante, en particulier
      si beaucoup d'objets existent.
     </p></div></dd></dl></div></div>

### 19\.9\.2\. Surveillance et statistiques { id="RUNTIME-CONFIG-STATISTICS-MONITOR" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-COMPUTE-QUERY-ID"><span class="term"><code class="varname">compute_query_id</code> (<code class="type">enum</code>)
   <a id="id-1.6.6.12.3.2.1.1.3" class="indexterm"></a>
   </span> <a href="#GUC-COMPUTE-QUERY-ID" class="id_link">#</a></dt><dd><p>
     Active le calcul des identifiants de requête. Les identifiants de requête
     sont disponibles dans la vue <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-ACTIVITY-VIEW" title="27.2.3. pg_stat_activity"><code class="structname">pg_stat_activity</code></a>,
     en utilisant <code class="command">EXPLAIN</code>, ou dans les traces de
     PostgreSQL si cela a été configuré avec le paramètre <a class="xref" href="runtime-config-logging.html#GUC-LOG-LINE-PREFIX">log_line_prefix</a>. L'extension <a class="xref" href="pgstatstatements.html" title="F.32. pg_stat_statements -- récupérer les statistiques de planification et d'exécution de requêtes SQL">pg_stat_statements</a> nécessite aussi un identifiant de requête.
     Notez bien qu'un module externe peut être une alternative acceptable
     pour calculer un identifiant de requête. Dans ce cas, pensez à
     désactiver le calcul automatique des identifiants de requête par
     PostgreSQL. Les valeurs acceptées pour ce paramètre sont
     <code class="literal">off</code> (toujours désactivé), <code class="literal">on</code>
     (toujours activé), <code class="literal">auto</code> qui permet à des modules
     externes comme <a class="xref" href="pgstatstatements.html" title="F.32. pg_stat_statements -- récupérer les statistiques de planification et d'exécution de requêtes SQL">pg_stat_statements</a> de l'activer
     automatiquement, et <code class="literal">regress</code> qui a le même effet que
     <code class="literal">auto</code>, sauf que l'identifiant de requête n'est pas
     affiché dans la sortie <code class="literal">EXPLAIN</code> pour faciliter les
     tests de régression automatisés. La valeur par défaut est <code class="literal">auto</code>.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Pour garantir qu'un seul identifiant de requête soit généré et affiché,
      les extensions qui génèrent des identifiants de requête doivent lever
      une erreur si un identifiant de requête a déjà été généré pour une
      requête.
     </p></div></dd><dt id="GUC-LOG-STATEMENT-STATS"><span class="term"><code class="varname">log_statement_stats</code> (<code class="type">boolean</code>)
   <a id="id-1.6.6.12.3.2.2.1.3" class="indexterm"></a>
   <br /></span><span class="term"><code class="varname">log_parser_stats</code> (<code class="type">boolean</code>)
   <a id="id-1.6.6.12.3.2.2.2.3" class="indexterm"></a>
   <br /></span><span class="term"><code class="varname">log_planner_stats</code> (<code class="type">boolean</code>)
   <a id="id-1.6.6.12.3.2.2.3.3" class="indexterm"></a>
   <br /></span><span class="term"><code class="varname">log_executor_stats</code> (<code class="type">boolean</code>)
   <a id="id-1.6.6.12.3.2.2.4.3" class="indexterm"></a>
   </span> <a href="#GUC-LOG-STATEMENT-STATS" class="id_link">#</a></dt><dd><p>
     Écrivent, pour chaque requête, les statistiques de performance du
     module respectif dans les traces du serveur. C'est un outil de
     profilage très simpliste, similaire aux possibilités de l'appel
     <code class="function">getrusage()</code> du système d'exploitation Unix.
     <code class="varname">log_statement_stats</code> rapporte les statistiques
     d'instructions globales, tandis que les autres fournissent un rapport
     par module. <code class="varname">log_statement_stats</code> ne peut pas être
     activé conjointement à une option de module. Par défaut, toutes ces
     options sont désactivées. Seuls les superutilisateurs et les
     utilisateurs disposant des droits <code class="literal">SET</code> adéquats peuvent
     modifier ces paramètres.
    </p></dd></dl></div></div>
