<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.25. enabled_roles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-element-types.html" title="37.24. element_types" /><link rel="next" href="infoschema-foreign-data-wrapper-options.html" title="37.26. foreign_data_wrapper_options" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">enabled_roles</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-element-types.html" title="37.24. element_types">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-foreign-data-wrapper-options.html" title="37.26. foreign_data_wrapper_options">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.24. <code class="literal">element_types</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.26. <code class="literal">foreign_data_wrapper_options</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-ENABLED-ROLES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.25. <code class="literal">enabled_roles</code> <a href="#INFOSCHEMA-ENABLED-ROLES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">enabled_roles</code> identifie les <span class="quote">« <span class="quote">rôles
    actuellement actifs</span> »</span>. Les rôles actifs sont définis
   récursivement comme l'utilisateur courant avec tous les rôles qui ont été
   donnés aux rôles activés avec l'héritage automatique. En d'autres termes,
   ce sont les rôles dont l'utilisateur courant est automatiquement membre,
   par héritage direct ou indirect.
   <a id="id-1.7.6.29.2.3" class="indexterm"></a>
   <a id="id-1.7.6.29.2.4" class="indexterm"></a>
  </p><p>
   Pour la vérification des permissions, l'ensemble des <span class="quote">« <span class="quote">rôles applicables</span> »</span>
   est appliqué, ce qui peut être plus large que l'ensemble des rôles
   actifs. Il est, de ce fait, généralement préférable d'utiliser la vue
   <code class="literal">applicable_roles</code> à la place de celle-ci ; Voir
   <a class="xref" href="infoschema-applicable-roles.html" title="37.5. applicable_roles">Section 37.5</a> pour des détails sur la vue
   <code class="literal">applicable_roles</code>.
  </p><div class="table" id="id-1.7.6.29.4"><p class="title"><strong>Tableau 37.23. Colonnes de <code class="structname">enabled_roles</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de enabled_roles" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">role_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom d'un rôle
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>