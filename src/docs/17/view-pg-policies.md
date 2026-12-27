---
title: "52.14. pg_policies"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_policies</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-policies.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-policies.html">16</a> / <a href="../15/view-pg-policies.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-matviews.html" title="52.13. pg_matviews">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 52. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-prepared-statements.html" title="52.15. pg_prepared_statements">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.13. <code class="structname">pg_matviews</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.15. <code class="structname">pg_prepared_statements</code></td></tr></table></div></div>

## 52\.14\. <code class="structname">pg\_policies</code> { id="VIEW-PG-POLICIES" }

<div class="pgContent"><a id="id-1.10.5.18.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_policies</code> donne accès à des
   informations utiles à propos des politiques de sécurité niveau
   ligne dans la base de données.
  </p><div class="table" id="id-1.10.5.18.4"><p class="title"><strong>Tableau 52.14. Colonnes de <code class="structname">pg_policies</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_policies" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant la table sur laquelle la politique de sécurité s'applique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tablename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la table sur laquelle la politique de sécurité s'applique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">policyname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-policy.html" title="51.38. pg_policy"><code class="structname">pg_policy</code></a>.<code class="structfield">polname</code>)
       </p>
       <p>
        Nom de la politique de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">permissive</code> <code class="type">text</code>
       </p>
       <p>
        La politique est-elle permissive ou restrictive ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">roles</code> <code class="type">name[]</code>
       </p>
       <p>
        Les rôles auxquels s'applique cette politique de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">cmd</code> <code class="type">text</code>
       </p>
       <p>
        Le type de commande auquel s'applique la politique de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">qual</code> <code class="type">text</code>
       </p>
       <p>
        L'expression ajoutée aux qualifications de barrière de
        sécurité pour les requêtes auxquelles s'applique la politique
        de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">with_check</code> <code class="type">text</code>
       </p>
       <p>
        L'expression ajoutée aux qualifications WITH CHECK pour les
        requêtes auxquelles s'applique la politique de sécurité
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
