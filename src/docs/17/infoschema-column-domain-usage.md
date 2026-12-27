---
title: "35.13. column_domain_usage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">column_domain_usage</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-column-domain-usage.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-column-domain-usage.html">16</a> / <a href="../15/infoschema-column-domain-usage.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-column-column-usage.html" title="35.12. column_column_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-column-options.html" title="35.14. column_options">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.12. <code class="literal">column_column_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.14. <code class="literal">column_options</code></td></tr></table></div></div>

## 35\.13\. <code class="literal">column\_domain\_usage</code> { id="INFOSCHEMA-COLUMN-DOMAIN-USAGE" }

<div class="pgContent"><p>
   La vue <code class="literal">column_domain_usage</code> identifie toutes les colonnes
   (d'une table ou d'une vue) utilisant un domaine défini dans la base de
   données courante et possédé par un rôle couramment actif.
  </p><div class="table" id="id-1.7.6.17.3"><p class="title"><strong>Tableau 35.11. Colonnes de <code class="structname">column_domain_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de column_domain_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la table (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">column_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la colonne
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
