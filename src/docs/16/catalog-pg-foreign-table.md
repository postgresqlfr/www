<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.25. pg_foreign_table</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server" /><link rel="next" href="catalog-pg-index.html" title="53.26. pg_index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_foreign_table</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-index.html" title="53.26. pg_index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.24. <code class="structname">pg_foreign_server</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.26. <code class="structname">pg_index</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-FOREIGN-TABLE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.25. <code class="structname">pg_foreign_table</code> <a href="#CATALOG-PG-FOREIGN-TABLE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.27.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_foreign_table</code> contient des
   informations supplémentaires sur les tables distantes. Une table
   distante est principalement représentée par une entrée dans le
   catalogue <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>,
   comme toute table
   ordinaire. Son entrée dans <code class="structname">pg_foreign_table</code>
   contient les informations pertinentes aux seules tables distantes, et
   pas aux autres types de relation.
  </p><div class="table" id="id-1.10.4.27.4"><p class="title"><strong>Tableau 53.25. Colonnes de <code class="structname">pg_foreign_table</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_foreign_table" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ftrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée dans le catalogue
        <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>
        pour cette table distante
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ftserver</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server"><code class="structname">pg_foreign_server</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du serveur distant pour cette table distante
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ftoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options de la table distante, sous la forme de chaînes
        <span class="quote">« <span class="quote">clé=valeur</span> »</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>