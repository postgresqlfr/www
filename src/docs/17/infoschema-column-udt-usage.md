---
title: "35.16. column_udt_usage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">column_udt_usage</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-column-udt-usage.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-column-udt-usage.html">16</a> / <a href="../15/infoschema-column-udt-usage.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-column-privileges.html" title="35.15. column_privileges">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-columns.html" title="35.17. columns">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.15. <code class="literal">column_privileges</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.17. <code class="literal">columns</code></td></tr></table></div></div>

## 35\.16\. <code class="literal">column\_udt\_usage</code> { id="INFOSCHEMA-COLUMN-UDT-USAGE" }

<div class="pgContent"><p>
   La vue <code class="literal">column_udt_usage</code> identifie toutes les colonnes
   qui utilisent les types de données possédés par un rôle actif.
   Avec <span class="productname">PostgreSQL</span>, les types de données
   internes se comportent comme des types utilisateur, ils apparaissent
   aussi ici. Voir aussi la <a class="xref" href="infoschema-columns.html" title="35.17. columns">Section 35.17</a>
   pour plus de détails.
  </p><div class="table" id="id-1.7.6.20.3"><p class="title"><strong>Tableau 35.14. Colonnes de <code class="structname">column_udt_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de column_udt_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données dans laquelle le type de donnée de la colonne (le type
        sous-jacent du domaine, si applicable) est défini (toujours la base de
        données courante).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma dans lequel le type de donnée de la colonne (le type
        sous-jacent du domaine, si applicable) est défini.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type de données de la colonne (le type sous-jacent du domaine,
        si applicable).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la table (toujours la base de
        données courante).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">column_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la colonne.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
