<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.15. column_privileges</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-column-options.html" title="37.14. column_options" /><link rel="next" href="infoschema-column-udt-usage.html" title="37.16. column_udt_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">column_privileges</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-column-options.html" title="37.14. column_options">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-column-udt-usage.html" title="37.16. column_udt_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.14. <code class="literal">column_options</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.16. <code class="literal">column_udt_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-COLUMN-PRIVILEGES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.15. <code class="literal">column_privileges</code> <a href="#INFOSCHEMA-COLUMN-PRIVILEGES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">column_privileges</code> identifie tous les droits
   octroyés sur les colonnes à un rôle couramment actif ou par un rôle
   couramment actif. Il existe une ligne pour chaque combinaison colonne,
   donneur (<span class="foreignphrase"><em class="foreignphrase">grantor</em></span>) et receveur
   (<span class="foreignphrase"><em class="foreignphrase">grantee</em></span>).
  </p><p>
   Si un droit a été donné sur une table entière, il s'affichera dans cette vue
   comme un droit sur chaque colonne, mais seulement pour les types de droits
   où la granularité par colonne est possible :
   <code class="literal">SELECT</code>, <code class="literal">INSERT</code>,
   <code class="literal">UPDATE</code>, <code class="literal">REFERENCES</code>.
  </p><div class="table" id="id-1.7.6.19.4"><p class="title"><strong>Tableau 37.13. Colonnes de <code class="structname">column_privileges</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de column_privileges" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle ayant accordé le privilège
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle receveur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la table qui contient la
        colonne (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la table qui contient la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table qui contient la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">column_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type de privilège : <code class="literal">SELECT</code>,
        <code class="literal">INSERT</code>, <code class="literal">UPDATE</code> ou
        <code class="literal">REFERENCES</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être accordé,
        <code class="literal">NO</code> sinon
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>