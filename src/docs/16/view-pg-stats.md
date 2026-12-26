<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.27. pg_stats</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-shmem-allocations.html" title="54.26. pg_shmem_allocations" /><link rel="next" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_stats</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-shmem-allocations.html" title="54.26. pg_shmem_allocations">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.26. <code class="structname">pg_shmem_allocations</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.28. <code class="structname">pg_stats_ext</code></td></tr></table></div><div class="sect1" id="VIEW-PG-STATS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.27. <code class="structname">pg_stats</code> <a href="#VIEW-PG-STATS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.31.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_stats</code> fournit un accès aux informations
   stockées dans la table système
   <a class="link" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><code class="structname">pg_statistic</code></a>.
   Cette vue n'autorise l'accès qu'aux seules lignes de
   <a class="link" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><code class="structname">pg_statistic</code></a>
   correspondant aux tables sur
   lesquelles l'utilisateur a un droit de lecture. Elle peut donc sans
   risque être publiquement accessible en lecture.
  </p><p>
   <code class="structname">pg_stats</code> est aussi conçue pour afficher l'information
   dans un format plus lisible que le catalogue sous-jacent  --  au prix de
   l'extension du schéma lorsque de nouveaux types de connecteurs sont définis dans
   <a class="link" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><code class="structname">pg_statistic</code></a>.
  </p><div class="table" id="id-1.10.5.31.5"><p class="title"><strong>Tableau 54.27. Colonnes de <code class="structname">pg_stats</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stats" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tablename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attname</code>)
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
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Le nombre maximum d'entrées dans les champs de type tableau est
   configurable colonne par colonne en utilisant la commande <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE SET
   STATISTICS</code></a> ou globalement avec le paramètre d'exécution
   <a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>.
  </p></div></div></body></html>