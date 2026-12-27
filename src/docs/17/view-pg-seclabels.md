---
title: "52.22. pg_seclabels"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_seclabels</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-seclabels.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-seclabels.html">16</a> / <a href="../15/view-pg-seclabels.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-rules.html" title="52.21. pg_rules">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 52. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-sequences.html" title="52.23. pg_sequences">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.21. <code class="structname">pg_rules</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.23. <code class="structname">pg_sequences</code></td></tr></table></div></div>

## 52\.22\. <code class="structname">pg\_seclabels</code> { id="VIEW-PG-SECLABELS" }

<div class="pgContent"><a id="id-1.10.5.26.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_seclabels</code> fournit des informations
   sur les labels de sécurité. C'est une version du catalogue
   <a class="link" href="catalog-pg-seclabel.html" title="51.46. pg_seclabel"><code class="structname">pg_seclabel</code></a>
   bien plus lisible.
  </p><div class="table" id="id-1.10.5.26.4"><p class="title"><strong>Tableau 52.22. Colonnes de <code class="structname">pg_seclabels</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_seclabels" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objoid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet concerné par ce label de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système où cet objet apparaît
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour un label de sécurité sur une colonne d'une table, cette
        colonne correspond au numéro de colonne (les colonnes
        <code class="structfield">objoid</code> et
        <code class="structfield">classoid</code> font référence à la table).
        Pour tous les autres types d'objets, cette colonne vaut zéro.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objtype</code> <code class="type">text</code>
       </p>
       <p>
        Le type d'objet auquel s'applique ce label, en texte.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du schéma de cet objet si applicable ; NULL dans les
        autres cas.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objname</code> <code class="type">text</code>
       </p>
       <p>
        Le nom de l'objet auquel s'applique ce label, en texte.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">provider</code> <code class="type">text</code>
        (référence <a class="link" href="catalog-pg-seclabel.html" title="51.46. pg_seclabel"><code class="structname">pg_seclabel</code></a>.<code class="structfield">provider</code>)
       </p>
       <p>
        Le fournisseur associé à ce label
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">label</code> <code class="type">text</code>
        (référence <a class="link" href="catalog-pg-seclabel.html" title="51.46. pg_seclabel"><code class="structname">pg_seclabel</code></a>.<code class="structfield">label</code>)
       </p>
       <p>
        Le label de sécurité appliqué à cet objet.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
