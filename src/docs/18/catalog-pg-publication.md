---
title: "52.40. pg_publication"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_publication</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/catalog-pg-publication.html">17</a> / <a href="../16/catalog-pg-publication.html">16</a> / <a href="../15/catalog-pg-publication.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-proc.html" title="52.39. pg_proc">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 52. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-publication-namespace.html" title="52.41. pg_publication_namespace">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.39. <code class="structname">pg_proc</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.41. <code class="structname">pg_publication_namespace</code></td></tr></table></div></div>

## 52\.40\. <code class="structname">pg\_publication</code> { id="CATALOG-PG-PUBLICATION" }

<div class="pgContent"><a id="id-1.10.4.42.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_publication</code> contient toutes les
   publications créées dans la base de données. Pour plus d'informations sur
   les publications, voir <a class="xref" href="logical-replication-publication.html" title="29.1. Publication">Section 29.1</a>.
  </p><div class="table" id="id-1.10.4.42.4"><p class="title"><strong>Tableau 52.40. Colonnes de <code class="structname">pg_publication</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_publication" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">pubname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la publication
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la publication
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">puballtables</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, cette publication inclut automatiquement toutes les
        tables de la base de données, ceci incluant aussi toutes les tables
        créées dans le futur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubinsert</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, les opérations <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a> sont répliquées
        pour les tables de cette publication.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubupdate</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, les opérations <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a> sont répliquées
        pour les tables de cette publication.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubdelete</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, les opérations <a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a> sont répliquées
        pour les tables de cette publication
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubtruncate</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, les opérations <a class="xref" href="sql-truncate.html" title="TRUNCATE"><span class="refentrytitle">TRUNCATE</span></a> sont
        répliquées pour les tables de la publication.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubviaroot</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, les opérations sur une partition feuille sont répliquées en
        utilisant l'identité et le schéma de son ancêtre mentionné dans la
        publication à la place de la sienne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">pubgencols</code> <code class="type">char</code>
      </p>
      <p>
       Contrôle comment gérer la réplication des colonnes générées lorsqu'il
       n'y a pas de liste de colonnes de publication :
       <code class="literal">n</code> = les colonnes générées dans les tables associées
       à la publication ne doivent pas être répliquées,
       <code class="literal">s</code> = les colonnes générées stockées dans les
       tables associées à la publication doivent être répliquées.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
