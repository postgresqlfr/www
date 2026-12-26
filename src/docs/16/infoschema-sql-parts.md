<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.50. sql_parts</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-sql-implementation-info.html" title="37.49. sql_implementation_info" /><link rel="next" href="infoschema-sql-sizing.html" title="37.51. sql_sizing" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">sql_parts</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-sql-implementation-info.html" title="37.49. sql_implementation_info">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-sql-sizing.html" title="37.51. sql_sizing">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.49. <code class="literal">sql_implementation_info</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.51. <code class="literal">sql_sizing</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-SQL-PARTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.50. <code class="literal">sql_parts</code> <a href="#INFOSCHEMA-SQL-PARTS" class="id_link">#</a></h2></div></div></div><p>
   La table <code class="literal">sql_parts</code> contient des informations sur les
   parties du standard SQL supportées par <span class="productname">PostgreSQL</span>.
  </p><div class="table" id="id-1.7.6.54.3"><p class="title"><strong>Tableau 37.48. Colonnes de <code class="structname">sql_parts</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de sql_parts" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">feature_id</code> <code class="type">character_data</code>
       </p>
       <p>
        Une chaîne d'identification contenant le numéro de la partie
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">feature_name</code> <code class="type">character_data</code>
       </p>
       <p>
        Nom descriptif de la partie
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_supported</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si cette partie est complètement supportée par la
        version actuelle de <span class="productname">PostgreSQL</span>,
        <code class="literal">NO</code> dans le cas contraire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_verified_by</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours NULL, car les développeurs <span class="productname">PostgreSQL</span>
        ne testent pas officiellement la conformité des fonctionnalités
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">comments</code> <code class="type">character_data</code>
       </p>
       <p>
        Commentaires sur le statut du support de la partie
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>