---
title: "F.37. pg_walinspect"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_walinspect</span><div class="supported-versions">Supported Versions: <a href="../18/pgwalinspect.html">18</a> / <a href="../17/pgwalinspect.html">17</a> / <a href="../16/pgwalinspect.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgvisibility.html" title="F.36. pg_visibility"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.36. pg_visibility</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/pgwalinspect.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="postgres-fdw.html" title="F.38. postgres_fdw">F.38. postgres_fdw <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.37\. pg\_walinspect { id="PGWALINSPECT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgwalinspect.html#id-1.11.7.47.8">F.37.1. Fonctions générales</a></span></dt><dt><span class="sect2"><a href="pgwalinspect.html#id-1.11.7.47.9">F.37.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.47.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_walinspect</code> fournit des fonctions SQL qui
  vous permettent d'inspecter, à un bas niveau, le contenu des journaux de
  transactions d'une instance <span class="productname">PostgreSQL</span> en cours
  d'exécution, ce qui est utile pour le débogage, l'analyse, la création de
  rapports ou à des fins pédagogiques. Il est similaire à <a class="xref" href="pgwaldump.html" title="pg_waldump"><span class="refentrytitle"><span class="application">pg_waldump</span></span></a>,
  mais est accessible via SQL plutôt que via un utilitaire séparé.
 </p><p>
  Toutes les fonctions de ce module fourniront des informations sur les WAL
  utilisant l'identifiant de la timeline actuelle du serveur.
 </p><p>
  Toutes les fonctions de ce module essaieront de trouver le premier
  enregistrement WAL valide qui est situé à l'endroit ou après le
  <em class="replaceable"><code>in_lsn</code></em> ou le <em class="replaceable"><code>start_lsn</code></em>
  donné et émettra une erreur si un tel enregistrement n'est pas présent.
  De même, <em class="replaceable"><code>end_lsn</code></em> doit être présent, et s'il
  tombe au milieu d'un enregistrement, l'intégralité de l'enregistrement doit
  être disponible.
 </p><div class="note"><h3 class="title">Note</h3><p>
   Certaines fonctions, telles que <code class="function"><a class="link" href="functions-admin.html#PG-LOGICAL-EMIT-MESSAGE">pg_logical_emit_message</a></code>,
   renvoient le LSN <span class="emphasis"><em>après</em></span> l'enregistrement qui vient d'être
   inséré. Par conséquent, si vous transmettez ce LSN comme <em class="replaceable"><code>in_lsn</code></em>
   ou <em class="replaceable"><code>start_lsn</code></em> à l'une de ces fonctions, elle
   renverra l'enregistrement <span class="emphasis"><em>suivant</em></span>.
  </p></div><p>
  Par défaut, l'utilisation de ces fonctions est réservée aux superutilisateurs
  et aux membres du rôle <code class="literal">pg_read_server_files</code>. L'accès peut
  être accordé par des superutilisateurs à d'autres utilisateurs grâce à la
  commande <code class="command">GRANT</code>.
 </p></div>

### F\.37\.1\. Fonctions générales { id="id-1.11.7.47.8" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">pg_get_wal_record_info(in_lsn pg_lsn) returns record</code>
    </span></dt><dd><p>
      Obtient les informations d'enregistrement WAL pour un LSN donné. Si le
      LSN fourni n'est pas au début d'un enregistrement WAL, elle retourne les
      informations du prochain enregistrement WAL valide disponible ;
      ou une erreur si aucun enregistrement de ce type n'est trouvé.
      Voici un exemple de l'utilisation de cette fonction :
</p><pre class="screen">
postgres=# SELECT * FROM pg_get_wal_record_info('0/1E826E98');
-[ RECORD 1 ]----+----------------------------------------------------
start_lsn        | 0/1E826F20
end_lsn          | 0/1E826F60
prev_lsn         | 0/1E826C80
xid              | 0
resource_manager | Heap2
record_type      | PRUNE
record_length    | 58
main_data_length | 8
fpi_length       | 0
description      | snapshotConflictHorizon 33748 nredirected 0 ndead 2
block_ref        | blkref #0: rel 1663/5/60221 fork main blk 2
</pre><p>
     </p></dd><dt><span class="term">
     <code class="function">
      pg_get_wal_records_info(start_lsn pg_lsn, end_lsn pg_lsn)
     </code>
    </span></dt><dd><p>
      Obtient des informations sur tous les enregistrements WAL valides entre
      <em class="replaceable"><code>start_lsn</code></em> et <em class="replaceable"><code>end_lsn</code></em>.
      Renvoie une ligne par enregistrement WAL. Si <em class="replaceable"><code>start_lsn</code></em>
      ou <em class="replaceable"><code>end_lsn</code></em> ne sont pas encore disponibles, la
      fonction renvoie une erreur. Par exemple :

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
     </p></dd><dt><span class="term">
     <code class="function">
      pg_get_wal_records_info_till_end_of_wal(start_lsn pg_lsn)
      returns setof record
     </code>
    </span></dt><dd><p>
      Cette fonction est identique à <code class="function">pg_get_wal_records_info()</code>
      sauf qu'elle obtient des informations sur tous les enregistrements WAL
      valides depuis <em class="replaceable"><code>start_lsn</code></em> jusqu'à la fin du WAL.
     </p></dd><dt><span class="term">
     <code class="function">
      pg_get_wal_stats(start_lsn pg_lsn, end_lsn pg_lsn, per_record boolean DEFAULT false)
      returns setof record
     </code>
    </span></dt><dd><p>
      Récupère les statistiques de tous les enregistrements WAL valides entre
      <em class="replaceable"><code>start_lsn</code></em> et <em class="replaceable"><code>end_lsn</code></em>.
      Par défaut, elle renvoie une ligne par type <em class="replaceable"><code>resource_manager</code></em>.
      Lorsque <em class="replaceable"><code>per_record</code></em> est défini sur <code class="literal">true</code>,
      elle renvoie une ligne par <em class="replaceable"><code>record_type</code></em>.
      Si <em class="replaceable"><code>start_lsn</code></em> ou <em class="replaceable"><code>end_lsn</code></em>
      ne sont pas encore disponibles, la fonction retourne une erreur.
      Par exemple :
</p><pre class="screen">
postgres=# SELECT * FROM pg_get_wal_stats('0/1E847D00', '0/1E84F500')
             WHERE count &gt; 0 AND
                   "resource_manager/record_type" = 'Transaction'
              LIMIT 1;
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
     </p></dd><dt><span class="term">
     <code class="function">
      pg_get_wal_stats_till_end_of_wal(start_lsn pg_lsn, per_record boolean DEFAULT false)
      returns setof record
     </code>
    </span></dt><dd><p>
      Cette fonction est identique à <code class="function">pg_get_wal_stats()</code>
      sauf qu'elle obtient les statistiques de tous les enregistrements WAL
      valides depuis <em class="replaceable"><code>start_lsn</code></em> jusqu'à la fin du WAL.
     </p></dd></dl></div></div>

### F\.37\.2\. Auteur { id="id-1.11.7.47.9" }

<div class="pgContent"><p>
   Bharath Rupireddy <code class="email">&lt;<a class="email" href="mailto:bharath.rupireddyforpostgres@gmail.com">bharath.rupireddyforpostgres@gmail.com</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgvisibility.html" title="F.36. pg_visibility"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.36. pg_visibility</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/pgwalinspect.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="postgres-fdw.html" title="F.38. postgres_fdw">F.38. postgres_fdw <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/pgwalinspect.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgwalinspect.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
