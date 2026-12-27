---
title: "53.14. pg_conversion"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_conversion</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-conversion.html">18</a> / <a href="../17/catalog-pg-conversion.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-conversion.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-constraint.html" title="53.13. pg_constraint">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-database.html" title="53.15. pg_database">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.13. <code class="structname">pg_constraint</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.15. <code class="structname">pg_database</code></td></tr></table></div></div>

## 53\.14\. <code class="structname">pg\_conversion</code> { id="CATALOG-PG-CONVERSION" }

<div class="pgContent"><a id="id-1.10.4.16.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_conversion</code> décrit les fonctions
   de conversion de codage. Voir la commande
   <a class="xref" href="sql-createconversion.html" title="CREATE CONVERSION"><span class="refentrytitle">CREATE CONVERSION</span></a> pour plus d'informations.
  </p><div class="table" id="id-1.10.4.16.4"><p class="title"><strong>Tableau 53.14. Colonnes de <code class="structname">pg_conversion</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_conversion" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">conname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la conversion (unique au sein d'un
        <span class="foreignphrase"><em class="foreignphrase">namespace</em></span>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">connamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient la conversion.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la conversion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conforencoding</code> <code class="type">int4</code>
       </p>
       <p>
        Identifiant de l'encodage source
        (<a class="link" href="functions-info.html#PG-ENCODING-TO-CHAR"><code class="function">pg_encoding_to_char()</code></a>
        peut traduire ce nombre par le nom de l'encodage)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">contoencoding</code> <code class="type">int4</code>
       </p>
       <p>
        Identifiant de l'encodage de destination
        (<a class="link" href="functions-info.html#PG-ENCODING-TO-CHAR"><code class="function">pg_encoding_to_char()</code></a>
        peut traduire ce nombre par le nom de l'encodage)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conproc</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Procédure de conversion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">condefault</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit de la conversion par défaut
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
