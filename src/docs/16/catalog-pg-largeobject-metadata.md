---
title: "53.31. pg_largeobject_metadata"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_largeobject_metadata</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-largeobject-metadata.html">18</a> / <a href="../17/catalog-pg-largeobject-metadata.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-largeobject-metadata.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-largeobject.html" title="53.30. pg_largeobject">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-namespace.html" title="53.32. pg_namespace">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.30. <code class="structname">pg_largeobject</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.32. <code class="structname">pg_namespace</code></td></tr></table></div></div>

## 53\.31\. <code class="structname">pg\_largeobject\_metadata</code> { id="CATALOG-PG-LARGEOBJECT-METADATA" }

<div class="pgContent"><a id="id-1.10.4.33.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_largeobject_metadata</code> contient des
   méta-données associées aux « Larges Objects ». Les données des
   « Larges Objects » sont réellement stockées dans <a class="link" href="catalog-pg-largeobject.html" title="53.30. pg_largeobject"><code class="structname">pg_largeobject</code></a>.
  </p><div class="table" id="id-1.10.4.33.4"><p class="title"><strong>Tableau 53.31. Colonnes de <code class="structname">pg_largeobject_metadata</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_largeobject_metadata" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">lomowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du « Larges Object »
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lomacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; pour plus de détails, voir
        <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
