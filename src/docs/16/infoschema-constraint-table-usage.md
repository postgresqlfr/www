<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.19. constraint_table_usage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-constraint-column-usage.html" title="37.18. constraint_column_usage" /><link rel="next" href="infoschema-data-type-privileges.html" title="37.20. data_type_privileges" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">constraint_table_usage</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-constraint-column-usage.html" title="37.18. constraint_column_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-data-type-privileges.html" title="37.20. data_type_privileges">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.18. <code class="literal">constraint_column_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.20. <code class="literal">data_type_privileges</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-CONSTRAINT-TABLE-USAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.19. <code class="literal">constraint_table_usage</code> <a href="#INFOSCHEMA-CONSTRAINT-TABLE-USAGE" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">constraint_table_usage</code> identifie toutes les
   tables de la base de données courante utilisées par des contraintes et
   possédées par un rôle actuellement activé. (Cela diffère de la vue
   <code class="literal">table_constraints</code> qui identifie toutes les contraintes
   et la table où elles sont définies.) Pour une contrainte de clé étrangère,
   cette vue identifie la table que la clé étrangère référence. Pour une
   contrainte d'unicité ou de clé primaire, cette vue identifie simplement la table
   à laquelle appartient la contrainte. Les contraintes de vérification et les
   contraintes de non nullité (NOT NULL) ne sont pas incluses dans cette vue.
  </p><div class="table" id="id-1.7.6.23.3"><p class="title"><strong>Tableau 37.17. Colonnes de <code class="structname">constraint_table_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de constraint_table_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la table utilisée par quelques
        contraintes (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la table utilisée par quelque contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table utilisée par quelque contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la contrainte
        (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la contrainte
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>