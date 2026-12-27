---
title: "37.60. user_defined_types"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">user_defined_types</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-user-defined-types.html">18</a> / <a href="../17/infoschema-user-defined-types.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-user-defined-types.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-usage-privileges.html" title="37.59. usage_privileges">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-user-mapping-options.html" title="37.61. user_mapping_options">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.59. <code class="literal">usage_privileges</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.61. <code class="literal">user_mapping_options</code></td></tr></table></div></div>

## 37\.60\. <code class="literal">user\_defined\_types</code> { id="INFOSCHEMA-USER-DEFINED-TYPES" }

<div class="pgContent"><p>
   La vue <code class="literal">user_defined_types</code> contient actuellement tous
   les types composites définis dans la base de données courante. Seuls
   sont montrés les types auxquels l'utilisateur courant a accès
   (parce qu'il en est le propriétaire soit parce qu'il dispose de
   certains droits).
  </p><p>
   SQL connaît deux genres de types définis par les utilisateurs : les
   types structurés (aussi connu sous le nom de types composites dans
   <span class="productname">PostgreSQL</span>) et les types distincts (non
   implémentés dans <span class="productname">PostgreSQL</span>). Pour être prêt,
   utilisez la colonne <code class="literal">user_defined_type_category</code> pour
   les différencier. Les autres types définis par l'utilisateur comme les
   types de base et les énumérations, qui sont des extensions
   <span class="productname">PostgreSQL</span>, ne sont pas affichés ici. Pour les
   domaines, voir <a class="xref" href="infoschema-domains.html" title="37.23. domains">Section 37.23</a>.
  </p><div class="table" id="id-1.7.6.64.4"><p class="title"><strong>Tableau 37.58. Colonnes de <code class="structname">user_defined_types</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de user_defined_types" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient ce type (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant ce type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_defined_type_category</code> <code class="type">character_data</code>
       </p>
       <p>
        Actuellement, toujours <code class="literal">STRUCTURED</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_instantiable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_final</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordering_form</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordering_category</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordering_routine_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordering_routine_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordering_routine_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reference_type</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data_type</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_maximum_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_octet_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision_radix</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_scale</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datetime_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_type</code> <code class="type">character_data</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">source_dtd_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ref_dtd_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
