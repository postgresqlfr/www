<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.48. sql_features</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-sequences.html" title="37.47. sequences" /><link rel="next" href="infoschema-sql-implementation-info.html" title="37.49. sql_implementation_info" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">sql_features</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-sequences.html" title="37.47. sequences">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-sql-implementation-info.html" title="37.49. sql_implementation_info">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.47. <code class="literal">sequences</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.49. <code class="literal">sql_implementation_info</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-SQL-FEATURES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.48. <code class="literal">sql_features</code> <a href="#INFOSCHEMA-SQL-FEATURES" class="id_link">#</a></h2></div></div></div><p>
   La table <code class="literal">sql_features</code> contient des informations sur les
   fonctionnalités officielles définies dans le standard SQL et supportées par
   <span class="productname">PostgreSQL</span>. Ce sont les mêmes informations que
   celles présentées dans l'<a class="xref" href="features.html" title="Annexe D. Conformité SQL">Annexe D</a>. D'autres informations
   de fond y sont disponibles.
  </p><div class="table" id="id-1.7.6.52.3"><p class="title"><strong>Tableau 37.46. Colonnes de <code class="structname">sql_features</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de sql_features" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">feature_id</code> <code class="type">character_data</code>
       </p>
       <p>
        Chaîne identifiant la fonctionnalité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">feature_name</code> <code class="type">character_data</code>
       </p>
       <p>
        Nom descriptif de la fonctionnalité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sub_feature_id</code> <code class="type">character_data</code>
       </p>
       <p>
        Chaîne identifiant la sous-fonctionnalité ou chaîne de
        longueur NULL s'il ne s'agit pas d'une sous-fonctionnalité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sub_feature_name</code> <code class="type">character_data</code>
       </p>
       <p>
        Nom descriptif de la sous-fonctionnalité ou chaîne de
        longueur NULL s'il ne s'agit pas d'une sous-fonctionnalité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_supported</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la fonctionnalité est complètement supportée
        par la version actuelle de <span class="productname">PostgreSQL</span>, <code class="literal">NO</code> sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_verified_by</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours NULL car le groupe de développement
        <span class="productname">PostgreSQL</span> ne réalise pas de tests formels
        sur la conformité des fonctionnalités
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">comments</code> <code class="type">character_data</code>
       </p>
       <p>
        Un commentaire éventuel sur le statut du support de la
        fonctionnalité
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>