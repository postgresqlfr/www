<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.43. pg_range</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-publication-rel.html" title="53.42. pg_publication_rel" /><link rel="next" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_range</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-publication-rel.html" title="53.42. pg_publication_rel">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.42. <code class="structname">pg_publication_rel</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.44. <code class="structname">pg_replication_origin</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-RANGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.43. <code class="structname">pg_range</code> <a href="#CATALOG-PG-RANGE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.45.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_range</code> enregistre des informations
   sur les types range. Ce sont des informations supplémentaires à celles
   déjà disponibles dans
   <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.
  </p><div class="table" id="id-1.10.4.45.4"><p class="title"><strong>Tableau 53.43. Colonnes de <code class="structname">pg_range</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_range" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rngtypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du type range
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rngsubtype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du type élément (sous-type) du type range
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">rngmultitypid</code> <code class="type">oid</code>
       (references <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
      </p>
      <p>
       OID du type multirange pour ce type range
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rngcollation</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du collationnement utilisé pour les comparaisons d'intervalles,
        ou zéro si aucun
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rngsubopc</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la classe d'opérateurs du sous-type, utilisée pour les
        comparaisons d'intervalles
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rngcanonical</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la fonction de conversion d'une valeur range en sa forme
        canonique, ou zéro si aucune
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rngsubdiff</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la fonction de renvoi de la différence entre deux valeurs
        d'éléments, sous la forme d'un <code class="type">double precision</code>, ou zéro
        si aucune
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   <code class="structfield">rngsubopc</code> (et <code class="structfield">rngcollation</code>
   si le type de l'élément peut utilisé un collationnement) détermine l'ordre de
   tri utilisé par le type range. <code class="structfield">rngcanonical</code> est
   utilisé quand le type de l'élément est discret.
   <code class="structfield">rngsubdiff</code> est optionnel mais doit être fourni pour
   améliorer les performances des index GiST sur le type range.
  </p></div></div></body></html>