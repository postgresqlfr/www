<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.42. pg_publication_rel</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-publication-namespace.html" title="53.41. pg_publication_namespace" /><link rel="next" href="catalog-pg-range.html" title="53.43. pg_range" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_publication_rel</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-publication-namespace.html" title="53.41. pg_publication_namespace">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-range.html" title="53.43. pg_range">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.41. <code class="structname">pg_publication_namespace</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.43. <code class="structname">pg_range</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-PUBLICATION-REL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.42. <code class="structname">pg_publication_rel</code> <a href="#CATALOG-PG-PUBLICATION-REL" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.44.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_publication_rel</code> contient la
   correspondance entre relations et publications dans la base de données.
   C'est une correspondance N-N (plusieurs à plusieurs). Voir aussi <a class="xref" href="view-pg-publication-tables.html" title="54.17. pg_publication_tables">Section 54.17</a> pour une meilleure vision de cette
   information.
  </p><div class="table" id="id-1.10.4.44.4"><p class="title"><strong>Tableau 53.42. Colonnes de <code class="structname">pg_publication_rel</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_publication_rel" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">prpubid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-publication.html" title="53.40. pg_publication"><code class="structname">pg_publication</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Référence à la publication
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Référence à la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
      <code class="structfield">prqual</code> <code class="type">pg_node_tree</code>
      </p>
      <p>
       Arbre d'expression (dans la représentation de
       <code class="function">nodeToString()</code> pour la condition qualifiante de la
       publication de la relation.  NULL s'il n'y a pas de condition qualifiante
       de la publication.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">prattrs</code> <code class="type">int2vector</code>
       (references <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
      </p>
      <p>
       Tableau de valeurs qui indique les colonnes de table qui font partie de
       la publication. Par exemple, une valeur de <code class="literal">1 3</code>
       signifie que les première et troisième colonnes sont publiées.  Une
       valeur NULL indique que toutes les colonnes sont publiées.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>