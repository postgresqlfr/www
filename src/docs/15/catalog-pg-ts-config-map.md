---
title: "53.60. pg_ts_config_map"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_ts_config_map</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-ts-config-map.html">18</a> / <a href="../17/catalog-pg-ts-config-map.html">17</a> / <a href="../16/catalog-pg-ts-config-map.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-ts-config.html" title="53.59. pg_ts_config">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-ts-dict.html" title="53.61. pg_ts_dict">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.59. <code class="structname">pg_ts_config</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.61. <code class="structname">pg_ts_dict</code></td></tr></table></div></div>

## 53\.60\. <code class="structname">pg\_ts\_config\_map</code> { id="CATALOG-PG-TS-CONFIG-MAP" }

<div class="pgContent"><a id="id-1.10.4.62.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_ts_config_map</code> contient des entrées
   présentant les dictionnaires de recherche plein texte à
   consulter et l'ordre de consultation, pour chaque type de lexème en sortie de
   chaque analyseur de configuration.
  </p><p>
   Les fonctionnalités de la recherche plein texte de
   <span class="productname">PostgreSQL</span> sont expliquées en détail dans
   <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a>.
  </p><div class="table" id="id-1.10.4.62.5"><p class="title"><strong>Tableau 53.60. Colonnes de <code class="structname">pg_ts_config_map</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_ts_config_map" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">mapcfg</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-ts-config.html" title="53.59. pg_ts_config"><code class="structname">pg_ts_config</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée <code class="structname">pg_ts_config</code> qui possède
        l'entrée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">maptokentype</code> <code class="type">int4</code>
       </p>
       <p>
        Un type de lexème émis par l'analyseur de configuration
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">mapseqno</code> <code class="type">int4</code>
       </p>
       <p>
        Ordre dans lequel consulter l'entrée (les plus petits
        <code class="structfield">mapseqno</code> en premier)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">mapdict</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-ts-dict.html" title="53.61. pg_ts_dict"><code class="structname">pg_ts_dict</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du dictionnaire de recherche plein texte à consulter
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
