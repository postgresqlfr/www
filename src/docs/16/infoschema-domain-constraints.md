<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.21. domain_constraints</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-data-type-privileges.html" title="37.20. data_type_privileges" /><link rel="next" href="infoschema-domain-udt-usage.html" title="37.22. domain_udt_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">domain_constraints</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-data-type-privileges.html" title="37.20. data_type_privileges">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-domain-udt-usage.html" title="37.22. domain_udt_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.20. <code class="literal">data_type_privileges</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.22. <code class="literal">domain_udt_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-DOMAIN-CONSTRAINTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.21. <code class="literal">domain_constraints</code> <a href="#INFOSCHEMA-DOMAIN-CONSTRAINTS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">domain_constraints</code> contient toutes les contraintes
   appartenant à des domaines définis dans la base de données courante. Seuls
   sont affichés les contraintes auxquelles l'utilisateur a accès (soit parce qu'il
   en est le propriétaire, soit parce qu'il possède certains droits dessus).
  </p><div class="table" id="id-1.7.6.25.3"><p class="title"><strong>Tableau 37.19. Colonnes de <code class="structname">domain_constraints</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de domain_constraints" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la contrainte (toujours la
        base de données courante)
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
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le domaine (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le domaine
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du domaine
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_deferrable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la vérification de la contrainte
        peut être différée,
        <code class="literal">NO</code> sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">initially_deferred</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la vérification de la contrainte, qui peut
        être différée, est initialement différée, <code class="literal">NO</code> sinon
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>