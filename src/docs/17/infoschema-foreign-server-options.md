---
title: "35.28. foreign_server_options"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">foreign_server_options</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-foreign-server-options.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-foreign-server-options.html">16</a> / <a href="../15/infoschema-foreign-server-options.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-foreign-data-wrappers.html" title="35.27. foreign_data_wrappers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-foreign-servers.html" title="35.29. foreign_servers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.27. <code class="literal">foreign_data_wrappers</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.29. <code class="literal">foreign_servers</code></td></tr></table></div></div>

## 35\.28\. <code class="literal">foreign\_server\_options</code> { id="INFOSCHEMA-FOREIGN-SERVER-OPTIONS" }

<div class="pgContent"><p>
   La vue <code class="literal">foreign_server_options</code> contient toutes les options
   définies pour les serveurs distants de la base de données en cours. Ne sont
   affichés que les serveurs distants pour lesquels l'utilisateur connecté a
   des droits (qu'il soit propriétaire ou qu'il ait quelques droits dessus).
  </p><div class="table" id="id-1.7.6.32.3"><p class="title"><strong>Tableau 35.26. Colonnes de <code class="structname">foreign_server_options</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de foreign_server_options" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_server_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le serveur
        distant (toujours la base de données en cours)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_server_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du serveur distant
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
