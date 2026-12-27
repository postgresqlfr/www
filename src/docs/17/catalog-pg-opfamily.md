---
title: "51.35. pg_opfamily"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_opfamily</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-opfamily.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-opfamily.html">16</a> / <a href="../15/catalog-pg-opfamily.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-operator.html" title="51.34. pg_operator">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-parameter-acl.html" title="51.36. pg_parameter_acl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.34. <code class="structname">pg_operator</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.36. <code class="structname">pg_parameter_acl</code></td></tr></table></div></div>

## 51\.35\. <code class="structname">pg\_opfamily</code> { id="CATALOG-PG-OPFAMILY" }

<div class="pgContent"><a id="id-1.10.4.37.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_opfamily</code> définit les familles
   d'opérateur. Chaque famille d'opérateur est un ensemble d'opérateurs et
   de routines de support associées codant les sémantiques définies
   pour une méthode d'accès particulière de l'index. De plus, les opérateurs
   d'une famille sont tous <span class="quote">« <span class="quote">compatibles</span> »</span>, au sens défini
   par la méthode d'accès. Le concept de famille d'opérateur autorise
   l'utilisation des opérateurs inter-type de données avec des index et
   l'utilisation des sémantiques de méthode d'accès.
  </p><p>
   Les familles d'opérateur sont décrites dans <a class="xref" href="xindex.html" title="36.16. Interfacer des extensions d'index">Section 36.16</a>.
  </p><div class="table" id="id-1.10.4.37.5"><p class="title"><strong>Tableau 51.35. Colonnes de <code class="structname">pg_opfamily</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_opfamily" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">opfmethod</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-am.html" title="51.3. pg_am"><code class="structname">pg_am</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Méthode d'accès à l'index pour la famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opfname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opfnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> de la famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opfowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la famille d'opérateur
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La majorité des informations définissant une famille d'opérateur n'est pas
   dans la ligne correspondante de <code class="structname">pg_opfamily</code> mais dans les lignes
   associées de
   <a class="link" href="catalog-pg-amop.html" title="51.4. pg_amop"><code class="structname">pg_amop</code></a>,
   <a class="link" href="catalog-pg-amproc.html" title="51.5. pg_amproc"><code class="structname">pg_amproc</code></a>,
   et
   <a class="link" href="catalog-pg-opclass.html" title="51.33. pg_opclass"><code class="structname">pg_opclass</code></a>.
  </p></div>
