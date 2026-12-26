<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.6. pg_attrdef</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-amproc.html" title="53.5. pg_amproc" /><link rel="next" href="catalog-pg-attribute.html" title="53.7. pg_attribute" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_attrdef</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-amproc.html" title="53.5. pg_amproc">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-attribute.html" title="53.7. pg_attribute">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.5. <code class="structname">pg_amproc</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.7. <code class="structname">pg_attribute</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-ATTRDEF"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.6. <code class="structname">pg_attrdef</code> <a href="#CATALOG-PG-ATTRDEF" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.8.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_attrdef</code> stocke les valeurs par
   défaut des colonnes. Les informations principales des colonnes sont stockées
   dans <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.
   Seules les colonnes pour lesquelles une valeur par défaut est explicitement
   indiquée (quand la table est créée ou quand une colonne est ajoutée) ont
   une entrée dans <code class="structname">pg_attrdef</code>.
  </p><div class="table" id="id-1.10.4.8.4"><p class="title"><strong>Tableau 53.6. Colonnes de <code class="structname">pg_attrdef</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_attrdef" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">adrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La table à laquelle appartient la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">adnum</code> <code class="type">int2</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        Numéro de la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">adbin</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        La valeur par défaut de la colonne, dans la représentation
        <code class="function">nodeToString()</code>. Utilisez <code class="literal">pg_get_expr(adbin,
         adrelid)</code> pour la convertir en une expression SQL.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>