---
title: "53.29. pg_stats"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_stats</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-stats.html">17</a> / <a href="../16/view-pg-stats.html">16</a> / <a href="../15/view-pg-stats.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-shmem-allocations-numa.html" title="53.28. pg_shmem_allocations_numa">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-stats-ext.html" title="53.30. pg_stats_ext">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.28. <code class="structname">pg_shmem_allocations_numa</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.30. <code class="structname">pg_stats_ext</code></td></tr></table></div></div>

## 53\.29\. <code class="structname">pg\_stats</code> { id="VIEW-PG-STATS" }

<div class="pgContent"><a id="id-1.10.5.33.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_stats</code> fournit un accès aux informations
   stockées dans la table système
   <a class="link" href="catalog-pg-statistic.html" title="52.51. pg_statistic"><code class="structname">pg_statistic</code></a>.
   Cette vue n'autorise l'accès qu'aux seules lignes de
   <a class="link" href="catalog-pg-statistic.html" title="52.51. pg_statistic"><code class="structname">pg_statistic</code></a>
   correspondant aux tables sur
   lesquelles l'utilisateur a un droit de lecture. Elle peut donc sans
   risque être publiquement accessible en lecture.
  </p><p>
   <code class="structname">pg_stats</code> est aussi conçue pour afficher l'information
   dans un format plus lisible que le catalogue sous-jacent  --  au prix de
   l'extension du schéma lorsque de nouveaux types de connecteurs sont définis dans
   <a class="link" href="catalog-pg-statistic.html" title="52.51. pg_statistic"><code class="structname">pg_statistic</code></a>.
  </p><div class="table" id="id-1.10.5.33.5"><p class="title"><strong>Tableau 53.29. Colonnes de <code class="structname">pg_stats</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stats" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="52.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tablename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="52.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attname</code>)
       </p>
       <p>
        Nom de la colonne décrite par la ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">inherited</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, cette ligne inclut les colonnes enfant de l'héritage,
        pas seulement les valeurs de la table spécifiée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">null_frac</code> <code class="type">float4</code>
       </p>
       <p>
        Fraction d'entrées de colonnes qui sont NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">avg_width</code> <code class="type">int4</code>
       </p>
       <p>
        Largeur moyenne en octets des entrées de la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">n_distinct</code> <code class="type">float4</code>
       </p>
       <p>
        Si positif, nombre estimé de valeurs distinctes dans
        la colonne. Si négatif, nombre de valeurs distinctes divisé par le
        nombre de lignes, le tout muliplié par -1. (La forme négative est utilisée
        quand <code class="command">ANALYZE</code> croit que le nombre de valeurs distinctes a
        tendance à grossir au fur et à mesure que la table grossit ; la forme
        positive est utilisée lorsque la commande semble avoir un nombre fixe de
        valeurs possibles.) Par exemple, -1 indique une colonne unique pour
        laquelle le nombre de valeurs distinctes est identique au nombre de
        lignes.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_vals</code> <code class="type">anyarray</code>
       </p>
       <p>
        Liste de valeurs habituelles de la colonne. (NULL si
        aucune valeur ne semble identique aux autres.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_freqs</code> <code class="type">float4[]</code>
       </p>
       <p>
        Liste de fréquences des valeurs les plus courantes,
        c'est-à-dire le nombre d'occurrences de chacune divisé par le nombre
        total de lignes. (NULL lorsque
        <code class="structfield">most_common_vals</code> l'est.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">histogram_bounds</code> <code class="type">anyarray</code>
       </p>
       <p>
        Liste de valeurs qui divisent les valeurs de la colonne en
        groupes de population approximativement identiques. Les valeurs dans
        <code class="structfield">most_common_vals</code>, s'il y en a, sont omises de ce
        calcul d'histogramme. (Cette colonne est NULL si le type de données de la
        colonne ne dispose pas de l'opérateur <code class="literal">&lt;</code> ou si la liste
        <code class="structfield">most_common_vals</code> compte la population complète.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">correlation</code> <code class="type">float4</code>
       </p>
       <p>
        Corrélation statistique entre l'ordre physique des lignes et
        l'ordre logique des valeurs de la colonne. Ceci va de -1 à +1. Lorsque la
        valeur est proche de -1 ou +1, un parcours de l'index sur la colonne
        est estimé moins coûteux que si cette valeur tend vers 0, à cause de la
        réduction du nombre d'accès aléatoires au disque. (Cette colonne est NULL si le type
        de données de la colonne ne dispose pas de l'opérateur <code class="literal">&lt;</code>.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_elems</code> <code class="type">anyarray</code>
       </p>
       <p>
        Une liste des valeurs non NULL les plus communes apparaissant parmi les
        valeurs de la colonne (NULL pour les types scalaires).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_elem_freqs</code> <code class="type">float4[]</code>
       </p>
       <p>
        Une liste des fréquences des valeurs les plus communes, c'est-à-dire
        la fraction des lignes contenant au moins une instance de la valeur
        donnée. Deux ou trois valeurs supplémentaires suivent les fréquences
        par élément ; elles correspondent au minimum et au maximum des
        fréquences précédentes par élément, et en option la fréquence des
        éléments NULL.
        (NULL quand <code class="structfield">most_common_elems</code> est NULL.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">elem_count_histogram</code> <code class="type">float4[]</code>
       </p>
       <p>
        Un histogramme du nombre de valeurs distinctes et non NULL parmi les
        valeurs de la colonnes, suivi de la moyenne des éléments distincts non
        NULL. (NULL pour les types scalaires.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">range_length_histogram</code> <code class="type">anyarray</code>
      </p>
      <p>
       Un histogramme des longueurs d'intervalle non vide et non NULL pour
       une colonne de type range. (NULL pour les autres types.)
      </p>
      <p>
       Cet histogramme est calculée en utilisant la fonction d'intervalle
       <code class="function">subtype_diff</code>, que les limites des intervalles
       soit inclusives ou pas.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">range_empty_frac</code> <code class="type">float4</code>
      </p>
      <p>
       Ratio d'intervalles vides dans les valeurs de cette colonne.
       (NULL pour les autres types.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">range_bounds_histogram</code> <code class="type">anyarray</code>
      </p>
      <p>
       Un histogramme des limites basse et haute des valeurs de type range
       non vides et non NULL. (NULL pour les autres types.)
      </p>
      <p>
       Ces deux histogrammes sont représentés comme un simple tableau
       d'intervalles, dont les limites basses représentent l'histogramme
       des limites basses et les limites hautes représentent l'histogramme
       des limites hautes.
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Le nombre maximum d'entrées dans les champs de type tableau est
   configurable colonne par colonne en utilisant la commande <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE SET
   STATISTICS</code></a> ou globalement avec le paramètre d'exécution
   <a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>.
  </p></div>
