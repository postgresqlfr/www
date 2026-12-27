---
title: "51.44. pg_replication_origin"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_replication_origin</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-replication-origin.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-replication-origin.html">16</a> / <a href="../15/catalog-pg-replication-origin.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-range.html" title="51.43. pg_range">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-rewrite.html" title="51.45. pg_rewrite">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.43. <code class="structname">pg_range</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.45. <code class="structname">pg_rewrite</code></td></tr></table></div></div>

## 51\.44\. <code class="structname">pg\_replication\_origin</code> { id="CATALOG-PG-REPLICATION-ORIGIN" }

<div class="pgContent"><a id="id-1.10.4.46.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_replication_origin</code>
   contient toutes les origines de réplication créées. Pour
   plus d'informations sur les origines de réplication, voir <a class="xref" href="replication-origins.html" title="Chapitre 48. Tracer la progression de la réplication">Chapitre 48</a>.
  </p><p>
   Contrairement à la plupart des catalogues systèmes,
   <code class="structname">pg_replication_origin</code> est partagé parmi toutes les
   bases de données d'une instance ; il n'existe qu'une seule copie de
   <code class="structname">pg_replication_origin</code> par instance, et non pas une
   par base.
  </p><div class="table" id="id-1.10.4.46.5"><p class="title"><strong>Tableau 51.44. Colonnes de <code class="structname">pg_replication_origin</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_replication_origin" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">roident</code> <code class="type">oid</code>
       </p>
       <p>
        Un identifiant, unique pour l'instance, de l'origine de
        réplication. Ne devrait jamais quitter le système.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">roname</code> <code class="type">text</code>
       </p>
       <p>
        Le nom externe, défini par l'utilisateur, d'une origine
        de réplication.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
