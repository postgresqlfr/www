---
title: "37.61. user_mapping_options"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">user_mapping_options</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-user-mapping-options.html">18</a> / <a href="../17/infoschema-user-mapping-options.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-user-mapping-options.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-user-defined-types.html" title="37.60. user_defined_types">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-user-mappings.html" title="37.62. user_mappings">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.60. <code class="literal">user_defined_types</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.62. <code class="literal">user_mappings</code></td></tr></table></div></div>

## 37\.61\. <code class="literal">user\_mapping\_options</code> { id="INFOSCHEMA-USER-MAPPING-OPTIONS" }

<div class="pgContent"><p>
   La vue <code class="literal">user_mapping_options</code> contient toutes les options
   définies pour les correspondances d'utilisateur définies dans la base de
   données en cours. Seules sont affichées les correspondances pour lesquelles
   le serveur distant correspondant peut être accédé par l'utilisateur
   connecté (qu'il en soit le propriétaire ou qu'il ait quelques droits dessus).
  </p><div class="table" id="id-1.7.6.65.3"><p class="title"><strong>Tableau 37.59. Colonnes de <code class="structname">user_mapping_options</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de user_mapping_options" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">authorization_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de l'utilisateur,
        ou <code class="literal">PUBLIC</code> si la correspondance est publique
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
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">option_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom d'une option
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">option_value</code> <code class="type">character_data</code>
       </p>
       <p>
        Valeur de l'option. Cette colonne s'affichera comme NULL sauf si
        l'utilisateur connecté est l'utilisateur en cours de correspondance ou
        si la correspondance est pour <code class="literal">PUBLIC</code> et que l'utilisateur
        connecté est le propriétaire de la base de données ou un superutilisateur.
        Le but est de protéger les informations de mot de passe stockées comme
        option.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
