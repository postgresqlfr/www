---
title: "51.53. pg_statistic_ext_data"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_statistic_ext_data</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-statistic-ext-data.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-statistic-ext-data.html">16</a> / <a href="../15/catalog-pg-statistic-ext-data.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-statistic-ext.html" title="51.52. pg_statistic_ext">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-subscription.html" title="51.54. pg_subscription">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.52. <code class="structname">pg_statistic_ext</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.54. <code class="structname">pg_subscription</code></td></tr></table></div></div>

## 51\.53\. <code class="structname">pg\_statistic\_ext\_data</code> { id="CATALOG-PG-STATISTIC-EXT-DATA" }

<div class="pgContent"><a id="id-1.10.4.55.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_statistic_ext_data</code> contient les
   données pour les statistiques étendues de l'optimiseur, définies dans
   <a class="link" href="catalog-pg-statistic-ext.html" title="51.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.
   Chaque ligne de ce catalogue correspond à un <em class="firstterm">objet
   statistique</em> créé avec <a class="link" href="sql-createstatistics.html" title="CREATE STATISTICS"><code class="command">CREATE
   STATISTICS</code></a>.
  </p><div class="table" id="id-1.10.4.55.4"><p class="title"><strong>Tableau 51.53. Colonnes de <code class="structname">pg_statistic_ext_data</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_statistic_ext_data" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-statistic-ext.html" title="51.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Objet statistique étendu contenant la définition pour cette donnée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">stxdinherit</code> <code class="type">bool</code>
      </p>
      <p>
       Si true, les statistiques incluent des valeurs des tables filles, pas
       seulement les valeurs dans la relation indiquée
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxdndistinct</code> <code class="type">pg_ndistinct</code>
       </p>
       <p>
        Nombre de valeurs distinctes, sérialisé sous la forme d'un type
        <code class="structname">pg_ndistinct</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxddependencies</code> <code class="type">pg_dependencies</code>
       </p>
       <p>
        Statistiques de dépendance fonctionnelle, sérialisées sous la forme
        d'un type <code class="structname">pg_dependencies</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxdmcv</code> <code class="type">pg_mcv_list</code>
       </p>
       <p>
        Statistiques MCV (valeurs les plus communes), sérialisées sous la
        forme d'un type <code class="structname">pg_mcv_list</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">stxdexpr</code> <code class="type">pg_statistic[]</code>
      </p>
      <p>
       Statistiques par expression, sérialisées sous la forme d'un tableau de
       type <code class="structname">pg_statistic</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
