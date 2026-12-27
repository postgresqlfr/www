---
title: "53.12. pg_indexes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_indexes</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-indexes.html">17</a> / <a href="../16/view-pg-indexes.html">16</a> / <a href="../15/view-pg-indexes.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-ident-file-mappings.html" title="53.11. pg_ident_file_mappings">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-locks.html" title="53.13. pg_locks">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.11. <code class="structname">pg_ident_file_mappings</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.13. <code class="structname">pg_locks</code></td></tr></table></div></div>

## 53\.12\. <code class="structname">pg\_indexes</code> { id="VIEW-PG-INDEXES" }

<div class="pgContent"><a id="id-1.10.5.16.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_indexes</code> fournit un accès aux
   informations utiles sur chaque index de la base de données.
  </p><div class="table" id="id-1.10.5.16.4"><p class="title"><strong>Tableau 53.12. Colonnes de <code class="structname">pg_indexes</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_indexes" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="52.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant les tables et index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tablename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la table portant l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indexname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tablespace</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-tablespace.html" title="52.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>.<code class="structfield">spcname</code>)
       </p>
       <p>
        Nom du <span class="foreignphrase"><em class="foreignphrase">tablespace</em></span> contenant
        l'index (NULL s'il s'agit de celui par défaut pour la base de données)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indexdef</code> <code class="type">text</code>
       </p>
       <p>
        Définition de l'index (une commande <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>
        reconstruite)
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
