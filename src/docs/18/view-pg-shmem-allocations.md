---
title: "53.27. pg_shmem_allocations"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_shmem_allocations</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-shmem-allocations.html">17</a> / <a href="../16/view-pg-shmem-allocations.html">16</a> / <a href="../15/view-pg-shmem-allocations.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-shadow.html" title="53.26. pg_shadow">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-shmem-allocations-numa.html" title="53.28. pg_shmem_allocations_numa">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.26. <code class="structname">pg_shadow</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.28. <code class="structname">pg_shmem_allocations_numa</code></td></tr></table></div></div>

## 53\.27\. <code class="structname">pg\_shmem\_allocations</code> { id="VIEW-PG-SHMEM-ALLOCATIONS" }

<div class="pgContent"><a id="id-1.10.5.31.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_shmem_allocations</code> affiche les
   allocations réalisées par le serveur pour le segment de mémoire partagée.
   Ceci inclut la mémoire allouée par <span class="productname">PostgreSQL</span>
   lui-même et celle allouée par les extensions utilisant le mécanisme
   détaillé dans <a class="xref" href="xfunc-c.html#XFUNC-SHARED-ADDIN" title="36.10.11. Mémoire partagée">Section 36.10.11</a>.
  </p><p>
   Notez que cette vue n'inclut pas la mémoire allouée en utilisant
   l'infrastructure de mémoire partagée dynamique.
  </p><div class="table" id="id-1.10.5.31.5"><p class="title"><strong>Tableau 53.27. Colonnes de <code class="structname">pg_shmem_allocations</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_shmem_allocations" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Nom de l'allocation de mémoire partagée. NULL pour la mémoire
        inutilisée et <code class="literal">&lt;anonymous&gt;</code> pour les
        allocations anonymes.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">off</code> <code class="type">int8</code>
       </p>
       <p>
        Décalage à partir duquel l'allocation commence. NULL pour les
        allocations anonymes car les détails relatifs sont inconnus.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">size</code> <code class="type">int8</code>
       </p>
       <p>
        Taille de l'allocation en octets
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">allocated_size</code> <code class="type">int8</code>
       </p>
       <p>
        Taille de l'allocation en octets incluant l'alignement. Pour les allocations
        anonymes, aucune information n'est disponible sur l'alignement, donc
        les colonnes <code class="literal">size</code> et
        <code class="literal">allocated_size</code> seront identiques. L'alignement n'a
        pas de signification pour la mémoire libre, donc les colonnes seront
        identiques aussi dans ce cas.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les allocations anonymes sont des allocations réalisées directement avec
   with <code class="literal">ShmemAlloc()</code>, plutôt que via
   <code class="literal">ShmemInitStruct()</code> ou <code class="literal">ShmemInitHash()</code>.
  </p><p>
   Par défaut, la vue <code class="structname">pg_shmem_allocations</code> peut
   seulement être lue par les superutilisateurs et par les rôles disposant des
   droits du rôle <code class="literal">pg_read_all_stats</code>.
  </p></div>
