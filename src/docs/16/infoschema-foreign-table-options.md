---
title: "37.30. foreign_table_options"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">foreign_table_options</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-foreign-table-options.html">18</a> / <a href="../17/infoschema-foreign-table-options.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-foreign-table-options.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-foreign-servers.html" title="37.29. foreign_servers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-foreign-tables.html" title="37.31. foreign_tables">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.29. <code class="literal">foreign_servers</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.31. <code class="literal">foreign_tables</code></td></tr></table></div></div>

## 37\.30\. <code class="literal">foreign\_table\_options</code> { id="INFOSCHEMA-FOREIGN-TABLE-OPTIONS" }

<div class="pgContent"><p>
   La vue <code class="literal">foreign_table_options</code> contient toutes les
   options définies pour les tables distantes de la base de données
   courante. Seules sont affichées les tables distantes accessibles par
   l'utilisateur courant (soit parce qu'il en est le propriétaire soit
   parce qu'il dispose de droits particuliers).
  </p><div class="table" id="id-1.7.6.34.3"><p class="title"><strong>Tableau 37.28. Colonnes de <code class="structname">foreign_table_options</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de foreign_table_options" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la table distante
        (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la table distante
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">foreign_table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table distante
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
