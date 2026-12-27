---
title: "52.35. pg_views"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_views</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-views.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-views.html">16</a> / <a href="../15/view-pg-views.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-user-mappings.html" title="52.34. pg_user_mappings">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 52. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-wait-events.html" title="52.36. pg_wait_events">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.34. <code class="structname">pg_user_mappings</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.36. <code class="structname">pg_wait_events</code></td></tr></table></div></div>

## 52\.35\. <code class="structname">pg\_views</code> { id="VIEW-PG-VIEWS" }

<div class="pgContent"><a id="id-1.10.5.39.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_views</code> donne accès à des informations utiles
   à propos de chaque vue de la base.
  </p><div class="table" id="id-1.10.5.39.4"><p class="title"><strong>Tableau 52.35. Colonnes de <code class="structname">pg_views</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_views" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">viewname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">viewowner</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Nom du propriétaire de la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">definition</code> <code class="type">text</code>
       </p>
       <p>
        Définition de la vue (une requête <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> reconstruite)
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
