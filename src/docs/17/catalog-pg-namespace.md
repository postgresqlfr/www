---
title: "51.32. pg_namespace"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_namespace</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-namespace.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-namespace.html">16</a> / <a href="../15/catalog-pg-namespace.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-largeobject-metadata.html" title="51.31. pg_largeobject_metadata">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-opclass.html" title="51.33. pg_opclass">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.31. <code class="structname">pg_largeobject_metadata</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.33. <code class="structname">pg_opclass</code></td></tr></table></div></div>

## 51\.32\. <code class="structname">pg\_namespace</code> { id="CATALOG-PG-NAMESPACE" }

<div class="pgContent"><a id="id-1.10.4.34.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_namespace</code> stocke les
   <span class="foreignphrase"><em class="foreignphrase">namespace</em></span>. Un
   <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> est la structure sous-jacente
   aux schémas SQL : chaque <span class="foreignphrase"><em class="foreignphrase">namespace</em></span>
   peut contenir un ensemble séparé de relations, types, etc. sans
   qu'il y ait de conflit de nommage.
  </p><div class="table" id="id-1.10.4.34.4"><p class="title"><strong>Tableau 51.32. Colonnes de <code class="structname">pg_namespace</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_namespace" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">nspname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">nspowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">nspacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a>
        pour les détails.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
