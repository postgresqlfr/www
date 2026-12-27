---
title: "35.58. udt_privileges"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">udt_privileges</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-udt-privileges.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-udt-privileges.html">16</a> / <a href="../15/infoschema-udt-privileges.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-triggers.html" title="35.57. triggers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-usage-privileges.html" title="35.59. usage_privileges">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.57. <code class="literal">triggers</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.59. <code class="literal">usage_privileges</code></td></tr></table></div></div>

## 35\.58\. <code class="literal">udt\_privileges</code> { id="INFOSCHEMA-UDT-PRIVILEGES" }

<div class="pgContent"><p>
   La vue view <code class="literal">udt_privileges</code> identifie les
   droits <code class="literal">USAGE</code> donnés pour des types définis par l'utilisateur
   pour lesquels celui qui donne le droit et celui qui le reçoit sont des rôles
   actuellement activés. Il existe une ligne par chaque combinaison de colonne,
   rôle récupérant le droit, rôle donnant le droit. Cette vue affiche seulement les
   types composites (pour comprendre pourquoi, voir <a class="xref" href="infoschema-user-defined-types.html" title="35.60. user_defined_types">Section 35.60</a> ; voir <a class="xref" href="infoschema-usage-privileges.html" title="35.59. usage_privileges">Section 35.59</a> pour les droits sur les domaines.
  </p><div class="table" id="id-1.7.6.62.3"><p class="title"><strong>Tableau 35.56. Colonnes de <code class="structname">udt_privileges</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de udt_privileges" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle donnant le droit
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle recevant le droit
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le type (actuellement toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours <code class="literal">TYPE USAGE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> s'il est possible de donner le droit,
        <code class="literal">NO</code> sinon
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
