---
title: "35.9. check_constraints"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">check_constraints</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-check-constraints.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-check-constraints.html">16</a> / <a href="../15/infoschema-check-constraints.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-check-constraint-routine-usage.html" title="35.8. check_constraint_routine_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-collations.html" title="35.10. collations">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.8. <code class="literal">check_constraint_routine_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.10. <code class="literal">collations</code></td></tr></table></div></div>

## 35\.9\. <code class="literal">check\_constraints</code> { id="INFOSCHEMA-CHECK-CONSTRAINTS" }

<div class="pgContent"><p>
   La vue <code class="literal">check_constraints</code> contient toutes les contraintes
   de vérification définies sur une table ou un domaine, possédées
   par un rôle couramment actif (le propriétaire d'une table ou d'un domaine est
   le propriétaire de la contrainte).
  </p><p>
   Le standard SQL considère les contraintes NOT NULL comme des contraintes
   de vérification avec une expression <code class="literal">CHECK
   (<em class="replaceable"><code>nom_colonne</code></em> IS NOT
   NULL)</code>. Donc les contraintes NOT NULL sont aussi inclus ici, et
   n'ont pas de vue séparée.
  </p><div class="table" id="id-1.7.6.13.4"><p class="title"><strong>Tableau 35.7. Colonnes de <code class="structname">check_constraints</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de check_constraints" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la contrainte (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        L'expression de vérification de la contrainte
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
