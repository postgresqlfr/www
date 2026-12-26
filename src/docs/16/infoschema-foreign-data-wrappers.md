<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.27. foreign_data_wrappers</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-foreign-data-wrapper-options.html" title="37.26. foreign_data_wrapper_options" /><link rel="next" href="infoschema-foreign-server-options.html" title="37.28. foreign_server_options" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">foreign_data_wrappers</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-foreign-data-wrapper-options.html" title="37.26. foreign_data_wrapper_options">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-foreign-server-options.html" title="37.28. foreign_server_options">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.26. <code class="literal">foreign_data_wrapper_options</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.28. <code class="literal">foreign_server_options</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-FOREIGN-DATA-WRAPPERS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.27. <code class="literal">foreign_data_wrappers</code> <a href="#INFOSCHEMA-FOREIGN-DATA-WRAPPERS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">foreign_data_wrappers</code> contient tous les wrappers
   de données distantes définis dans le base de données en cours. Seuls sont
   affichés les wrappers pour lesquels l'utilisateur connecté a accès
   (qu'il soit propriétaire ou qu'il ait des droits dessus).
  </p><div class="table" id="id-1.7.6.31.3"><p class="title"><strong>Tableau 37.25. Colonnes de <code class="structname">foreign_data_wrappers</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de foreign_data_wrappers" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_data_wrapper_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le wrapper de données
        distantes (toujours la base de données en cours)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_data_wrapper_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du wrapper
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">authorization_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du propriétaire du serveur distant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">library_name</code> <code class="type">character_data</code>
       </p>
       <p>
        Nom du fichier de la bibliothèque implémentant ce wrapper
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_data_wrapper_language</code> <code class="type">character_data</code>
       </p>
       <p>
        Langage utilisé pour implémenter ce wrapper
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>