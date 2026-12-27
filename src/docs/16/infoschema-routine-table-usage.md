---
title: "37.44. routine_table_usage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">routine_table_usage</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-routine-table-usage.html">18</a> / <a href="../17/infoschema-routine-table-usage.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-routine-table-usage.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-routine-sequence-usage.html" title="37.43. routine_sequence_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-routines.html" title="37.45. routines">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.43. <code class="literal">routine_sequence_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.45. <code class="literal">routines</code></td></tr></table></div></div>

## 37\.44\. <code class="literal">routine\_table\_usage</code> { id="INFOSCHEMA-ROUTINE-TABLE-USAGE" }

<div class="pgContent"><p>
   La vue <code class="literal">routine_table_usage</code> a pour but d'identifier
   toutes les tables utilisées dans une fonction ou procédure. Cette
   information n'est actuellement pas tracée par
   <span class="productname">PostgreSQL</span>.
  </p><div class="table" id="id-1.7.6.48.3"><p class="title"><strong>Tableau 37.42. Colonnes de <code class="literal">routine_table_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de routine_table_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de la colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">specific_catalog</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la base de données contenant la fonction (toujours la base
       courante)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">specific_schema</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom du schéma contenant la fonction
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">specific_name</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction. Voir <a class="xref" href="infoschema-routines.html" title="37.45. routines">Section 37.45</a> pour plus d'information
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">routine_catalog</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la base de données contenant la fonction (toujours la base
       courante)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">routine_schema</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom du schéma contenant la fonction
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">routine_name</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la fonction (peut être dupliquée en cas de surcharge)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la base de données qui contient la table utilisée par la
       fonction (toujours la base courante)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom du schéma qui contient la table utilisée par la fonction
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la table utilisée par la fonction
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
