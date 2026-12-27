---
title: "37.55. transforms"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">transforms</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-transforms.html">18</a> / <a href="../17/infoschema-transforms.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-transforms.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-tables.html" title="37.54. tables">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-triggered-update-columns.html" title="37.56. triggered_update_columns">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.54. <code class="literal">tables</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.56. <code class="literal">triggered_update_columns</code></td></tr></table></div></div>

## 37\.55\. <code class="literal">transforms</code> { id="INFOSCHEMA-TRANSFORMS" }

<div class="pgContent"><p>
   La vue <code class="literal">transforms</code> contient des informations sur les
   transformations définies dans la base de données courante. Plus
   précisément, il contient une ligne pour chaque fonction contenue dans une
   transformation (la fonction <span class="quote">« <span class="quote">from SQL</span> »</span> ou <span class="quote">« <span class="quote">to
    SQL</span> »</span>).
  </p><div class="table" id="id-1.7.6.59.3"><p class="title"><strong>Tableau 37.53. Colonnes de <code class="structname">transforms</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de transforms" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le type ciblé par la transformation
        (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le type ciblé par la transformation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type ciblé par la transformation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la fonction (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction. Voir <a class="xref" href="infoschema-routines.html" title="37.45. routines">Section 37.45</a> pour plus d'informations.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">group_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le standard SQL autorise la définition de transformations en
        <span class="quote">« <span class="quote">groupes</span> »</span>, et la sélection d'un groupe à l'exécution.
        PostgreSQL ne supporte pas cela. À la place, les transformations sont
        spécifiques à un langage. Comme compromis, ce champ contient le langage
        concernant cette transformation.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">transform_type</code> <code class="type">character_data</code>
       </p>
       <p>
        <code class="literal">FROM SQL</code> ou <code class="literal">TO SQL</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
