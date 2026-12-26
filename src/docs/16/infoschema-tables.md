<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.54. tables</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-table-privileges.html" title="37.53. table_privileges" /><link rel="next" href="infoschema-transforms.html" title="37.55. transforms" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">tables</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-table-privileges.html" title="37.53. table_privileges">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-transforms.html" title="37.55. transforms">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.53. <code class="literal">table_privileges</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.55. <code class="literal">transforms</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-TABLES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.54. <code class="literal">tables</code> <a href="#INFOSCHEMA-TABLES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">tables</code> contient toutes les tables et vues définies
   dans la base de données courantes. Seules sont affichées les tables et vues
   auxquelles l'utilisateur courant a accès (parce qu'il en est le
   propriétaire ou qu'il possède certains privilèges).
  </p><div class="table" id="id-1.7.6.58.3"><p class="title"><strong>Tableau 37.52. Colonnes de <code class="structname">tables</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de tables" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la table (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type de table : <code class="literal">BASE TABLE</code> pour une table de
        base persistante (le type de table normal), <code class="literal">VIEW</code> pour
        une vue, <code class="literal">FOREIGN</code> pour une table distante
        ou <code class="literal">LOCAL TEMPORARY</code> pour une table temporaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">self_referencing_column_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reference_generation</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Si la table est une table typée, le nom de la base de données qui
        contient le type de données sous-jacent (toujours la base de données
        actuel), sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Si la table est une table typée, le nom du schéma qui contient le type
        de données sous-jacent, sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Si la table est une table typée, le nom du type de données sous-jacent,
        sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_insertable_into</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> s'il est possible d'insérer des données dans la
        table, <code class="literal">NO</code> dans le cas contraire. (Il est toujours
        possible d'insérer des données dans une table de base, pas forcément
        dans les vues.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_typed</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la table est une table typée,
        <code class="literal">NO</code> dans le cas contraire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">commit_action</code> <code class="type">character_data</code>
       </p>
       <p>
        Pas encore implémenté
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>