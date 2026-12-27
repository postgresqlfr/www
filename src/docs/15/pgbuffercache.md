---
title: "F.27. pg_buffercache"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_buffercache</span><div class="supported-versions">Supported Versions: <a href="../18/pgbuffercache.html">18</a> / <a href="../17/pgbuffercache.html">17</a> / <a href="../16/pgbuffercache.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="passwordcheck.html" title="F.26. passwordcheck">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgcrypto.html" title="F.28. pgcrypto">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.26. passwordcheck </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> F.28. pgcrypto</td></tr></table></div></div>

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
  </p></div>
