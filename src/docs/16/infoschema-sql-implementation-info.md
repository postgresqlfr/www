<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.49. sql_implementation_info</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-sql-features.html" title="37.48. sql_features" /><link rel="next" href="infoschema-sql-parts.html" title="37.50. sql_parts" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">sql_implementation_info</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-sql-features.html" title="37.48. sql_features">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-sql-parts.html" title="37.50. sql_parts">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.48. <code class="literal">sql_features</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.50. <code class="literal">sql_parts</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-SQL-IMPLEMENTATION-INFO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.49. <code class="literal">sql_implementation_info</code> <a href="#INFOSCHEMA-SQL-IMPLEMENTATION-INFO" class="id_link">#</a></h2></div></div></div><p>
   La table <code class="literal">sql_inplementation_info</code> contient des
   informations sur différents aspects que le standard SQL laisse à la
   discrétion de l'implantation. Ces informations n'ont de réel intérêt que dans
   le contexte de l'interface ODBC ; les utilisateurs
   des autres interfaces leur trouveront certainement peu d'utilité.
   Pour cette raison, les éléments décrivant l'implantation
   ne sont pas décrits ici ; ils se trouvent dans la
   description de l'interface ODBC.
  </p><div class="table" id="id-1.7.6.53.3"><p class="title"><strong>Tableau 37.47. Colonnes de <code class="structname">sql_implementation_info</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de sql_implementation_info" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">implementation_info_id</code> <code class="type">character_data</code>
       </p>
       <p>
        Chaîne identifiant l'élément d'information d'implantation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">implementation_info_name</code> <code class="type">character_data</code>
       </p>
       <p>
        Nom descriptif de l'élément d'information d'implantation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">integer_value</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Valeur de l'élément d'information d'implantation, ou NULL si la valeur
        est contenue dans la colonne <code class="literal">character_value</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_value</code> <code class="type">character_data</code>
       </p>
       <p>
        Valeur de l'élément d'information d'implantation, ou NULL si la valeur
        est contenue dans la colonne
        <code class="literal">integer_value</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">comments</code> <code class="type">character_data</code>
       </p>
       <p>
        Un commentaire éventuel de l'élément d'information
        d'implantation
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>