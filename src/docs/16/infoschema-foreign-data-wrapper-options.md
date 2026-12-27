---
title: "37.26. foreign_data_wrapper_options"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">foreign_data_wrapper_options</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-foreign-data-wrapper-options.html">18</a> / <a href="../17/infoschema-foreign-data-wrapper-options.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-foreign-data-wrapper-options.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-enabled-roles.html" title="37.25. enabled_roles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-foreign-data-wrappers.html" title="37.27. foreign_data_wrappers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.25. <code class="literal">enabled_roles</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.27. <code class="literal">foreign_data_wrappers</code></td></tr></table></div></div>

## 37\.26\. <code class="literal">foreign\_data\_wrapper\_options</code> { id="INFOSCHEMA-FOREIGN-DATA-WRAPPER-OPTIONS" }

<div class="pgContent"><p>
   La vue <code class="literal">foreign_data_wrapper_options</code> contient toutes
   les options définies par les wrappers de données distantes dans la base de
   données en cours. Seuls les wrappers accessibles par l'utilisateur connecté
   sont affichés (qu'il soit propriétaire ou qu'il ait des droits dessus).
  </p><div class="table" id="id-1.7.6.30.3"><p class="title"><strong>Tableau 37.24. Colonnes de <code class="structname">foreign_data_wrapper_options</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de foreign_data_wrapper_options" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_data_wrapper_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données dans laquelle est défini le wrapper
        de données distantes (toujours la base de connexion)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_data_wrapper_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du wrapper
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">option_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom d'une option
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">option_value</code> <code class="type">character_data</code>
       </p>
       <p>
        Valeur de l'option
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
