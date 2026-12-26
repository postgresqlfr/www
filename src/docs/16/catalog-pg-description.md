<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.19. pg_description</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-depend.html" title="53.18. pg_depend" /><link rel="next" href="catalog-pg-enum.html" title="53.20. pg_enum" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_description</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-depend.html" title="53.18. pg_depend">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-enum.html" title="53.20. pg_enum">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.18. <code class="structname">pg_depend</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.20. <code class="structname">pg_enum</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-DESCRIPTION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.19. <code class="structname">pg_description</code> <a href="#CATALOG-PG-DESCRIPTION" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.21.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_description</code> stocke les descriptions
   (commentaires) optionnelles de chaque objet de la base de données. Les
   descriptions sont manipulées avec la commande <a class="link" href="sql-comment.html" title="COMMENT"><code class="command">COMMENT</code></a>
   et lues avec les commandes <code class="literal">\d</code>
   de <span class="application">psql</span>. <code class="structname">pg_description</code>
   contient les descriptions prédifinies de nombreux objets internes.
  </p><p>
   Voir aussi
   <a class="link" href="catalog-pg-shdescription.html" title="53.49. pg_shdescription"><code class="structname">pg_shdescription</code></a>,
   qui offre la même fonction pour les descriptions des
   objets partagés au sein d'un cluster.
  </p><div class="table" id="id-1.10.4.21.5"><p class="title"><strong>Tableau 53.19. Colonnes de <code class="structname">pg_description</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_description" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objoid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        OID de l'objet commenté
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du catalogue système dans lequel apparaît l'objet
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour un commentaire de colonne de table, le numéro de la colonne. Les champs
        <code class="structfield">objoid</code> et <code class="structfield">classoid</code>
        font référence à la
        table elle-même. Pour tous les autres types de données, cette colonne
        est à 0.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">description</code> <code class="type">text</code>
       </p>
       <p>
        Texte quelconque commentant l'objet
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>