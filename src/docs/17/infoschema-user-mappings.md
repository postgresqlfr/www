---
title: "35.62. user_mappings"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">user_mappings</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-user-mappings.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-user-mappings.html">16</a> / <a href="../15/infoschema-user-mappings.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-user-mapping-options.html" title="35.61. user_mapping_options">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-view-column-usage.html" title="35.63. view_column_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.61. <code class="literal">user_mapping_options</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.63. <code class="literal">view_column_usage</code></td></tr></table></div></div>

## 35\.62\. <code class="literal">user\_mappings</code> { id="INFOSCHEMA-USER-MAPPINGS" }

<div class="pgContent"><p>
   La vue <code class="literal">user_mappings</code> contient toutes les correspondances
   utilisateurs définies dans la base de données en cours. Seules sont affichées
   les correspondances pour lesquelles le serveur distant correspondant peut
   être accédé par l'utilisateur connecté (qu'il en soit le propriétaire ou
   qu'il ait quelques droits dessus).
  </p><div class="table" id="id-1.7.6.66.3"><p class="title"><strong>Tableau 35.60. Colonnes de <code class="structname">user_mappings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de user_mappings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">authorization_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de l'utilisateur en cours de correspondance ou
        <code class="literal">PUBLIC</code> si la correspondance est publique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_server_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données dans laquelle est défini le serveur
        distant correspondant (toujours la base de données en cours)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_server_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du serveur distant utilisé par cette correspondance
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
