<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.56. triggered_update_columns</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-transforms.html" title="37.55. transforms" /><link rel="next" href="infoschema-triggers.html" title="37.57. triggers" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">triggered_update_columns</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-transforms.html" title="37.55. transforms">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-triggers.html" title="37.57. triggers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.55. <code class="literal">transforms</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.57. <code class="literal">triggers</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-TRIGGERED-UPDATE-COLUMNS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.56. <code class="literal">triggered_update_columns</code> <a href="#INFOSCHEMA-TRIGGERED-UPDATE-COLUMNS" class="id_link">#</a></h2></div></div></div><p>
   Pour les triggers de la base de données actuelle qui spécifient une liste
   de colonnes (comme <code class="literal">UPDATE OF colonne1, colonne2</code>), la
   vue <code class="literal">triggered_update_columns</code> identifie ces colonnes.
   Les triggers qui ne spécifient pas une liste de colonnes ne sont pas
   inclus dans cette vue. Seules sont affichées les colonnes que l'utilisateur
   actuel possède ou poru lesquelles l'utilisateur a des droits autre que
   <code class="literal">SELECT</code>.
  </p><div class="table" id="id-1.7.6.60.3"><p class="title"><strong>Tableau 37.54. Colonnes de <code class="structname">triggered_update_columns</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de triggered_update_columns" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient le trigger (toujours la
        base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient le trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la table sur laquelle est défini le trigger
        (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la table sur laquelle est défini le
        trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table sur laquelle est défini le trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_column</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la colonne sur laquelle est défini le trigger
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>