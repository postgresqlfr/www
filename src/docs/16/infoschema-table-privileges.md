<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.53. table_privileges</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-table-constraints.html" title="37.52. table_constraints" /><link rel="next" href="infoschema-tables.html" title="37.54. tables" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">table_privileges</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-table-constraints.html" title="37.52. table_constraints">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-tables.html" title="37.54. tables">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.52. <code class="literal">table_constraints</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.54. <code class="literal">tables</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-TABLE-PRIVILEGES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.53. <code class="literal">table_privileges</code> <a href="#INFOSCHEMA-TABLE-PRIVILEGES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">table_privileges</code> identifie tous les privilèges
   accordés, à un rôle actif ou par une rôle actif, sur des tables ou vues.
   Il y a une ligne par combinaison table, donneur, bénéficiaire.
  </p><div class="table" id="id-1.7.6.57.3"><p class="title"><strong>Tableau 37.51. Colonnes de <code class="structname">table_privileges</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de table_privileges" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle qui a accordé le privilège
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle bénéficiaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type de privilège : <code class="literal">SELECT</code>,
        <code class="literal">INSERT</code>, <code class="literal">UPDATE</code>,
        <code class="literal">DELETE</code>, <code class="literal">TRUNCATE</code>,
        <code class="literal">REFERENCES</code> ou <code class="literal">TRIGGER</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être transmis,
        <code class="literal">NO</code> sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">with_hierarchy</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        Dans le standard SQL, <code class="literal">WITH HIERARCHY OPTION</code>
        est un (sous-)droit séparé autorisant certaines opérations sur
        la hiérarchie de l'héritage des tables. Dans PostgreSQL, ceci est
        inclus dans le droit <code class="literal">SELECT</code>, donc cette
        colonne affiche <code class="literal">YES</code> si le droit est
        <code class="literal">SELECT</code>, et <code class="literal">NO</code> sinon.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>