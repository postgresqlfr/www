<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.46. pg_seclabel</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-rewrite.html" title="53.45. pg_rewrite" /><link rel="next" href="catalog-pg-sequence.html" title="53.47. pg_sequence" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_seclabel</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-rewrite.html" title="53.45. pg_rewrite">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-sequence.html" title="53.47. pg_sequence">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.45. <code class="structname">pg_rewrite</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.47. <code class="structname">pg_sequence</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-SECLABEL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.46. <code class="structname">pg_seclabel</code> <a href="#CATALOG-PG-SECLABEL" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.48.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_seclabel</code> stocke les
   informations sur les labels de sécurité des objets de la base de
   données. Les labels de sécurité peuvent être manipulés avec la
   commande <a class="link" href="sql-security-label.html" title="SECURITY LABEL"><code class="command">SECURITY LABEL</code></a>.
   Pour visualiser plus facilement les labels de sécurité, voir <a class="xref" href="view-pg-seclabels.html" title="54.22. pg_seclabels">Section 54.22</a>.
  </p><p>
   Voir aussi <a class="link" href="catalog-pg-shseclabel.html" title="53.50. pg_shseclabel"><code class="structname">pg_shseclabel</code></a>,
   qui réaliser une opération similaire pour les labels de sécurité des objets globaux/partagés.
  </p><div class="table" id="id-1.10.4.48.5"><p class="title"><strong>Tableau 53.46. Colonnes de <code class="structname">pg_seclabel</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_seclabel" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objoid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet concerné par ce label de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système où cet objet apparaît
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour un label de sécurité sur la colonne d'une table, cette
        colonne correspond au numéro de colonne
        (<code class="structfield">objoid</code> et
        <code class="structfield">classoid</code> font référence à la table
        elle-même). Pour tous les autres types d'objet, cette colonne
        vaut zéro.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">provider</code> <code class="type">text</code>
       </p>
       <p>
        Le fournisseur du label associé avec ce label.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">label</code> <code class="type">text</code>
       </p>
       <p>
        Le label de sécurité appliqué sur cet objet.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>