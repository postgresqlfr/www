---
title: "37.34. referential_constraints"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">referential_constraints</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-referential-constraints.html">18</a> / <a href="../17/infoschema-referential-constraints.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-referential-constraints.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-parameters.html" title="37.33. parameters">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-role-column-grants.html" title="37.35. role_column_grants">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.33. <code class="literal">parameters</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.35. <code class="literal">role_column_grants</code></td></tr></table></div></div>

## 37\.34\. <code class="literal">referential\_constraints</code> { id="INFOSCHEMA-REFERENTIAL-CONSTRAINTS" }

<div class="pgContent"><p>
   La vue <code class="literal">referential_constraints</code> contient toutes les
   contraintes référentielles (clés étrangères) au sein de la base de données
   courante.
   Seuls sont affichés les contraintes pour lesquelles l'utilisateur connecté
   a accès en écriture sur la table référençante (parce qu'il est le
   propriétaire ou qu'il a d'autres droits que <code class="literal">SELECT</code>).
  </p><div class="table" id="id-1.7.6.38.3"><p class="title"><strong>Tableau 37.32. Colonnes de <code class="structname">referential_constraints</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de referential_constraints" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la contrainte
        (toujours la base de données courante)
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
        <code class="structfield">unique_constraint_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la contrainte d'unicité ou de clé
        primaire que la contrainte de clé étrangère référence (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">unique_constraint_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la contrainte d'unicité ou de clé primaire que
        la contrainte de clé étrangère référence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">unique_constraint_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la contrainte d'unicité ou de clé primaire que la contrainte de clé
        étrangère référence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">match_option</code> <code class="type">character_data</code>
       </p>
       <p>
        Correspondances de la contrainte de clé étrangère :
        <code class="literal">FULL</code>, <code class="literal">PARTIAL</code> ou
        <code class="literal">NONE</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">update_rule</code> <code class="type">character_data</code>
       </p>
       <p>
        Règle de mise à jour associée à la contrainte de clé étrangère :
        <code class="literal">CASCADE</code>, <code class="literal">SET NULL</code>,
        <code class="literal">SET DEFAULT</code>, <code class="literal">RESTRICT</code> ou
        <code class="literal">NO ACTION</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">delete_rule</code> <code class="type">character_data</code>
       </p>
       <p>
        Règle de suppression associée à la contrainte de clé étrangère :
        <code class="literal">CASCADE</code>, <code class="literal">SET NULL</code>,
        <code class="literal">SET DEFAULT</code>, <code class="literal">RESTRICT</code> ou
        <code class="literal">NO ACTION</code>.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
