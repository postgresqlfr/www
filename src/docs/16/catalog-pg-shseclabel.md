<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.50. pg_shseclabel</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-shdescription.html" title="53.49. pg_shdescription" /><link rel="next" href="catalog-pg-statistic.html" title="53.51. pg_statistic" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_shseclabel</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-shdescription.html" title="53.49. pg_shdescription">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-statistic.html" title="53.51. pg_statistic">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.49. <code class="structname">pg_shdescription</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.51. <code class="structname">pg_statistic</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-SHSECLABEL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.50. <code class="structname">pg_shseclabel</code> <a href="#CATALOG-PG-SHSECLABEL" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.52.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_shseclabel</code> stocke les labels de
   sécurité pour les objets partagés du serveur. Les labels de sécurité
   peuvent être manipulés avec la commande <a class="link" href="sql-security-label.html" title="SECURITY LABEL"><code class="command">SECURITY LABEL</code></a>.
   Pour une façon plus simple de voir les labels de sécurité, voir <a class="xref" href="view-pg-seclabels.html" title="54.22. pg_seclabels">Section 54.22</a>.
  </p><p>
   Voir aussi <a class="link" href="catalog-pg-seclabel.html" title="53.46. pg_seclabel"><code class="structname">pg_seclabel</code></a>,
   qui réalise une fonction similaire pour les labels de sécurité sur des objets
   internes à une base de données.
  </p><p>
   Contrairement à la plupart des catalogues systèmes,
   <code class="structname">pg_shseclabel</code> est partagé entre toutes les bases
   de données d'une instance ; il n'existe qu'une copie de
   <code class="structname">pg_shseclabel</code> par instance, et non pas une par
   base de données.
  </p><div class="table" id="id-1.10.4.52.6"><p class="title"><strong>Tableau 53.50. Colonnes de <code class="structname">pg_shseclabel</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_shseclabel" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objoid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet auquel s'applique ce label de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système où cet objet apparaît
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">provider</code> <code class="type">text</code>
       </p>
       <p>
        Le fournisseur de label associé avec ce label
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">label</code> <code class="type">text</code>
       </p>
       <p>
        Le label de sécurité appliqué à cet objet
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>