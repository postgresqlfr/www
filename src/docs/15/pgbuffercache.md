---
title: "F.27. pg_buffercache"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_buffercache</span><div class="supported-versions">Supported Versions: <a href="../18/pgbuffercache.html">18</a> / <a href="../17/pgbuffercache.html">17</a> / <a href="../16/pgbuffercache.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="passwordcheck.html" title="F.26. passwordcheck"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.26. passwordcheck</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/pgbuffercache.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgcrypto.html" title="F.28. pgcrypto">F.28. pgcrypto <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.27\. pg\_buffercache { id="PGBUFFERCACHE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgbuffercache.html#id-1.11.7.37.7">F.27.1. La vue <code class="structname">pg_buffercache</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#id-1.11.7.37.8">F.27.2. Affichage en sortie</a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#id-1.11.7.37.9">F.27.3. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.37.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_buffercache</code> fournit un moyen pour
  examiner ce qui se passe dans le cache partagé en temps réel.
 </p><a id="id-1.11.7.37.4" class="indexterm"></a><p>
  Ce module propose une fonction C, <code class="function">pg_buffercache_pages</code>,
  qui renvoie un ensemble d'enregistrements, ainsi qu'une vue,
  <code class="structname">pg_buffercache</code>, qui englobe la fonction pour une
  utilisation facilitée.
 </p><p>
  Par défaut, l'utilisation est restreinte aux superutilisateurs et aux rôles
  disposant des attributs du rôle <code class="literal">pg_monitor</code>. L'accès peut
  être accordé à d'autres rôle en utilisant <code class="command">GRANT</code>.
 </p></div>

### F\.27\.1\. La vue <code class="structname">pg\_buffercache</code> { id="id-1.11.7.37.7" }

<div class="pgContent"><p>
   Voici la définition des colonnes exposées par la vue affichée dans <a class="xref" href="pgbuffercache.html#PGBUFFERCACHE-COLUMNS" title="Tableau F.15. Colonnes de pg_buffercache">Tableau F.15</a> :
  </p><div class="table" id="PGBUFFERCACHE-COLUMNS"><p class="title"><strong>Tableau F.15. Colonnes de <code class="structname">pg_buffercache</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_buffercache" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">bufferid</code> <code class="type">integer</code>
       </p>
       <p>
        ID, qui va de 1 à <code class="varname">shared_buffers</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relfilenode</code> <code class="type">oid</code>
        (references <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relfilenode</code>)
       </p>
       <p>
        Numéro filenode de la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reltablespace</code> <code class="type">oid</code>
        (references <a class="link" href="catalog-pg-tablespace.html" title="53.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du tablespace de la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reldatabase</code> <code class="type">oid</code>
        (references <a class="link" href="catalog-pg-database.html" title="53.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la base de données de la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relforknumber</code> <code class="type">smallint</code>
       </p>
       <p>
        Numéro du fork dans la relation ; voir
        <code class="filename">common/relpath.h</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relblocknumber</code> <code class="type">bigint</code>
       </p>
       <p>
        Numéro de page dans la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">isdirty</code> <code class="type">boolean</code>
       </p>
       <p>
        Page modifiée ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usagecount</code> <code class="type">smallint</code>
       </p>
       <p>
        Compteur d'accès clock-sweep
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pinning_backends</code> <code class="type">integer</code>
       </p>
       <p>
        Nombre de processus serveur en accès sur ce bloc
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Il y a une ligne pour chaque tampon dans le cache partagé. Les tampons
   inutilisés sont affichés avec des champs NULL sauf pour
   <code class="structfield">bufferid</code>. Les catalogues systèmes partagés sont
   affichés comme appartenant à la base de données zéro.
  </p><p>
   Comme le cache est partagé par toutes les bases de données, il y aura
   des pages de relations n'appartenant pas à la base de données courante.
   Cela signifie qu'il pourrait y avoir des lignes sans correspondance dans
   <code class="structname">pg_class</code>, ou qu'il pourrait y avoir des jointures
   incorrectes. Si vous essayez une jointure avec
   <code class="structname">pg_class</code>, une bonne idée est de restreindre la
   jointure aux lignes ayant un <code class="structfield">reldatabase</code> égal
   à l'OID de la base de données actuelle ou à zéro.
  </p><p>
   Comme des verrous du gestionnaire de tampons ne sont pas acquis pour copier
   les données d'état du tampon que la vue affichera, accéder à la vue
   <code class="structname">pg_buffercache</code> a moins d'impact sur l'activité
   normale du tampon, mais il ne fournit pas un ensemble cohérent de résultats
   sur tous les tampons. Néanmoins, nous nous assurons que l'information de
   chaque tampon est cohérente avec lui-même.
  </p></div>

### F\.27\.2\. Affichage en sortie { id="id-1.11.7.37.8" }

<div class="pgContent"><pre class="screen">
  regression=# SELECT n.nspname, c.relname, count(*) AS buffers
               FROM pg_buffercache b JOIN pg_class c
               ON b.relfilenode = pg_relation_filenode(c.oid) AND
                  b.reldatabase IN (0, (SELECT oid FROM pg_database
                                        WHERE datname = current_database()))
               JOIN pg_namespace n ON n.oid = c.relnamespace
               GROUP BY n.nspname, c.relname
               ORDER BY 3 DESC
               LIMIT 10;

  nspname   |        relname         | buffers
------------+------------------------+---------
 public     | delete_test_table      |     593
 public     | delete_test_table_pkey |     494
 pg_catalog | pg_attribute           |     472
 public     | quad_poly_tbl          |     353
 public     | tenk2                  |     349
 public     | tenk1                  |     349
 public     | gin_test_idx           |     306
 pg_catalog | pg_largeobject         |     206
 public     | gin_test_tbl           |     188
 public     | spgist_text_tbl        |     182
  (10 rows)
  </pre></div>

### F\.27\.3\. Auteurs { id="id-1.11.7.37.9" }

<div class="pgContent"><p>
   Mark Kirkwood <code class="email">&lt;<a class="email" href="mailto:markir@paradise.net.nz">markir@paradise.net.nz</a>&gt;</code>
  </p><p>
   Suggestions de conception : Neil Conway <code class="email">&lt;<a class="email" href="mailto:neilc@samurai.com">neilc@samurai.com</a>&gt;</code>
  </p><p>
   Conseils pour le débogage : Tom Lane <code class="email">&lt;<a class="email" href="mailto:tgl@sss.pgh.pa.us">tgl@sss.pgh.pa.us</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="passwordcheck.html" title="F.26. passwordcheck"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.26. passwordcheck</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/pgbuffercache.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgcrypto.html" title="F.28. pgcrypto">F.28. pgcrypto <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/pgbuffercache.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgbuffercache.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
