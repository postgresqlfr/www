<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.38. role_udt_grants</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-role-table-grants.html" title="37.37. role_table_grants" /><link rel="next" href="infoschema-role-usage-grants.html" title="37.39. role_usage_grants" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">role_udt_grants</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-role-table-grants.html" title="37.37. role_table_grants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-role-usage-grants.html" title="37.39. role_usage_grants">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.37. <code class="literal">role_table_grants</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.39. <code class="literal">role_usage_grants</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-ROLE-UDT-GRANTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.38. <code class="literal">role_udt_grants</code> <a href="#INFOSCHEMA-ROLE-UDT-GRANTS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">role_udt_grants</code> a pour but d'identifier les
   droits <code class="literal">USAGE</code> donnés pour des types définis par l'utilisateur
   pour lesquels celui qui donne le droit et celui qui le reçoit sont des rôles
   actuellement activés. Plus d'informations sont disponibles dans
   <code class="literal">udt_privileges</code>. La seule réelle différence entre cette vue
   et <code class="literal">udt_privileges</code> est que cette vue omet les objets qui
   ont été rendus accessibles à l'utilisateur courant par le biais du
   pseudo-rôle <code class="literal">PUBLIC</code>. Comme les types de données n'ont pas
   vraiment de droits dans PostgreSQL, et disposent seulement d'un droit implicite
   à <code class="literal">PUBLIC</code>, cette vue est vide.
  </p><div class="table" id="id-1.7.6.42.3"><p class="title"><strong>Tableau 37.36. Colonnes de <code class="structname">role_udt_grants</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de role_udt_grants" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Column Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le nom du rôle qui a donné le droit
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le nom du rôle à qui le droit a été donné
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le type (toujours la base de données
        courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours <code class="literal">TYPE USAGE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être donné,
        <code class="literal">NO</code> sinon
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>