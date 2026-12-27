---
title: "53.28. pg_shmem_allocations_numa"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_shmem_allocations_numa</code></span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-shmem-allocations.html" title="53.27. pg_shmem_allocations">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-stats.html" title="53.29. pg_stats">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.27. <code class="structname">pg_shmem_allocations</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.29. <code class="structname">pg_stats</code></td></tr></table></div></div>

## 53\.28\. <code class="structname">pg\_shmem\_allocations\_numa</code> { id="VIEW-PG-SHMEM-ALLOCATIONS-NUMA" }

<div class="pgContent"><a id="id-1.10.5.32.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_shmem_allocations_numa</code> affiche comment
   les allocations de mémoire partagées sont distribuées dans le segment de
   mémoire partagée entre les nœuds NUMA. Ceci inclut la mémoire allouée par
   <span class="productname">PostgreSQL</span> lui-même et la mémoire allouée par les
   extensions en utilisant le mécanisme détaillé dans
   <a class="xref" href="xfunc-c.html#XFUNC-SHARED-ADDIN" title="36.10.11. Mémoire partagée">Section 36.10.11</a>. Cette vue affichera plusieurs lignes
   pour chacun des segments de mémoire partagée fourni, partagé entre les nœuds
   NUMMA. Cette vue ne devrait pas être lue par les systèmes de supervision
   car elle est très lente et pourrait finir par allouer de la mémoire partagée
   si elle n'était pas utilisée auparavant. La limitation actuelle pour cette
   vue est de ne pas afficher les allocations anonymes de mémoire partagée.
  </p><p>
   Notez que cette vue n'inclut pas la mémoire allouée par l'infrastructure
   de mémoire partagée dynamique.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
      Lors de la détermination du nœud <acronym class="acronym">NUMA</acronym>, la vue touche
      tous les blocs mémoires pour le segment de mémoire partagée. Cela forcera
      une allocation de mémoire partagée, si elle n'était pas déjà allouée, et
      la mémoire pourrait être allouée sur un seul nœud <acronym class="acronym">NUMA</acronym>
      (suivant la configuration système).
    </p></div><div class="table" id="id-1.10.5.32.6"><p class="title"><strong>Tableau 53.28. Colonnes de <code class="structname">pg_shmem_allocations_numa</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_shmem_allocations_numa" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de données
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">name</code> <code class="type">text</code>
      </p>
      <p>
       Le nom de l'allocation de mémoire partagée.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">numa_node</code> <code class="type">int4</code>
      </p>
      <p>
       Identifiant du nœud <acronym class="acronym">NUMA</acronym>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">size</code> <code class="type">int8</code>
      </p>
      <p>
       Taille de l'allocation mémoire pour ce nœud NUMA particulier en octets
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Par défaut, la vue <code class="structname">pg_shmem_allocations_numa</code> peut
   être lue uniquement pas les superutilisateurs ou par les rôles membres du
   rôle <code class="literal">pg_read_all_stats</code>.
  </p></div>
