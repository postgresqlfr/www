<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.36. role_routine_grants</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-role-column-grants.html" title="37.35. role_column_grants" /><link rel="next" href="infoschema-role-table-grants.html" title="37.37. role_table_grants" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">role_routine_grants</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-role-column-grants.html" title="37.35. role_column_grants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-role-table-grants.html" title="37.37. role_table_grants">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.35. <code class="literal">role_column_grants</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.37. <code class="literal">role_table_grants</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-ROLE-ROUTINE-GRANTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.36. <code class="literal">role_routine_grants</code> <a href="#INFOSCHEMA-ROLE-ROUTINE-GRANTS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">role_routine_grants</code> identifie tous les privilèges
   de routine octriyés lorsque le donneur ou le bénéficiaire est un rôle actif.
   Plus d'informations sous <code class="literal">routine_privileges</code>. La seule
   différence réelle entre cette vue et <code class="literal">routine_privileges</code>
   est que cette vue omet les colonnes qui ont été rendues accessibles à
   l'utilisateur actuel en utilisant la commande GRANT pour <code class="literal">PUBLIC</code>.
  </p><div class="table" id="id-1.7.6.40.3"><p class="title"><strong>Tableau 37.34. Colonnes de <code class="structname">role_routine_grants</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de role_routine_grants" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">specific_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la fonction (toujours
        la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction. Voir la <a class="xref" href="infoschema-routines.html" title="37.45. routines">Section 37.45</a> pour plus d'informations.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">routine_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la fonction (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">routine_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">routine_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la fonction (peut être dupliqué en cas de
        surcharge)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours <code class="literal">EXECUTE</code> (seul type de privilège sur
        les fonctions)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être transmis,
        <code class="literal">NO</code> sinon
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>