---
title: "F.32. pg_stat_statements -- récupérer les statistiques de planification et d'exécution de requêtes SQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_stat_statements  --  récupérer les statistiques de planification
  et d'exécution de requêtes SQL</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/pgstatstatements.html">17</a> / <a href="../16/pgstatstatements.html">16</a> / <a href="../15/pgstatstatements.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgrowlocks.html" title="F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgstatstatements.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgstattuple.html" title="F.33. pgstattuple  --  obtenir des statistiques au niveau ligne">F.33. pgstattuple  --  obtenir des statistiques au niveau ligne <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.32\. pg\_stat\_statements \-\- récupérer les statistiques de planification et d'exécution de requêtes SQL { id="PGSTATSTATEMENTS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgstatstatements.html#PGSTATSTATEMENTS-PG-STAT-STATEMENTS">F.32.1. La vue <code class="structname">pg_stat_statements</code></a></span></dt><dt><span class="sect2"><a href="pgstatstatements.html#PGSTATSTATEMENTS-PG-STAT-STATEMENTS-INFO">F.32.2. La vue <code class="structname">pg_stat_statements_info</code></a></span></dt><dt><span class="sect2"><a href="pgstatstatements.html#PGSTATSTATEMENTS-FUNCS">F.32.3. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgstatstatements.html#PGSTATSTATEMENTS-CONFIG-PARAMS">F.32.4. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="pgstatstatements.html#PGSTATSTATEMENTS-SAMPLE-OUTPUT">F.32.5. Exemple de sortie</a></span></dt><dt><span class="sect2"><a href="pgstatstatements.html#PGSTATSTATEMENTS-AUTHORS">F.32.6. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.43.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_stat_statements</code> fournit un moyen de
  surveiller les statistiques d'optimisation et d'exécution de tous les
  ordres SQL exécutés par un serveur.
 </p><p>
  Le module doit être chargé par l'ajout de
  <code class="literal">pg_stat_statements</code> à <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a> dans le fichier de configuration
  <code class="filename">postgresql.conf</code> parce qu'il a besoin de mémoire
  partagée supplémentaire. Ceci signifie qu'il faut redémarrer le serveur
  pour ajouter ou supprimer le module. De plus, le calcul de l'identifiant de
  requête doit être activé pour que le module soit actif, ce qui est fait
  automatiquement si <a class="xref" href="runtime-config-statistics.html#GUC-COMPUTE-QUERY-ID">compute_query_id</a> est configuré à
  <code class="literal">auto</code> ou <code class="literal">on</code>, ou tout autre module
  tiers chargé qui calcule les identifiants de requête.
 </p><p>
  Quand <code class="filename">pg_stat_statements</code> est actif, il récupère des
  statistiques sur toutes les bases de données du serveur. Pour y accéder et
  les manipuler, le module fournit les vues
  <code class="structname">pg_stat_statements</code> et
  <code class="structname">pg_stat_statements_info</code>, et les fonctions
  <code class="function">pg_stat_statements_reset</code> et
  <code class="function">pg_stat_statements</code>. Elles ne sont pas disponibles
  globalement mais peuvent être activées pour une base de données spécifique
  avec l'instruction <code class="command">CREATE EXTENSION pg_stat_statements</code>.
 </p></div>

### F\.32\.1\. La vue <code class="structname">pg\_stat\_statements</code> { id="PGSTATSTATEMENTS-PG-STAT-STATEMENTS" }

<div class="pgContent"><p>
   Les statistiques collectées par le module sont rendues disponibles par une
   vue nommée <code class="structname">pg_stat_statements</code>. Cette vue contient
   une ligne pour chaque combinaison d'un identifiant de base de données,
   d'un identifiant utilisateur, d'un identifiant de requête et s'il s'agit
   d'une requête principale ou non (jusqu'au nombre maximum d'ordres
   distincts que le module peut surveiller). Les colonnes de la vue sont
   affichées dans <a class="xref" href="pgstatstatements.html#PGSTATSTATEMENTS-COLUMNS" title="Tableau F.22. Colonnes de pg_stat_statements">Tableau F.22</a>.
  </p><div class="table" id="PGSTATSTATEMENTS-COLUMNS"><p class="title"><strong>Tableau F.22. Colonnes de <code class="structname">pg_stat_statements</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stat_statements" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">userid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'utilisateur qui a exécuté la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dbid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-database.html" title="52.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la base dans laquelle a été exécutée la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">toplevel</code> <code class="type">bool</code>
      </p>
      <p>
       True si la requête a été exécutée comme instruction de haut niveau
       (toujours true si <code class="varname">pg_stat_statements.track</code> est
       configuré à <code class="literal">top</code>)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">queryid</code> <code class="type">bigint</code>
       </p>
       <p>
        Code de hachage, calculé à partir de l'arbre d'analyse de la
        requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">query</code> <code class="type">text</code>
       </p>
       <p>
        Texte d'une requête représentative
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">plans</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre d'optimisations de la requête
        (si <code class="varname">pg_stat_statements.track_planning</code> est activé,
        sinon zéro)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">total_plan_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée totale passée à optimiser la requête, en millisecondes
        (si <code class="varname">pg_stat_statements.track_planning</code> est activé,
        sinon zéro)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">min_plan_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée minimale passée à optimiser la requête, en millisecondes. Ce
        champ vaudra zéro si
        <code class="varname">pg_stat_statements.track_planning</code> est désactivé ou
        si le compteur a été réinitialisé en utilisant la fonction
        <code class="function">pg_stat_statements_reset</code> avec le paramètre
        <code class="structfield">minmax_only</code> initialisé à
        <code class="literal">true</code> et que la requête n'a pas été exécutée
        depuis.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">max_plan_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée maximale passée à optimiser la requête, en millisecondes. Ce
        champ vaudra zéro si
        <code class="varname">pg_stat_statements.track_planning</code> est désactivé ou
        si le compteur a été réinitialisé en utilisant la fonction
        <code class="function">pg_stat_statements_reset</code> avec le paramètre
        <code class="structfield">minmax_only</code> initialisé à
        <code class="literal">true</code> et que la requête n'a pas été exécutée
        depuis.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">mean_plan_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée moyenne passée à optimiser la requête, en millisecondes
        (si <code class="varname">pg_stat_statements.track_planning</code> est activé,
        sinon zéro)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stddev_plan_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Déviation standard de la durée passée à optimiser la requête, en
        millisecondes
        (si <code class="varname">pg_stat_statements.track_planning</code> est activé,
        sinon zéro)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">calls</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre d'exécutions de la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">total_exec_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée totale passée à exécuter la requête, en millisecondes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">min_exec_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée minimale passée à exécuter la requête, en millisecondes.
        Ce champ vaudra zéro jusqu'à ce que cette requête soit exécutée
        pour la première fois après la réinitialisation réalisée par la
        fonction <code class="function">pg_stat_statements_reset</code> avec le
        paramètre <code class="structfield">minmax_only</code> initialisé à
        <code class="literal">true</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">max_exec_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée maximale passée à exécuter la requête, en millisecondes.
        Ce champ vaudra zéro jusqu'à ce que cette requête soit exécutée
        pour la première fois après la réinitialisation réalisée par la
        fonction <code class="function">pg_stat_statements_reset</code> avec le
        paramètre <code class="structfield">minmax_only</code> initialisé à
        <code class="literal">true</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">mean_exec_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée moyenne passée à exécuter la requête, en millisecondes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stddev_exec_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Déviation standard de la durée passée à exécuter la requête, en
        millisecondes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rows</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de lignes récupérées ou affectées par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">shared_blks_hit</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs lus dans le cache partagé par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">shared_blks_read</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs lus hors cache partagé par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">shared_blks_dirtied</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs modifiés dans le cache partagé par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">shared_blks_written</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs du cache partagé écrit sur disque par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">local_blks_hit</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs lus dans le cache local par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">local_blks_read</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs lus hors du cache local par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">local_blks_dirtied</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs modifiés dans le cache local par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">local_blks_written</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs du cache local écrit sur disque par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">temp_blks_read</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs lus dans les fichiers temporaires par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">temp_blks_written</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total de blocs écrits dans les fichiers temporaires par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">shared_blk_read_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée totale de lecture des blocs des fichiers de données (hors cache)
        par la requête, en millisecondes (si <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé, sinon zéro)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">shared_blk_write_time</code> <code class="type">double precision</code>
       </p>
       <p>
        Durée totale de l'écriture des blocs des fichiers de données (hors
        cache) par la requête, en millisecondes (si <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé, sinon zéro)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">local_blk_read_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durale totale de lecture de blocs locaux, en millisecondes
       (si <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé, sinon zéro)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">local_blk_write_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durale totale d'écriture de blocs locaux, en millisecondes
       (si <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé, sinon zéro)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">temp_blk_read_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale des lectures des blocs de fichiers temporaires en millisecondes
       (si <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé, sinon zéro)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">temp_blk_write_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale des écritures des blocs de fichiers temporaires en millisecondes
       (si <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé, sinon zéro)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">wal_records</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total d'enregistrements générés dans les WAL par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">wal_fpi</code> <code class="type">bigint</code>
       </p>
       <p>
        Nombre total d'images complètes de blocs (<span class="foreignphrase"><em class="foreignphrase">full page
         images</em></span>) générés dans les WAL par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">wal_bytes</code> <code class="type">numeric</code>
       </p>
       <p>
        Nombre total d'octets générés dans les WAL par la requête
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">wal_buffers_full</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de fois que les buffers WAL étaient complets
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_functions</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre total de fonctions compilées par JIT pour cette requête
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_generation_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale passée par la requête sur la génération de code JIT, en millisecondes
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_inlining_count</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de fois où les fonctions ont été incluses
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_inlining_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale passée par la requête sur l'inclusion de fonctions, en millisecondes
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_optimization_count</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de fois où la requête a été optimisée
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_optimization_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale passée sur l'optimisation de la requête, en millisecondes
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_emission_count</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de fois où du code a été émis
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_emission_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale passée par la requête sur de l'émission de code, en millisecondes
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_deform_count</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre total de fonctions deform de lignes pour le code compilé
       par JIT pour la requête
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">jit_deform_time</code> <code class="type">double precision</code>
      </p>
      <p>
       Durée totale passée par la requête sur les fonctions deform pour le
       code compilé par JIT, en millisecondes
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">parallel_workers_to_launch</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de workers de parallélisation planifiés
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">parallel_workers_launched</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de workers de parallélisation réellement lancés
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">stats_since</code> <code class="type">timestamp with time zone</code>
      </p>
      <p>
       Moment à partir duquel les statistiques ont commencé à être
       récupérées pour cette requête
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">minmax_stats_since</code> <code class="type">timestamp with time zone</code>
      </p>
      <p>
       Moment à partir duquel les statistiques min/max ont commencé à être
       récupérées pour cette requête (champs
       <code class="structfield">min_plan_time</code>,
       <code class="structfield">max_plan_time</code>,
       <code class="structfield">min_exec_time</code> et
       <code class="structfield">max_exec_time</code>)
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour raisons de sécurité, seuls les superutilisateurs et les rôles
   disposant des droits du
   rôle <code class="literal">pg_read_all_stats</code> sont autorisé à voir le texte
   SQL ainsi que le champ <code class="structfield">queryid</code> des requêtes
   exécutées par d'autres utilisateurs.  Les autres utilisateurs peuvent
   cependant voir les statistiques, si la vue a été installée dans leur base
   de données.
  </p><p>
   Les requêtes qui disposent d'un plan d'exécution
   (c'est-à-dire <code class="command">SELECT</code>, <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
   <code class="command">MERGE</code>) et les commandes utilitaires sont combinées en
   une entrée unique dans <code class="structname">pg_stat_statements</code>
   lorsqu'elles ont un plan d'exécution similaire (d'après leur hachage). En
   substance, cela signifie que deux requêtes seront considérées comme
   équivalentes si elles sont sémantiquement les mêmes mais disposent de
   valeurs littérales différentes dans la requête.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les détails suivant sur le remplacement des constantes et le
    <code class="structfield">queryid</code> s'appliquent seulement si <a class="xref" href="runtime-config-statistics.html#GUC-COMPUTE-QUERY-ID">compute_query_id</a> est activé. Si vous utilisez un module
    externe pour calculer <code class="structfield">queryid</code>, vous devez vous
    référer à sa documentation pour les détails.
   </p></div><p>
   Quand la valeur d'une constante a été ignorée pour pouvoir comparer la
   requête à d'autres requêtes, la constante est remplacée par un symbole de
   paramètre, tel que <code class="literal">$1</code>, dans l'affichage de
   <code class="structname">pg_stat_statements</code>.  Le reste du texte de la
   requête est tel qu'était la première requête ayant la valeur de hashage
   <code class="structfield">queryid</code> spécifique associée à l'entrée dans
   <code class="structname">pg_stat_statements</code>.
  </p><p>
   Les requêtes sur lesquelles la normalisation peut être appliquée peuvent
   être observées avec des valeurs constantes dans
   <code class="structname">pg_stat_statements</code>, principalement quand il y a
   un taux élevé de désallocations d'entrées. Pour réduire ce risque, pensez
   à augmenter <code class="varname">pg_stat_statements.max</code>. La vue
   <code class="structname">pg_stat_statements_info</code>, discutée ci-dessous dans
   <a class="xref" href="pgstatstatements.html#PGSTATSTATEMENTS-PG-STAT-STATEMENTS-INFO" title="F.32.2. La vue pg_stat_statements_info">Section F.32.2</a>, fournit des
   statistiques sur les désallocations d'entrées.
  </p><p>
   Dans certains cas, les requêtes SQL avec des textes différents peuvent être
   fusionnés en une seule entrée <code class="structname">pg_stat_statements</code>.
   Comme expliqué ci-dessus, cela doit arriver pour des requêtes sémantiquement
   équivalentes. De plus, si la seule différence entre les requêtes est le nombre
   d'éléments dans une liste de constantes, la liste sera diminuée à un seul
   élément mais montrée comme un indicateur de liste commenté :

</p><pre class="screen">
=# SELECT pg_stat_statements_reset();
=# SELECT * FROM test WHERE a IN (1, 2, 3, 4, 5, 6, 7);
=# SELECT * FROM test WHERE a IN (1, 2, 3, 4, 5, 6, 7, 8);
=# SELECT query, calls FROM pg_stat_statements
   WHERE query LIKE 'SELECT%';
-[ RECORD 1 ]------------------------------
query | SELECT * FROM test WHERE a IN ($1 /*, ... */)
calls | 2
</pre><p>

   En plus de ces cas, il existe un petit risque de collisions des hachages
   causant des requêtes différentes à être assemblées en une seule entrée.
   Normalement, cela n'arrive que pour les requêtes dont la sémantique est
   équivalente, mais il y a une petite chance que des collisions de
   l'algorithme de hachage aient pour conséquence la fusion de requêtes sans
   rapport en une entrée. (Cela ne peut cependant pas arriver pour des
   requêtes appartenant à des utilisateurs différents ou des bases de données
   différentes).
  </p><p>
   Puisque la valeur de hachage <code class="structfield">queryid</code> est
   calculée sur la représentation de la requête après analyse, l'inverse est
   également possible : des requêtes avec un texte identique peuvent
   apparaître comme des entrées séparées, si elles ont des significations
   différentes en fonction de facteurs externes, comme des réglages de
   <code class="varname">search_path</code> différents.
  </p><p>
   Les programmes utilisant <code class="structname">pg_stat_statements</code>
   pourraient préférer utiliser <code class="structfield">queryid</code> (peut-être
   en association avec <code class="structfield">dbid</code> et
   <code class="structfield">userid</code>) pour disposer d'un identifiant plus
   stable et plus sûr pour chaque entrée plutôt que le texte de la requête.
   Cependant, il est important de comprendre qu'il n'y a qu'une garantie
   limitée sur la stabilité de la valeur de hachage de
   <code class="structfield">queryid</code>.  Puisque l'identifiant est dérivé de
   l'arbre après analyse, sa valeur est une fonction, entre autres choses, des
   identifiants d'objet interne apparaissant dans cette représentation.  Cela
   a des implications paradoxales.  Par exemple,
   <code class="filename">pg_stat_statements</code> considérera deux requêtes
   apparemment identiques comme distinctes, si elles font référence par
   exemple à une fonction qui a été supprimée puis recréée entre les
   exécutions des deux requêtes. Inversement, si une table est supprimée
   puis recréée entre les exécutions de requêtes, deux requêtes apparemment
   identiques peuvent être considérées identiques. Néanmoins, si l'alias
   pour une table est différent pour des requêtes similaires sur les autres
   points, ces requêtes seront considérées comme distinctes.
   Le processus de hachage est également sensible aux différences d'architecture
   des machines ainsi que d'autres facettes de la plateforme.  De plus, il
   n'est pas sûr de partir du principe que <code class="structfield">queryid</code>
   restera stable entre des versions majeures de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Deux serveurs participant à une réplication basée sur le rejeu physique des
   journaux de transactions devraient avoir des valeurs de
   <code class="structfield">queryid</code> identiques pour la même requête.
   Cependant, les systèmes de réplication logique ne promettent pas de conserver
   des réplicas identiques surtout les détails intéressants, donc
   <code class="structfield">queryid</code> ne sera pas un identifiant utile pour
   accumuler les coûts dans un ensemble de réplicas logiques. En cas de doute,
   un test direct est recommandé.
  </p><p>
   En règle général, il peut être supposé que les valeurs
   <code class="structfield">queryid</code> sont stables entre des versions mineures
   de <span class="productname">PostgreSQL</span>, en supposant que les instances sont
   exécutées sur la même architecture matérielle et que les détails de
   métadonnées du catalogue correspondent. La compatibilité entre versions
   mineures ne sera cassée qu'en cas de dernière extrémité.
  </p><p>
   Le symbole de paramètre utilité pour remplacer les constantes dans le texte
   représentatif de la requête démarre après le plus grand paramètre
   <code class="literal">$</code><em class="replaceable"><code>n</code></em> dans le texte de la
   requête originale, ou <code class="literal">$1</code> s'il n'y en avait pas.  Il est
   intéressant de noter que dans certains cas il pourrait y avoir un symbole de
   paramètre caché qui affecte cette numérotation.  Par exemple,
   <span class="application">PL/pgSQL</span> utilise des symbole de paramètre cachés
   pour insérer des valeurs de variables locales à la fonction dans les
   requêtes, ainsi un ordre <span class="application">PL/pgSQL</span> comme
   <code class="literal">SELECT i + 1 INTO j</code> aurait un texte représentatif tel
   que <code class="literal">SELECT i + $2</code>.
  </p><p>
   Les textes des requêtes sont conservées dans un fichier texte externe et ne
   consomment pas de mémoire partagée. De ce fait, même les textes très longs
   de requêtes peuvent être enregistrés avec succès. Néanmoins, si beaucoup de
   textes très longs de requêtes sont accumulées, le fichier externe peut
   devenir suffisamment gros pour ne plus être gérable. Si cela survient,
   comme méthode de restauration, <code class="filename">pg_stat_statements</code> peut
   choisir d'ignorer les textes de requêtes. Dans ce cas, le champ
   <code class="structfield">query</code> apparaitra vide sur les lignes de la vue
   <code class="structname">pg_stat_statements</code> mais les statistiques associées
   seront préservées. Si cela arrive, réfléchissez à réduire la valeur du
   paramètre <code class="varname">pg_stat_statements.max</code> pour empêcher que cela
   ne recommence.
  </p><p>
   <code class="structfield">plans</code> et <code class="structfield">calls</code>
   peuvent différer car les statistiques d'optimisation/planification et
   d'exécution sont mises à jours à leur fin respective, et seulement si elles
   ont réussi. Par exemple, si une requête est optimisée avec succès mais
   échoue sur la phase d'exécution, seules les statistiques
   d'optimisation/planification seront modifiées. Si
   l'optimisation/planification est ignorée parce qu'un plan en cache est
   utilisé, seules les statistiques d'exécution seront mises à jour.
  </p></div>

### F\.32\.2\. La vue <code class="structname">pg\_stat\_statements\_info</code> { id="PGSTATSTATEMENTS-PG-STAT-STATEMENTS-INFO" }

<div class="pgContent"><a id="id-1.11.7.43.7.2" class="indexterm"></a><p>
   Les statistiques du module <code class="filename">pg_stat_statements</code> lui-même
   sont tracées et rendues disponibles via une vue nommée
   <code class="structname">pg_stat_statements_info</code>. Cette vue contient une
   seule ligne. Les colonnes de la vue sont affichées dans <a class="xref" href="pgstatstatements.html#PGSTATSTATEMENTSINFO-COLUMNS" title="Tableau F.23. Colonnes de pg_stat_statements_info">Tableau F.23</a>.
  </p><div class="table" id="PGSTATSTATEMENTSINFO-COLUMNS"><p class="title"><strong>Tableau F.23. Colonnes de <code class="structname">pg_stat_statements_info</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stat_statements_info" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">dealloc</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre total de fois où les enregistrements de
       <code class="structname">pg_stat_statements</code> pour les requêtes les moins
       exécutées ont été désallouées parce que plus de
       <code class="varname">pg_stat_statements.max</code> requêtes distinctes
       ont été observées
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">stats_reset</code> <code class="type">timestamp with time zone</code>
      </p>
      <p>
       Horodatage de la dernière réinitialisation de toutes les statistiques de
       <code class="structname">pg_stat_statements</code>.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.32\.3\. Fonctions { id="PGSTATSTATEMENTS-FUNCS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">pg_stat_statements_reset(userid Oid, dbid Oid, queryid bigint, minmax_only boolean) returns void</code>
     <a id="id-1.11.7.43.8.2.1.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="function">pg_stat_statements_reset</code> annule les statistiques
      récupérées jusqu'à maintenant par
      <code class="filename">pg_stat_statements</code> correspondant aux
      <code class="structfield">userid</code>, <code class="structfield">dbid</code> et
      <code class="structfield">queryid</code> indiqués. Si un de ces paramètres
      n'est pas spécifié, la valeur par défaut <code class="literal">0</code>
      (invalide) est utilisée pour chacun d'entre eux et les statistiques qui
      correspondent avec les autres paramètres seront réinitialisées. Si
      aucun paramètre n'est spécifié ou si tous les paramètres spécifiés sont
      à <code class="literal">0</code> (invalide), elle annulera toutes les
      statistiques. Si toutes les statistiques de la vue
      <code class="filename">pg_stat_statements</code> sont annulées, cela va aussi
      réinitialiser les statistiques de la vue
      <code class="structname">pg_stat_statements_info</code>. Quand
      <code class="structfield">minmax_only</code> vaut <code class="literal">true</code>,
      seules les valeurs des durées minimales et maximales, d'optimisation
      comme d'exécution, seront réinitialisées (c'est-à-dire les champs
      <code class="structfield">min_plan_time</code>,
      <code class="structfield">max_plan_time</code>,
      <code class="structfield">min_exec_time</code> et
      <code class="structfield">max_exec_time</code> fields). La valeur par défaut
      du paramètre <code class="structfield">minmax_only</code> est
      <code class="literal">false</code>. Le moment où ces statistiques ont été
      réinitialisées est indiqué dans le champ
      <code class="structfield">minmax_stats_since</code> de la vue
      <code class="structname">pg_stat_statements</code>. Cette fonction renvoie le
      moment d'une réinitialisation. Ce moment est sauvegardé dans le champ
      <code class="structfield">stats_reset</code> de la vue
      <code class="structname">pg_stat_statements_info</code> ou le champ
      <code class="structfield">minmax_stats_since</code> de la vue
      <code class="structname">pg_stat_statements</code> si la réinitialisation
      correspondante a été réellement effectuée. Par défaut, cette fonction
      peut seulement être exécutée par les superutilisateurs. L'accès peut
      être donné à d'autres utilisateurs en utilisant la commande
      <code class="command">GRANT</code>.
     </p></dd><dt><span class="term">
     <code class="function">pg_stat_statements(showtext boolean) returns setof record</code>
     <a id="id-1.11.7.43.8.2.2.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      La vue <code class="structname">pg_stat_statements</code> est basée sur une
      fonction également nommée <code class="function">pg_stat_statements</code>.  Les
      clients peuvent appeler la fonction
      <code class="function">pg_stat_statements</code> directement, et peuvent en
      spécifiant <code class="literal">showtext := false</code> ne pas récupérer le
      texte de la requête (ce qui veut dire que l'argument
      <code class="literal">OUT</code> qui correspond à la colonne
      <code class="structfield">query</code> de la vue retournera des NULL).  Cette
      fonctionnalité est prévue pour le support d'outils externes qui
      pourraient vouloir éviter le surcoût de récupérer de manière répétée
      les textes des requêtes de longueur indéterminées.  De tels outils
      peuvent à la place eux-même mettre le premier texte de requête récupéré
      pour chaque entrée, puisque c'est déjà ce que fait
      <code class="filename">pg_stat_statements</code> lui-même, et ensuite récupérer
      les textes de requêtes uniquement si nécessaire.  Puisque le serveur
      stocke les textes de requête dans un fichier, cette approche pourrait
      réduire les entrée/sorties physiques pour des vérifications répétées
      des données de <code class="structname">pg_stat_statements</code>.
     </p></dd></dl></div></div>

### F\.32\.4\. Paramètres de configuration { id="PGSTATSTATEMENTS-CONFIG-PARAMS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">pg_stat_statements.max</code> (<code class="type">integer</code>)
     <a id="id-1.11.7.43.9.2.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="varname">pg_stat_statements.max</code> est le nombre maximum d'ordres
      tracés par le module (c'est-à-dire le nombre maximum de lignes dans la
      vue <code class="structname">pg_stat_statements</code>). Si un nombre
      supérieur d'ordres SQL distincts a été observé, c'est l'information sur
      les ordres les moins exécutés qui est ignorée. Le nombre de fois où une
      telle information est ignorée est consultable dans la vu
      <code class="structname">pg_stat_statements_info</code>. La valeur par défaut
      est 5000. Ce paramètre peut uniquement être positionné au démarrage du
      serveur.
     </p></dd><dt><span class="term">
     <code class="varname">pg_stat_statements.track</code> (<code class="type">enum</code>)
     <a id="id-1.11.7.43.9.2.2.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="varname">pg_stat_statements.track</code> contrôle quels sont les
      ordres comptabilisés par le module. Spécifiez <code class="literal">top</code>
      pour suivre les ordres de plus haut niveau (ceux qui sont soumis
      directement par les clients), <code class="literal">all</code> pour suivre
      également les ordres imbriqués (tels que les ordres invoqués dans les
      fonctions) ou <code class="literal">none</code> pour désactiver la récupération
      des statistiques sur les requêtes. La valeur par défaut est
      <code class="literal">top</code>. Seuls les superutilisateurs peuvent changer ce
      paramétrage.
     </p></dd><dt><span class="term">
     <code class="varname">pg_stat_statements.track_utility</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.43.9.2.3.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="varname">pg_stat_statements.track_utility</code> contrôle si les
      commandes utilitaires sont tracées par le module. Les commandes
      utilitaires sont toutes les commandes SQL sauf
      <code class="command">SELECT</code>, <code class="command">INSERT</code>,
      <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
      <code class="command">MERGE</code>. La valeur par
      défaut est <code class="literal">on</code>. Seuls les superutilisateurs peuvent
      modifier cette configuration.
     </p></dd><dt><span class="term">
     <code class="varname">pg_stat_statements.track_planning</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.43.9.2.4.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="varname">pg_stat_statements.track_planning</code> contrôle si les
      opérations d'optimisation/planification et leur durée sont tracées par
      ce module. Activer ce paramètre pourrait résulter en une perte visible
      de performance, spécialement quand les requêtes avec des structures
      identiques sont exécutées par de nombreuses connexions concurrentes, ce
      qui pousse à mettre à jour un petit nombre d'entrées de
      <code class="structname">pg_stat_statements</code>. La valeur par défaut est
      <code class="literal">off</code>. Seuls les superutilisateurs peuvent modifier
      cette configuration.
     </p></dd><dt><span class="term">
     <code class="varname">pg_stat_statements.save</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.43.9.2.5.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="varname">pg_stat_statements.save</code> précise s'il faut sauvegarder
      les statistiques lors des arrêts du serveur. S'il est
      <code class="literal">off</code>, alors les statistiques ne sont pas sauvegardées
      lors de l'arrêt ni rechargées au démarrage du serveur. La valeur par
      défaut est <code class="literal">on</code>. Ce paramètre peut uniquement être
      positionné dans le fichier <code class="filename">postgresql.conf</code> ou sur
      la ligne de commande du serveur.
     </p></dd></dl></div><p>
   Le module a besoin de mémoire partagée supplémentaire proportionnelle à
   <code class="varname">pg_stat_statements.max</code>.  Notez que cette mémoire est
   consommée quand le module est chargé, même si
   <code class="varname">pg_stat_statements.track</code> est positionné à
   <code class="literal">none</code>.
  </p><p>
   Ces paramètres doivent être définis dans
   <code class="filename">postgresql.conf</code>. Un usage courant pourrait être :
  </p><pre class="programlisting">
# postgresql.conf
shared_preload_libraries = 'pg_stat_statements'

compute_query_id = on
pg_stat_statements.max = 10000
pg_stat_statements.track = all
  </pre></div>

### F\.32\.5\. Exemple de sortie { id="PGSTATSTATEMENTS-SAMPLE-OUTPUT" }

<div class="pgContent"><pre class="screen">bench=# SELECT pg_stat_statements_reset();

$ pgbench -i bench
$ pgbench -c10 -t300 bench

bench=# \x
bench=# SELECT query, calls, total_exec_time, rows, 100.0 * shared_blks_hit /
               nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
          FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 5;

-[ RECORD 1 ]---+--------------------------------------------------​------------------
query           | UPDATE pgbench_branches SET bbalance = bbalance + $1 WHERE bid = $2
calls           | 3000
total_exec_time | 25565.855387
rows            | 3000
hit_percent     | 100.0000000000000000
-[ RECORD 2 ]---+--------------------------------------------------​------------------
query           | UPDATE pgbench_tellers SET tbalance = tbalance + $1 WHERE tid = $2
calls           | 3000
total_exec_time | 20756.669379
rows            | 3000
hit_percent     | 100.0000000000000000
-[ RECORD 3 ]---+--------------------------------------------------​------------------
query           | copy pgbench_accounts from stdin
calls           | 1
total_exec_time | 291.865911
rows            | 100000
hit_percent     | 100.0000000000000000
-[ RECORD 4 ]---+--------------------------------------------------​------------------
query           | UPDATE pgbench_accounts SET abalance = abalance + $1 WHERE aid = $2
calls           | 3000
total_exec_time | 271.232977
rows            | 3000
hit_percent     | 98.8454011741682975
-[ RECORD 5 ]---+--------------------------------------------------​------------------
query           | alter table pgbench_accounts add primary key (aid)
calls           | 1
total_exec_time | 160.588563
rows            | 0
hit_percent     | 100.0000000000000000


bench=# SELECT pg_stat_statements_reset(0,0,s.queryid) FROM pg_stat_statements AS s
            WHERE s.query = 'UPDATE pgbench_branches SET bbalance = bbalance + $1 WHERE bid = $2';

bench=# SELECT query, calls, total_exec_time, rows, 100.0 * shared_blks_hit /
               nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
          FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 5;
-[ RECORD 1 ]---+--------------------------------------------------​------------------
query           | UPDATE pgbench_tellers SET tbalance = tbalance + $1 WHERE tid = $2
calls           | 3000
total_exec_time | 20756.669379
rows            | 3000
hit_percent     | 100.0000000000000000
-[ RECORD 2 ]---+--------------------------------------------------​------------------
query           | copy pgbench_accounts from stdin
calls           | 1
total_exec_time | 291.865911
rows            | 100000
hit_percent     | 100.0000000000000000
-[ RECORD 3 ]---+--------------------------------------------------​------------------
query           | UPDATE pgbench_accounts SET abalance = abalance + $1 WHERE aid = $2
calls           | 3000
total_exec_time | 271.232977
rows            | 3000
hit_percent     | 98.8454011741682975
-[ RECORD 4 ]---+--------------------------------------------------​------------------
query           | alter table pgbench_accounts add primary key (aid)
calls           | 1
total_exec_time | 160.588563
rows            | 0
hit_percent     | 100.0000000000000000
-[ RECORD 5 ]---+--------------------------------------------------​------------------
query           | vacuum analyze pgbench_accounts
calls           | 1
total_exec_time | 136.448116
rows            | 0
hit_percent     | 99.9201915403032721

bench=# SELECT pg_stat_statements_reset(0,0,0);

bench=# SELECT query, calls, total_exec_time, rows, 100.0 * shared_blks_hit /
               nullif(shared_blks_hit + shared_blks_read, 0) AS hit_percent
          FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 5;
-[ RECORD 1 ]---+--------------------------------------------------​---------------------------
query           | SELECT pg_stat_statements_reset(0,0,0)
calls           | 1
total_exec_time | 0.189497
rows            | 1
hit_percent     |
-[ RECORD 2 ]---+--------------------------------------------------​---------------------------
query           | SELECT query, calls, total_exec_time, rows, $1 * shared_blks_hit /          +
                |                nullif(shared_blks_hit + shared_blks_read, $2) AS hit_percent+
                |           FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT $3
calls           | 0
total_exec_time | 0
rows            | 0
hit_percent     |

  </pre></div>

### F\.32\.6\. Auteurs { id="PGSTATSTATEMENTS-AUTHORS" }

<div class="pgContent"><p>
   Takahiro Itagaki <code class="email">&lt;<a class="email" href="mailto:itagaki.takahiro@oss.ntt.co.jp">itagaki.takahiro@oss.ntt.co.jp</a>&gt;</code>. La
   normalisation des requêtes a été ajoutée par Peter Geoghegan
   <code class="email">&lt;<a class="email" href="mailto:peter@2ndquadrant.com">peter@2ndquadrant.com</a>&gt;</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgrowlocks.html" title="F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgstatstatements.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgstattuple.html" title="F.33. pgstattuple  --  obtenir des statistiques au niveau ligne">F.33. pgstattuple  --  obtenir des statistiques au niveau ligne <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/pgstatstatements.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgstatstatements.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
