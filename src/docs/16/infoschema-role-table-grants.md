---
title: "37.37. role_table_grants"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">role_table_grants</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-role-table-grants.html">18</a> / <a href="../17/infoschema-role-table-grants.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-role-table-grants.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-role-routine-grants.html" title="37.36. role_routine_grants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-role-udt-grants.html" title="37.38. role_udt_grants">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.36. <code class="literal">role_routine_grants</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.38. <code class="literal">role_udt_grants</code></td></tr></table></div></div>

## 37\.37\. <code class="literal">role\_table\_grants</code> { id="INFOSCHEMA-ROLE-TABLE-GRANTS" }

<div class="pgContent"><p>
   La vue <code class="literal">role_table_grants</code> identifie tous les privilèges de
   tables octroyés lorsque le donneur ou le bénéficiaire est un rôle actif.
   Plus d'informations sous <code class="literal">table_privileges</code>. La seule
   différence réelle entre
   cette vue et <code class="literal">table_privileges</code> est que cette vue omet
   les colonnes qui ont été rendues accessibles à l'utilisateur actuel en
   utilisant la commande GRANT pour <code class="literal">PUBLIC</code>.
  </p><div class="table" id="id-1.7.6.41.3"><p class="title"><strong>Tableau 37.35. Colonnes de <code class="structname">role_table_grants</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de role_table_grants" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle qui a octroyé le privilège
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle bénéficiaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la table (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type du privilège : <code class="literal">SELECT</code>,
        <code class="literal">DELETE</code>, <code class="literal">INSERT</code>,
        <code class="literal">UPDATE</code>, <code class="literal">REFERENCES</code>
        ou <code class="literal">TRIGGER</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être transmis,
        <code class="literal">NO</code> sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">with_hierarchy</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        Dans le standard SQL, <code class="literal">WITH HIERARCHY OPTION</code>
        est un (sous-)droit séparé autorisant certaines opérations sur
        la hiérarchie de l'héritage des tables. Dans PostgreSQL, ceci est
        inclus dans le droit <code class="literal">SELECT</code>, donc cette
        colonne affiche <code class="literal">YES</code> si le droit est
        <code class="literal">SELECT</code>, et <code class="literal">NO</code> sinon.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
