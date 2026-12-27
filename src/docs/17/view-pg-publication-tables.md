---
title: "52.17. pg_publication_tables"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_publication_tables</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-publication-tables.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-publication-tables.html">16</a> / <a href="../15/view-pg-publication-tables.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-prepared-xacts.html" title="52.16. pg_prepared_xacts">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 52. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-replication-origin-status.html" title="52.18. pg_replication_origin_status">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.16. <code class="structname">pg_prepared_xacts</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.18. <code class="structname">pg_replication_origin_status</code></td></tr></table></div></div>

## 52\.17\. <code class="structname">pg\_publication\_tables</code> { id="VIEW-PG-PUBLICATION-TABLES" }

<div class="pgContent"><a id="id-1.10.5.21.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_publication_tables</code> fournit des
   informations sur la correspondance entre les publications et les informations
   sur les tables qu'elles contiennent. Contrairement au catalogue <a class="link" href="catalog-pg-publication-rel.html" title="51.42. pg_publication_rel"><code class="structname">pg_publication_rel</code></a>
   sous-jacent, cette vue étend les publications définies comme <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES"><code class="literal">FOR ALL TABLES</code></a>
   et <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA"><code class="literal">FOR
   TABLES IN SCHEMA</code></a>, donc pour ces publications, il y aura une
   ligne pour chaque table éligible.
  </p><div class="table" id="id-1.10.5.21.4"><p class="title"><strong>Tableau 52.17. Colonnes de <code class="structname">pg_publication_tables</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_publication_tables" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pubname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-publication.html" title="51.40. pg_publication"><code class="structname">pg_publication</code></a>.<code class="structfield">pubname</code>)
       </p>
       <p>
        Nom de la publication
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tablename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">attnames</code> <code class="type">name[]</code>
       (référence <a class="link" href="catalog-pg-attribute.html" title="51.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attname</code>)
      </p>
      <p>
       Noms des colonnes de table incluses dans la publication. Ceci contient
       toutes les colonnes de la table quand l'utilisateur n'indique pas la
       liste des colonnes pour la table.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">rowfilter</code> <code class="type">text</code>
      </p>
      <p>
       Expression pour la condition de qualification de la publication de la
       table.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
