<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.39. role_usage_grants</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-role-udt-grants.html" title="37.38. role_udt_grants" /><link rel="next" href="infoschema-routine-column-usage.html" title="37.40. routine_column_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">role_usage_grants</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-role-udt-grants.html" title="37.38. role_udt_grants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-routine-column-usage.html" title="37.40. routine_column_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.38. <code class="literal">role_udt_grants</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.40. <code class="literal">routine_column_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-ROLE-USAGE-GRANTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.39. <code class="literal">role_usage_grants</code> <a href="#INFOSCHEMA-ROLE-USAGE-GRANTS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">role_usage_grants</code> identifie
   les privilèges d'<code class="literal">USAGE</code> sur différents types d'objets
   où le donneur ou le receveur des droits est un rôle actuellement activé.
   Plus d'informations sous <code class="literal">usage_privileges</code>.
   Dans le futur, cette vue pourrait contenir des informations plus utiles.
   La seule différence réelle entre
   cette vue et <code class="literal">usage_privileges</code> est que cette vue omet
   les colonnes qui ont été rendues accessibles à l'utilisateur actuel en
   utilisant la commande GRANT pour <code class="literal">PUBLIC</code>.
  </p><div class="table" id="id-1.7.6.43.3"><p class="title"><strong>Tableau 37.37. Colonnes de <code class="structname">role_usage_grants</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de role_usage_grants" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle qui a octroyé le privilège
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle bénéficiaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient l'objet (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient l'objet, if applicable,
        sinon une chaîne vide
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de l'objet
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_type</code> <code class="type">character_data</code>
       </p>
       <p>
        <code class="literal">COLLATION</code>, <code class="literal">DOMAIN</code>,
        <code class="literal">FOREIGN DATA WRAPPER</code>, <code class="literal">FOREIGN
         SERVER</code> ou <code class="literal">SEQUENCE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours <code class="literal">USAGE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être transmis,
        <code class="literal">NO</code> sinon
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>