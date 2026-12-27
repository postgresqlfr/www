---
title: "F.28. pg_logicalinspect -- inspection des composants de décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_logicalinspect  --  inspection des composants de décodage logique</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgfreespacemap.html" title="F.27. pg_freespacemap  --  examiner la carte des espaces libres">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgoverexplain.html" title="F.29. pg_overexplain  --  permet à EXPLAIN d'afficher encore plus de détails">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.27. pg_freespacemap  --  examiner la carte des espaces libres </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> F.29. pg_overexplain  --  permet à EXPLAIN d'afficher encore plus de détails</td></tr></table></div></div>

## F\.28\. pg\_logicalinspect \-\- inspection des composants de décodage logique { id="PGLOGICALINSPECT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pglogicalinspect.html#PGLOGICALINSPECT-FUNCS">F.28.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pglogicalinspect.html#PGLOGICALINSPECT-AUTHOR">F.28.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.39.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_logicalinspect</code> fournit des fonctions SQL
  permettant d'inspecter le contenu des composants de décodage logique. Il
  permet l'inspection des instantanés logiques sérialisés d'une instance
  <span class="productname">PostgreSQL</span> en cours d'exécution, ce qui est utile
  à des fins de débogage ou d'apprentissage.
 </p><p>
  Par défaut, l'utilisation de ces fonctions est restreinte aux superutilisateurs
  et aux membres du rôle <code class="literal">pg_read_server_files</code>. L'accès peut être
  accordé à d'autres utilisateurs par les superutilisateurs à l'aide de la commande
  <code class="command">GRANT</code>.
 </p></div>

### F\.28\.1\. Fonctions { id="PGLOGICALINSPECT-FUNCS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="PGLOGICALINSPECT-FUNCS-PG-GET-LOGICAL-SNAPSHOT-META"><span class="term">
     <code class="function">pg_get_logical_snapshot_meta(filename text) returns record</code>
    </span> <a href="#PGLOGICALINSPECT-FUNCS-PG-GET-LOGICAL-SNAPSHOT-META" class="id_link">#</a></dt><dd><p>
      Récupère les métadonnées de l'instantané logique pour un fichier situé dans
      le répertoire <code class="filename">pg_logical/snapshots</code> du serveur.
      L'argument <em class="replaceable"><code>filename</code></em> représente le nom du fichier
      d'instantané.
      Par exemple :
</p><pre class="screen">
postgres=# SELECT * FROM pg_ls_logicalsnapdir();
-[ RECORD 1 ]+-----------------------
name         | 0-40796E18.snap
size         | 152
modification | 2024-08-14 16:36:32+00

postgres=# SELECT * FROM pg_get_logical_snapshot_meta('0-40796E18.snap');
-[ RECORD 1 ]--------
magic    | 1369563137
checksum | 1028045905
version  | 6

postgres=# SELECT ss.name, meta.* FROM pg_ls_logicalsnapdir() AS ss,
pg_get_logical_snapshot_meta(ss.name) AS meta;
-[ RECORD 1 ]-------------
name     | 0-40796E18.snap
magic    | 1369563137
checksum | 1028045905
version  | 6
</pre><p>
     </p><p>
      Si <em class="replaceable"><code>filename</code></em> ne correspond pas à un fichier
      d'instantané, la fonction renvoie une erreur.
     </p></dd><dt id="PGLOGICALINSPECT-FUNCS-PG-GET-LOGICAL-SNAPSHOT-INFO"><span class="term">
     <code class="function">pg_get_logical_snapshot_info(filename text) returns record</code>
    </span> <a href="#PGLOGICALINSPECT-FUNCS-PG-GET-LOGICAL-SNAPSHOT-INFO" class="id_link">#</a></dt><dd><p>
      Récupère les informations de l'instantané logique pour un fichier situé dans
      le répertoire <code class="filename">pg_logical/snapshots</code> du serveur.
      L'argument <em class="replaceable"><code>filename</code></em> représente le nom du fichier
      d'instantané.
      Par exemple :
</p><pre class="screen">
postgres=# SELECT * FROM pg_ls_logicalsnapdir();
-[ RECORD 1 ]+-----------------------
name         | 0-40796E18.snap
size         | 152
modification | 2024-08-14 16:36:32+00

postgres=# SELECT * FROM pg_get_logical_snapshot_info('0-40796E18.snap');
-[ RECORD 1 ]------------+-----------
state                    | consistent
xmin                     | 751
xmax                     | 751
start_decoding_at        | 0/40796AF8
two_phase_at             | 0/40796AF8
initial_xmin_horizon     | 0
building_full_snapshot   | f
in_slot_creation         | f
last_serialized_snapshot | 0/0
next_phase_at            | 0
committed_count          | 0
committed_xip            |
catchange_count          | 2
catchange_xip            | {751,752}

postgres=# SELECT ss.name, info.* FROM pg_ls_logicalsnapdir() AS ss,
pg_get_logical_snapshot_info(ss.name) AS info;
-[ RECORD 1 ]------------+----------------
name                     | 0-40796E18.snap
state                    | consistent
xmin                     | 751
xmax                     | 751
start_decoding_at        | 0/40796AF8
two_phase_at             | 0/40796AF8
initial_xmin_horizon     | 0
building_full_snapshot   | f
in_slot_creation         | f
last_serialized_snapshot | 0/0
next_phase_at            | 0
committed_count          | 0
committed_xip            |
catchange_count          | 2
catchange_xip            | {751,752}
</pre><p>
     </p><p>
      Si <em class="replaceable"><code>filename</code></em> ne correspond pas à un fichier
      d'instantané, la fonction renvoie une erreur.
     </p></dd></dl></div></div>

### F\.28\.2\. Auteur { id="PGLOGICALINSPECT-AUTHOR" }

<div class="pgContent"><p>
   Bertrand Drouvot <code class="email">&lt;<a class="email" href="mailto:bertranddrouvot.pg@gmail.com">bertranddrouvot.pg@gmail.com</a>&gt;</code>
  </p></div>
