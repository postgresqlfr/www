---
title: "51.27. pg_inherits"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_inherits</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-inherits.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-inherits.html">16</a> / <a href="../15/catalog-pg-inherits.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-index.html" title="51.26. pg_index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-init-privs.html" title="51.28. pg_init_privs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.26. <code class="structname">pg_index</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.28. <code class="structname">pg_init_privs</code></td></tr></table></div></div>

## 51\.27\. <code class="structname">pg\_inherits</code> { id="CATALOG-PG-INHERITS" }

<div class="pgContent"><a id="id-1.10.4.29.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_inherits</code> enregistre l'information
   sur la hiérarchie d'héritage des tables et des index. Il existe une entrée
   pour chaque table ou index enfant direct dans la base de données.
   (L'héritage indirect peut être déterminé en suivant les chaînes d'entrées.)
  </p><div class="table" id="id-1.10.4.29.4"><p class="title"><strong>Tableau 51.27. Colonnes de <code class="structname">pg_inherits</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_inherits" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">inhrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la table fille ou de l'index fille
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">inhparent</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la table mère ou de l'index mère
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">inhseqno</code> <code class="type">int4</code>
       </p>
       <p>
        S'il y a plus d'un parent direct pour une table fille (héritage multiple), ce
        nombre indique dans quel ordre les colonnes héritées doivent être
        arrangées. Le compteur commence à 1.
       </p>
       <p>
        Les index ne peuvent pas avoir plusieurs héritages car elle peuvent
        seulement hériter dans le cas du partitionnement déclaratif.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">inhdetachpending</code> <code class="type">bool</code>
      </p>
      <p>
       <code class="literal">true</code> pour une partition qui est en cours de
       détachement ; <code class="literal">false</code> sinon.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
