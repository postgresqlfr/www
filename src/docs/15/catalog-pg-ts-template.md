---
title: "53.63. pg_ts_template"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_ts_template</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-ts-template.html">18</a> / <a href="../17/catalog-pg-ts-template.html">17</a> / <a href="../16/catalog-pg-ts-template.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-ts-parser.html" title="53.62. pg_ts_parser">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-type.html" title="53.64. pg_type">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.62. <code class="structname">pg_ts_parser</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.64. <code class="structname">pg_type</code></td></tr></table></div></div>

## 53\.63\. <code class="structname">pg\_ts\_template</code> { id="CATALOG-PG-TS-TEMPLATE" }

<div class="pgContent"><a id="id-1.10.4.65.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_ts_template</code> contient des entrées
   définissant les modèles de recherche plein texte. Un modèle est
   le squelette d'implantation d'une classe de dictionnaires de recherche
   plein texte. Puisqu'un modèle doit être codé à l'aide de fonctions codées en
   langage C, la création de nouveaux modèles est restreinte aux
   superutilisateurs des bases de données.
  </p><p>
   Les fonctionnalités de la recherche plein texte de
   <span class="productname">PostgreSQL</span> sont expliquées en détail dans
   <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a>.
  </p><div class="table" id="id-1.10.4.65.5"><p class="title"><strong>Tableau 53.63. Colonnes de <code class="structname">pg_ts_template</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_ts_template" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">tmplname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du modèle de recherche plein texte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tmplnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient le modèle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tmplinit</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la fonction d'initialisation du modèle (zéro si aucune)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tmpllexize</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la fonction lexize du modèle
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
