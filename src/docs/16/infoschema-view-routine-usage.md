<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.64. view_routine_usage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-view-column-usage.html" title="37.63. view_column_usage" /><link rel="next" href="infoschema-view-table-usage.html" title="37.65. view_table_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">view_routine_usage</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-view-column-usage.html" title="37.63. view_column_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-view-table-usage.html" title="37.65. view_table_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.63. <code class="literal">view_column_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.65. <code class="literal">view_table_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-VIEW-ROUTINE-USAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.64. <code class="literal">view_routine_usage</code> <a href="#INFOSCHEMA-VIEW-ROUTINE-USAGE" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">view_routine_usage</code> identifie toutes les
   routines (fonctions et procédures) utilisées dans la requête d'une
   vue (l'instruction <code class="command">SELECT</code> qui définit la vue). Une routine
   n'est incluse que si la routine appartient à un rôle actif.
  </p><div class="table" id="id-1.7.6.68.3"><p class="title"><strong>Tableau 37.62. Colonnes de <code class="structname">view_routine_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de view_routine_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base qui contient la vue (toujours la base en cours)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base qui contient la fonction (toujours la base en cours)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction. Voir <a class="xref" href="infoschema-routines.html" title="37.45. routines">Section 37.45</a> pour plus d'informations.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>