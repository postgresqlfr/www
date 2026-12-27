---
title: "37.51. sql_sizing"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">sql_sizing</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-sql-sizing.html">18</a> / <a href="../17/infoschema-sql-sizing.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-sql-sizing.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-sql-parts.html" title="37.50. sql_parts">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-table-constraints.html" title="37.52. table_constraints">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.50. <code class="literal">sql_parts</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.52. <code class="literal">table_constraints</code></td></tr></table></div></div>

## 37\.51\. <code class="literal">sql\_sizing</code> { id="INFOSCHEMA-SQL-SIZING" }

<div class="pgContent"><p>
   La table <code class="literal">sql_sizing</code> contient des informations sur les
   différentes limites de tailles et valeurs maximales dans
   <span class="productname">PostgreSQL</span>. Ces informations ont pour contexte
   principal l'interface ODBC ; les utilisateurs
   des autres interfaces leur trouveront probablement peu d'utilité.
   Pour cette raison, les éléments de taille individuels ne sont
   pas décrits ici ; ils se trouvent dans la description de l'interface
   ODBC.
  </p><div class="table" id="id-1.7.6.55.3"><p class="title"><strong>Tableau 37.49. Colonnes de <code class="structname">sql_sizing</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de sql_sizing" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sizing_id</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Identifiant de l'élément de taille
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sizing_name</code> <code class="type">character_data</code>
       </p>
       <p>
        Nom descriptif de l'élément de taille
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">supported_value</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Valeur de l'élément de taille, ou 0 si la taille est illimitée ou ne
        peut pas être déterminée, ou NULL si les fonctionnalités pour lesquelles
        l'élément de taille est applicable ne sont pas supportées
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">comments</code> <code class="type">character_data</code>
       </p>
       <p>
        Un commentaire éventuel de l'élément de taille
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
