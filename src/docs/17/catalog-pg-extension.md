---
title: "51.22. pg_extension"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_extension</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-extension.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-extension.html">16</a> / <a href="../15/catalog-pg-extension.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-event-trigger.html" title="51.21. pg_event_trigger">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-foreign-data-wrapper.html" title="51.23. pg_foreign_data_wrapper">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.21. <code class="structname">pg_event_trigger</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.23. <code class="structname">pg_foreign_data_wrapper</code></td></tr></table></div></div>

## 51\.22\. <code class="structname">pg\_extension</code> { id="CATALOG-PG-EXTENSION" }

<div class="pgContent"><a id="id-1.10.4.24.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_extension</code> stocke les
   informations sur les extensions installées. Voir <a class="xref" href="extend-extensions.html" title="36.17. Empaqueter des objets dans une extension">Section 36.17</a> pour des détails sur les extensions.
  </p><div class="table" id="id-1.10.4.24.4"><p class="title"><strong>Tableau 51.22. Colonnes de <code class="structname">pg_extension</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_extension" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'extension
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de l'extension
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Schéma contenant les objets exportés de l'extension
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extrelocatable</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si l'extension peut être déplacée dans un autre schéma
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extversion</code> <code class="type">text</code>
       </p>
       <p>
        Nom de la version de l'extension
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extconfig</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Tableaux d'OID de type <code class="type">regclass</code> pour la table
        de configuration de l'extension, ou <code class="literal">NULL</code> si aucun
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extcondition</code> <code class="type">text[]</code>
       </p>
       <p>
        Tableau de conditions de filtre (clauses
        <code class="literal">WHERE</code>) pour la table de configuration de
        l'extension, ou <code class="literal">NULL</code> si aucun
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Notez que, contrairement aux autres catalogues ayant une colonne de
   <span class="quote">« <span class="quote">schéma</span> »</span>, <code class="structfield">extnamespace</code> n'est
   pas le schéma contenant l'extension. Les noms des extensions ne
   sont jamais qualifiés d'un schéma. En fait,
   <code class="structfield">extnamespace</code> indique le schéma qui
   contient la plupart ou tous les objets de l'extension. Si
   <code class="structfield">extrelocatable</code> vaut true, alors ce schéma
   doit en fait contenir tous les objets de l'extension, dont le nom
   peut être qualifié avec le nom du schéma.
  </p></div>
