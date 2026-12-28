---
title: "F.35. pg_walinspect -- inspection bas niveau des journaux de transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_walinspect  --  inspection bas niveau des journaux de
  transactions</span><div class="supported-versions">Supported Versions: <a href="../18/pgwalinspect.html">18</a> / <strong>17</strong> / <a href="../16/pgwalinspect.html">16</a> / <a href="../15/pgwalinspect.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgvisibility.html" title="F.34. pg_visibility  --  informations et outils sur la carte de visibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.34. pg_visibility  --  informations et outils sur la carte de visibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgwalinspect.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="postgres-fdw.html" title="F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes">F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.35\. pg\_walinspect \-\- inspection bas niveau des journaux de transactions { id="PGWALINSPECT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgwalinspect.html#PGWALINSPECT-FUNCS">F.35.1. Fonctions générales</a></span></dt><dt><span class="sect2"><a href="pgwalinspect.html#PGWALINSPECT-AUTHOR">F.35.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.46.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_walinspect</code> fournit des fonctions SQL qui
  vous permettent d'inspecter à bas niveau, le contenu des journaux de
  transactions d'une instance <span class="productname">PostgreSQL</span> en cours
  d'exécution, ce qui est utile pour le débogage, l'analyse, la création de
  rapports ou à des fins pédagogiques. Il est similaire à <a class="xref" href="pgwaldump.html" title="pg_waldump"><span class="refentrytitle"><span class="application">pg_waldump</span></span></a>, mais est accessible via SQL plutôt que via un
  utilitaire séparé.
 </p><p>
  Toutes les fonctions de ce module fournissent des informations sur les WAL
  utilisant l'identifiant de la timeline actuelle du serveur.
 </p><div class="note"><h3 class="title">Note</h3><p>
   Les fonctions <code class="filename">pg_walinspect</code> sont souvent appelées
   en utilisant un argument LSN qui indique l'emplacement auquel un enregistrement
   WAL d'intérêt <span class="emphasis"><em>commence</em></span>. Néanmoins, certaines fonctions,
   comme
   <code class="function"><a class="link" href="functions-admin.html#PG-LOGICAL-EMIT-MESSAGE">pg_logical_emit_message</a></code>,
   renvoie le LSN <span class="emphasis"><em>après</em></span> l'enregistrement qui a été inséré.
  </p></div><div class="tip"><h3 class="title">Astuce</h3><p>
   Toutes les fonctions de <code class="filename">pg_walinspect</code> qui affichent des
   informations sur les enregistrements qui tombent dans un certain intervalle
   LSN acceptent des arguments <em class="replaceable"><code>end_lsn</code></em> qui sont après
   le LSN actuel du serveur. Utiliser un <em class="replaceable"><code>end_lsn</code></em>
   <span class="quote">« <span class="quote">du futur</span> »</span> ne renverra pas une erreur.
  </p><p>
   Il pourrait être intéressant de fournir la valeur
   <code class="literal">FFFFFFFF/FFFFFFFF</code> (la valeur maximale d'un
   <code class="type">pg_lsn</code>) comme argument <em class="replaceable"><code>end_lsn</code></em>.
   C'est équivalent à fournir un argument <em class="replaceable"><code>end_lsn</code></em>
   correspondant au LSN actuel du serveur.
  </p></div><p>
  Par défaut, l'utilisation de ces fonctions est réservée aux superutilisateurs
  et aux membres du rôle <code class="literal">pg_read_server_files</code>. L'accès peut
  être accordé par des superutilisateurs à d'autres utilisateurs grâce à la
  commande <code class="command">GRANT</code>.
 </p></div>

### F\.35\.1\. Fonctions générales { id="PGWALINSPECT-FUNCS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="PGWALINSPECT-FUNCS-PG-GET-WAL-RECORD-INFO"><span class="term">
     <code class="function">pg_get_wal_record_info(in_lsn pg_lsn) returns record</code>
    </span> <a href="#PGWALINSPECT-FUNCS-PG-GET-WAL-RECORD-INFO" class="id_link">#</a></dt><dd><p>
      Obtient les informations d'un enregistrement WAL situé sur ou après
      l'argument <em class="replaceable"><code>in_lsn</code></em>. Par exemple :
</p><pre class="screen">
postgres=# SELECT * FROM pg_get_wal_record_info('0/E419E28');
-[ RECORD 1 ]----+-------------------------------------------------
start_lsn        | 0/E419E28
end_lsn          | 0/E419E68
prev_lsn         | 0/E419D78
xid              | 0
resource_manager | Heap2
record_type      | VACUUM
record_length    | 58
main_data_length | 2
fpi_length       | 0
description      | nunused: 5, unused: [1, 2, 3, 4, 5]
block_ref        | blkref #0: rel 1663/16385/1249 fork main blk 364
</pre><p>
     </p><p>
      Si <em class="replaceable"><code>in_lsn</code></em> n'est pas au début d'un enregistrement
      WAL, l'information sur le prochain enregistrement WAL valide est affichée à
      la place. S'il n'y a pas d'enregistrement WAL valide, la fonction renvoie
      une erreur.
     </p></dd><dt id="PGWALINSPECT-FUNCS-PG-GET-WAL-RECORDS-INFO"><span class="term">
     <code class="function">
      pg_get_wal_records_info(start_lsn pg_lsn, end_lsn pg_lsn)
     </code>
    </span> <a href="#PGWALINSPECT-FUNCS-PG-GET-WAL-RECORDS-INFO" class="id_link">#</a></dt><dd><p>
      Obtient des informations sur tous les enregistrements WAL valides entre
      <em class="replaceable"><code>start_lsn</code></em> et <em class="replaceable"><code>end_lsn</code></em>.
      Renvoie une ligne par enregistrement WAL. Par exemple :

</p><pre class="screen">
postgres=# SELECT * FROM pg_get_wal_records_info('0/1E913618', '0/1E913740') LIMIT 1;
-[ RECORD 1 ]----+--------------------------------------------------------------
start_lsn        | 0/1E913618
end_lsn          | 0/1E913650
prev_lsn         | 0/1E9135A0
xid              | 0
resource_manager | Standby
record_type      | RUNNING_XACTS
record_length    | 50
main_data_length | 24
fpi_length       | 0
description      | nextXid 33775 latestCompletedXid 33774 oldestRunningXid 33775
block_ref        |
</pre><p>
     </p><p>
      Cette fonction renvoie une erreur si
      <em class="replaceable"><code>start_lsn</code></em> n'est pas disponible.
     </p></dd><dt id="PGWALINSPECT-FUNCS-PG-GET-WAL-BLOCK-INFO"><span class="term">
     <code class="function">pg_get_wal_block_info(start_lsn pg_lsn, end_lsn pg_lsn, show_data boolean DEFAULT true) returns setof record</code>
    </span> <a href="#PGWALINSPECT-FUNCS-PG-GET-WAL-BLOCK-INFO" class="id_link">#</a></dt><dd><p>
      Obtient des informations sur chaque référence de bloc à partir de tous les
      enregistrements WAL valides entre <em class="replaceable"><code>start_lsn</code></em> et
      <em class="replaceable"><code>end_lsn</code></em> avec une ou plusieurs références de blocs.
      Renvoie une ligne par référence de bloc par enregistrement WAL. Par
      exemple :
</p><pre class="screen">
postgres=# SELECT * FROM pg_get_wal_block_info('0/1230278', '0/12302B8');
-[ RECORD 1 ]-----+-----------------------------------
start_lsn         | 0/1230278
end_lsn           | 0/12302B8
prev_lsn          | 0/122FD40
block_id          | 0
reltablespace     | 1663
reldatabase       | 1
relfilenode       | 2658
relforknumber     | 0
relblocknumber    | 11
xid               | 341
resource_manager  | Btree
record_type       | INSERT_LEAF
record_length     | 64
main_data_length  | 2
block_data_length | 16
block_fpi_length  | 0
block_fpi_info    |
description       | off: 46
block_data        | \x00002a00070010402630000070696400
block_fpi_data    |
</pre><p>
     </p><p>
      Cet exemple implique un enregistrement WAL qui contient seulement une
      référence de bloc, mais beaucoup d'enregistrements WAL contiennent
      plusieurs références de blocs. Les lignes en sortie de
      <code class="function">pg_get_wal_block_info</code> sont garanties avoir une
      combinaison unique de valeurs
      <em class="replaceable"><code>start_lsn</code></em> et
      <em class="replaceable"><code>block_id</code></em>.
     </p><p>
      Beaucoup des informations affichées ici correspondent à la sortie de
      <code class="function">pg_get_wal_records_info</code>, en utilisant les mêmes
      arguments. Néanmoins, <code class="function">pg_get_wal_block_info</code>
      désimbrique l'information pour chaque enregistrement WAL dans une
      forme étendue en affichant une ligne par référence de bloc, donc
      certains détails sont tracés au niveau de la référence de bloc plutôt
      qu'au niveau enregistrement. Cette structure est utile avec les
      requêtes qui tracent comment les blocs individuels changent dans le temps.
      Notez que les enregistrements sans référence de bloc (enregistrement
      WAL des <code class="literal">COMMIT</code>) n'auront pas de lignes renvoyées,
      donc <code class="function">pg_get_wal_block_info</code> pourrait en fait renvoyer
      <span class="emphasis"><em>moins</em></span> de lignes que
      <code class="function">pg_get_wal_records_info</code>.
     </p><p>
      Les paramètres <code class="structfield">reltablespace</code>,
      <code class="structfield">reldatabase</code> et
      <code class="structfield">relfilenode</code> référencent respectivement
      <a class="link" href="catalog-pg-tablespace.html" title="51.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>.<code class="structfield">oid</code>,
      <a class="link" href="catalog-pg-database.html" title="51.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code> et
      <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relfilenode</code>.
      Le champ <code class="structfield">relforknumber</code> est le numéro de
      fork dans la relation pour la référence de bloc ; voir
      <code class="filename">common/relpath.h</code> pour les détails.
     </p><div class="tip"><h3 class="title">Astuce</h3><p>
       La fonction <code class="function">pg_filenode_relation</code> (voir
       <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-DBLOCATION" title="Tableau 9.101. Fonctions d'emplacement des objets de la base">Tableau 9.101</a>) peut vous aider à
       déterminer la relation modifiée pendant l'exécution originale.
      </p></div><p>
      Il est possible que les clients évitent la surcharge de la matérialisation
      des données. Ceci peut accélérer l'exécution de la fonction. Quand
      <em class="replaceable"><code>show_data</code></em> vaut <code class="literal">false</code>,
      les valeurs de <code class="structfield">block_data</code>
      et <code class="structfield">block_fpi_data</code> sont omises
      (c'est-à-dire les arguments <code class="literal">OUT</code>
      <code class="structfield">block_data</code> et
      <code class="structfield">block_fpi_data</code> valent
      <code class="literal">NULL</code> pour toutes les lignes renvoyées).
      À l'évidence, cette optimisation est seulement faisable pour les requêtes
      où les données de bloc ne sont pas réellement demandées.
     </p><p>
      La fonction renvoie une erreur si
      <em class="replaceable"><code>start_lsn</code></em> n'est pas disponible.
     </p></dd><dt id="PGWALINSPECT-FUNCS-PG-GET-WAL-STATS"><span class="term">
     <code class="function">
      pg_get_wal_stats(start_lsn pg_lsn, end_lsn pg_lsn, per_record boolean DEFAULT false)
      returns setof record
     </code>
    </span> <a href="#PGWALINSPECT-FUNCS-PG-GET-WAL-STATS" class="id_link">#</a></dt><dd><p>
      Récupère les statistiques de tous les enregistrements WAL valides entre
      <em class="replaceable"><code>start_lsn</code></em> et <em class="replaceable"><code>end_lsn</code></em>.
      Par défaut, elle renvoie une ligne par type
      <em class="replaceable"><code>resource_manager</code></em>. Lorsque
      <em class="replaceable"><code>per_record</code></em> est défini sur
      <code class="literal">true</code>, elle renvoie une ligne par
      <em class="replaceable"><code>record_type</code></em>. Par exemple :
</p><pre class="screen">
postgres=# SELECT * FROM pg_get_wal_stats('0/1E847D00', '0/1E84F500')
             WHERE count &gt; 0 LIMIT 1 AND
                   "resource_manager/record_type" = 'Transaction';
-[ RECORD 1 ]----------------+-------------------
resource_manager/record_type | Transaction
count                        | 2
count_percentage             | 8
record_size                  | 875
record_size_percentage       | 41.23468426013195
fpi_size                     | 0
fpi_size_percentage          | 0
combined_size                | 875
combined_size_percentage     | 2.8634072910530795
</pre><p>
      La fonction renvoie une erreur si
      <em class="replaceable"><code>start_lsn</code></em> n'est pas disponible.
     </p></dd></dl></div></div>

### F\.35\.2\. Auteur { id="PGWALINSPECT-AUTHOR" }

<div class="pgContent"><p>
   Bharath Rupireddy <code class="email">&lt;<a class="email" href="mailto:bharath.rupireddyforpostgres@gmail.com">bharath.rupireddyforpostgres@gmail.com</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgvisibility.html" title="F.34. pg_visibility  --  informations et outils sur la carte de visibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.34. pg_visibility  --  informations et outils sur la carte de visibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgwalinspect.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="postgres-fdw.html" title="F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes">F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pgwalinspect.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgwalinspect.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
