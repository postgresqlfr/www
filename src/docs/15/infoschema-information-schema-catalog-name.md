---
title: "37.3. information_schema_catalog_name"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">information_schema_catalog_name</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-information-schema-catalog-name.html">18</a> / <a href="../17/infoschema-information-schema-catalog-name.html">17</a> / <a href="../16/infoschema-information-schema-catalog-name.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-datatypes.html" title="37.2. Types de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-administrable-role-authorizations.html" title="37.4. administrable_role_authorizations">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.2. Types de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.4. <code class="literal">administrable_role_authorizations</code></td></tr></table></div></div>

## 37\.3\. <code class="literal">information\_schema\_catalog\_name</code> { id="INFOSCHEMA-INFORMATION-SCHEMA-CATALOG-NAME" }

<div class="pgContent"><p>
   <code class="literal">information_schema_catalog_name</code> est une table qui
   contient en permanence une ligne et une colonne contenant le nom de la base
   de données courante (catalogue courant dans la terminologie SQL).
  </p><div class="table" id="id-1.7.6.7.3"><p class="title"><strong>Tableau 37.1. Colonnes de <code class="structname">information_schema_catalog_name</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de information_schema_catalog_name" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">catalog_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant ce schéma d'informations
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
