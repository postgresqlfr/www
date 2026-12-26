<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.47. pg_sequence</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-seclabel.html" title="53.46. pg_seclabel" /><link rel="next" href="catalog-pg-shdepend.html" title="53.48. pg_shdepend" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_sequence</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-seclabel.html" title="53.46. pg_seclabel">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-shdepend.html" title="53.48. pg_shdepend">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.46. <code class="structname">pg_seclabel</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.48. <code class="structname">pg_shdepend</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-SEQUENCE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.47. <code class="structname">pg_sequence</code> <a href="#CATALOG-PG-SEQUENCE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.49.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_sequence</code> contient des informations
   sur les séquences. Certaines de ces informations sur les séquences, comme le
   nom ou le schéma, sont dans
   <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.
  </p><div class="table" id="id-1.10.4.49.4"><p class="title"><strong>Tableau 53.47. Colonnes de <code class="structname">pg_sequence</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_sequence" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de l'enregistrement de cette séquence dans
        <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqtypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqstart</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur de démarrage de la sequence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqincrement</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur d'incrément de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqmax</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur maximale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqmin</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur minimale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqcache</code> <code class="type">int8</code>
       </p>
       <p>
        Taille du cache de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqcycle</code> <code class="type">bool</code>
       </p>
       <p>
        La séquence fait-elle un cycle
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>