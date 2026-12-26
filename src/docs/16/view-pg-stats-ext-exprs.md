<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.29. pg_stats_ext_exprs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext" /><link rel="next" href="view-pg-tables.html" title="54.30. pg_tables" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_stats_ext_exprs</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-tables.html" title="54.30. pg_tables">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.28. <code class="structname">pg_stats_ext</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.30. <code class="structname">pg_tables</code></td></tr></table></div><div class="sect1" id="VIEW-PG-STATS-EXT-EXPRS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.29. <code class="structname">pg_stats_ext_exprs</code> <a href="#VIEW-PG-STATS-EXT-EXPRS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.33.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_stats_ext_exprs</code> fournit un accès aux
   informations sur toutes les expressions incluses dans les objets de
   statistiques étendues, combinant des informations enregistrées dans les
   catalogues <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>
   et <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.
   Cette vue donne accès seulement aux lignes de
   <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a> et <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>
   qui correspondent aux tables dont l'utilisateur est le propriétaire
   et qu'il est de ce fait sûr de permettre unaccès en lecture pour
   cette vue.
  </p><p>
   <code class="structname">pg_stats_ext_exprs</code> est aussi conçu pour présenter
   l'information dans un format plus lisible que les catalogues sous-jacents
    --  au coût que ce schéma doit être étendu quand la structure des
   statistiques change dans <code class="structname">pg_statistic_ext</code>.
  </p><div class="table" id="id-1.10.5.33.5"><p class="title"><strong>Tableau 54.29. Colonnes de <code class="structname">pg_stats_ext_exprs</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stats_ext_exprs" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">schemaname</code> <code class="type">name</code>
       (references <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
      </p>
      <p>
       Nom du schéma contenant la table
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">tablename</code> <code class="type">name</code>
       (references <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
      </p>
      <p>
       Nom de la table sur laquelle l'objet de statistiques est défini
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">statistics_schemaname</code> <code class="type">name</code>
       (references <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
      </p>
      <p>
       Nom du schéma contenant l'objet de statistiques
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">statistics_name</code> <code class="type">name</code>
       (references <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.<code class="structfield">stxname</code>)
      </p>
      <p>
       Nom de l'objet de statistique étendu
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">statistics_owner</code> <code class="type">name</code>
       (references <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
      </p>
      <p>
       Propriétaire de l'objet de statistique étendu
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">expr</code> <code class="type">text</code>
      </p>
      <p>
       Expression incluse dans l'objet de statistique étendu
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">inherited</code> <code class="type">bool</code>
       (référence <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.<code class="structfield">stxdinherit</code>)
      </p>
      <p>
       Si true, les statistiques incluent les colonnes des enfants héritées,
       pas uniquement les valeurs de la relation indiquée
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">null_frac</code> <code class="type">float4</code>
      </p>
      <p>
       Fraction des entrées NULL de l'expression
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">avg_width</code> <code class="type">int4</code>
      </p>
      <p>
       Taille moyenne en octets des entrées de l'expression
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">n_distinct</code> <code class="type">float4</code>
      </p>
      <p>
       Si supérieur à zéro, le nombre estimé de valeurs distinctes dans
       l'expression. Si inférieur à zéro, le négatif du nombre de valeurs
       distinctes divisé par le nombre de lignes. (La forme inverse est utilisé
       quand <code class="command">ANALYZE</code> croit que le nombre de valeurs
       distinctes va augmenter en même temps que la table grossit ;
       la forme positive est utilisée quand l'expression semble avoir un
       nombre fixe de valeurs possibles.) Par exemple, -1 indique une expression
       unique pour laquelle le nombre de valeurs distinctes est identique au
       nombre de lignes.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">most_common_vals</code> <code class="type">anyarray</code>
      </p>
      <p>
       Une liste des valeurs les plus communes de l'expression. (NULL si aucune
       valeur ne semble plus commune que les autres.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">most_common_freqs</code> <code class="type">float4[]</code>
      </p>
      <p>
       Une liste des fréquences des valeurs les plus communes,
       autrement dit nombre d'occurrences de chaque divisé par nombre total de
       lignes.
       (NULL quand <code class="structfield">most_common_vals</code> l'est.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">histogram_bounds</code> <code class="type">anyarray</code>
      </p>
      <p>
       Une liste des valeurs qui divisent les valeurs de l'expression en groupes
       de population approximativement identique. Les valeurs dans
       <code class="structfield">most_common_vals</code>, si présent, sont omises de
       ce calcul d'histogramme. (Cette expression est NULL si le type de données
       de l'expression n'a pas d'opérateur <code class="literal">&lt;</code> ou si la liste
       <code class="structfield">most_common_vals</code> contint la population entière.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">correlation</code> <code class="type">float4</code>
      </p>
      <p>
       Corrélation statistique entre l'ordre physique des lignes et
       l'ordre logique des valeurs de l'expression. Ceci va de -1 à +1. Lorsque
       la valeur est proche de -1 ou +1, un parcours de l'index sur
       l'expression est estimé moins coûteux que si cette valeur tend vers 0, à
       cause de la réduction du nombre d'accès aléatoires au disque. (Cette
       expression est NULL si le type de données de l'expression ne dispose pas
       de l'opérateur <code class="literal">&lt;</code>.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">most_common_elems</code> <code class="type">anyarray</code>
      </p>
      <p>
       Une liste de valeurs éléments non NULL apparaissant le plus fréquence
       dans les valeurs de l'expression. (NULL pour les types scalaires.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">most_common_elem_freqs</code> <code class="type">float4[]</code>
      </p>
      <p>
       Une liste des fréquences des valeurs d'éléments les plus communes,
       autrement dit la fraction des lignes contenant au moins une instance
       de la valeur donnée. Deux ou trois valeurs supplémentaires suivent
       les fréquences par élément ; ce sont les minimum et maximum des
       fréquences précédentes par élément, et optionnellement lafréquence des
       éléments NULL. (NULL quand <code class="structfield">most_common_elems</code>
       l'est.)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">elem_count_histogram</code> <code class="type">float4[]</code>
      </p>
      <p>
       Un histogramme du nombre de valeurs d'éléments distinctes nonNULL parmi
       les valeurs de l'expression, suivi par le nombre moyen d'éléments
       distincts non NULL. (NULL pour les types scalaires.)
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Le nombre maximum d'entrées dans les champs de type tableau peut être
   contrôlé colonne par colonne en utilisant l'instruction
   <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE SET STATISTICS</code>
   </a> ou globalement en configurant le paramètre
   <a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>.
  </p></div></div></body></html>