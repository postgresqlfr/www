---
title: "37.4. administrable_role_authorizations"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">administrable_role_authorizations</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-administrable-role-authorizations.html">18</a> / <a href="../17/infoschema-administrable-role-authorizations.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-administrable-role-authorizations.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-information-schema-catalog-name.html" title="37.3. information_schema_catalog_name">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-applicable-roles.html" title="37.5. applicable_roles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.3. <code class="literal">information_schema_catalog_name</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.5. <code class="literal">applicable_roles</code></td></tr></table></div></div>

## 37\.4\. <code class="literal">administrable\_role\_authorizations</code> { id="INFOSCHEMA-ADMINISTRABLE-ROLE-AUTHORIZATIONS" }

<div class="pgContent"><p>
   La vue <code class="literal">administrable_role_authorizations</code>
   identifie tous les rôles pour lesquels l'utilisateur courant possède l'option
   ADMIN.
  </p><div class="table" id="id-1.7.6.8.3"><p class="title"><strong>Tableau 37.2. Colonnes de <code class="structname">administrable_role_authorizations</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de administrable_role_authorizations" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle pour lequel cette appartenance de rôle a été donnée
        (peut être l'utilisateur courant ou un rôle différent dans le cas
        d'appartenances de rôles imbriquées).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">role_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom d'un rôle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">role_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Toujours <code class="literal">YES</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
