---
title: "35.46. schemata"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">schemata</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-schemata.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-schemata.html">16</a> / <a href="../15/infoschema-schemata.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-routines.html" title="35.45. routines">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-sequences.html" title="35.47. sequences">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.45. <code class="literal">routines</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.47. <code class="literal">sequences</code></td></tr></table></div></div>

## 35\.46\. <code class="literal">schemata</code> { id="INFOSCHEMA-SCHEMATA" }

<div class="pgContent"><p>
   La vue <code class="literal">schemata</code> contient tous les schémas de la base de
   données courante auxquels l'utilisateur courant a accès (soit en étant le
   propriétaire soit en ayant des privilèges).
  </p><div class="table" id="id-1.7.6.50.3"><p class="title"><strong>Tableau 35.44. Colonnes de <code class="structname">schemata</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de schemata" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">catalog_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données dans laquelle se trouve le schéma (toujours
        la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schema_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schema_owner</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du propriétaire du schéma
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sql_path</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
