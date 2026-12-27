---
title: "51.47. pg_sequence"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_sequence</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-sequence.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-sequence.html">16</a> / <a href="../15/catalog-pg-sequence.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-seclabel.html" title="51.46. pg_seclabel">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-shdepend.html" title="51.48. pg_shdepend">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.46. <code class="structname">pg_seclabel</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.48. <code class="structname">pg_shdepend</code></td></tr></table></div></div>

## 51\.47\. <code class="structname">pg\_sequence</code> { id="CATALOG-PG-SEQUENCE" }

<div class="pgContent"><a id="id-1.10.4.49.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_sequence</code> contient des informations
   sur les séquences. Certaines de ces informations sur les séquences, comme le
   nom ou le schéma, sont dans
   <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.
  </p><div class="table" id="id-1.10.4.49.4"><p class="title"><strong>Tableau 51.47. Colonnes de <code class="structname">pg_sequence</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_sequence" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de l'enregistrement de cette séquence dans
        <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqtypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="51.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqstart</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur de démarrage de la sequence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqincrement</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur d'incrément de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqmax</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur maximale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqmin</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur minimale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqcache</code> <code class="type">int8</code>
       </p>
       <p>
        Taille du cache de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqcycle</code> <code class="type">bool</code>
       </p>
       <p>
        La séquence fait-elle un cycle
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
