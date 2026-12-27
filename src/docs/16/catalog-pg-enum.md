---
title: "53.20. pg_enum"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_enum</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-enum.html">18</a> / <a href="../17/catalog-pg-enum.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-enum.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-description.html" title="53.19. pg_description">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-event-trigger.html" title="53.21. pg_event_trigger">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.19. <code class="structname">pg_description</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.21. <code class="structname">pg_event_trigger</code></td></tr></table></div></div>

## 53\.20\. <code class="structname">pg\_enum</code> { id="CATALOG-PG-ENUM" }

<div class="pgContent"><a id="id-1.10.4.22.2" class="indexterm"></a><p>
   Le catalogue système <code class="structname">pg_enum</code> contient des
   entrées indiquant les valeurs et labels de chaque type enum. La
   représentation interne d'une valeur enum donnée est en fait l'OID de
   sa ligne associée dans <code class="structname">pg_enum</code>.
  </p><div class="table" id="id-1.10.4.22.4"><p class="title"><strong>Tableau 53.20. Colonnes de <code class="structname">pg_enum</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_enum" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">enumtypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>
        correspondant à cette valeur d'enum
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">enumsortorder</code> <code class="type">float4</code>
       </p>
       <p>
        La position de tri de cette valeur enum dans son type
        enum
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">enumlabel</code> <code class="type">name</code>
       </p>
       <p>
        Le label texte pour cette valeur d'enum
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les OID des lignes de <code class="structname">pg_enum</code> suivent une
   règle spéciale : les OID pairs sont garantis triés de la même
   façon que l'ordre de tri de leur type enum. Autrement dit, si deux OID
   pairs appartiennent au même type enum, l'OID le plus petit doit avoir
   la plus petite valeur dans la colonne
   <code class="structfield">enumsortorder</code>. Les valeurs d'OID impaires
   n'ont pas d'ordre de tri. Cette règle permet que les routines de
   comparaison d'enum évitent les recherches dans les catalogues dans la
   plupart des cas standards. Les routines qui créent et modifient les
   types enum tentent d'affecter des OID paires aux valeurs enum tant que
   c'est possible.
  </p><p>
   Quand un type enum est créé, ses membres sont affectés dans l'ordre
   des positions 1..<em class="replaceable"><code>n</code></em>. Les membres ajoutés par
   la suite doivent se voir affecter des valeurs négatives ou
   fractionnelles de <code class="structfield">enumsortorder</code>. Le seul
   prérequis pour ces valeurs est qu'elles soient correctement triées
   et uniques pour chaque type enum.
  </p></div>
