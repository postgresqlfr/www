<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.28. pg_stats_ext</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-stats.html" title="54.27. pg_stats" /><link rel="next" href="view-pg-stats-ext-exprs.html" title="54.29. pg_stats_ext_exprs" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_stats_ext</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-stats.html" title="54.27. pg_stats">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-stats-ext-exprs.html" title="54.29. pg_stats_ext_exprs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.27. <code class="structname">pg_stats</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.29. <code class="structname">pg_stats_ext_exprs</code></td></tr></table></div><div class="sect1" id="VIEW-PG-STATS-EXT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.28. <code class="structname">pg_stats_ext</code> <a href="#VIEW-PG-STATS-EXT" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.32.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_stats_ext</code> fournit un accès aux
   informations sur chaque objet statistique étendu dans la base,
   combinant les informations enregistrées dans les catalogues <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>
   et <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.
   Cette vue autorise l'accès aux seules lignes de
   <code class="structname">pg_statistic_ext</code> et
   <code class="structname">pg_statistic_ext_data</code> correspondant aux tables dont
   l'utilisateur est propriétaire et, du coup, l'accès public à cette vue ne
   pose pas de problème de sécurité.
  </p><p>
   <code class="structname">pg_stats_ext</code> est aussi conçu pour présenter les
   informations dans un format plus lisible que celles des catalogues
   sous-jacents  --  son schéma doit cependant être étendu quand de nouveaux
   types de statistiques étendues sont ajoutés à
   <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.
  </p><div class="table" id="id-1.10.5.32.5"><p class="title"><strong>Tableau 54.28. Colonnes de <code class="structname">pg_stats_ext</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stats_ext" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">statistics_schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant l'objet de statistique étendue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">statistics_name</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.<code class="structfield">stxname</code>)
       </p>
       <p>
        Nom de l'objet de statistiques étendues
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">statistics_owner</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Propriétaire des statistiques étendues
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attnames</code> <code class="type">name[]</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attname</code>)
       </p>
       <p>
        Noms des colonnes includes dans l'objet statistique étendue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">exprs</code> <code class="type">text[]</code>
      </p>
      <p>
       Expressions incluses dans l'objet de statistiques étendues
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">kinds</code> <code class="type">char[]</code>
       </p>
       <p>
        Types des statistiques étendues activées pour cet
        enregistrement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">inherited</code> <code class="type">bool</code>
       (référence <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.<code class="structfield">stxdinherit</code>)
      </p>
      <p>
       Si true, les statistiques incluent les colonnes des enfants héritées,
       pas uniquement les valeurs de la relation indiquée
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">n_distinct</code> <code class="type">pg_ndistinct</code>
       </p>
       <p>
        Nombre de valeurs distinctes pour la combinaison de valeurs de colonnes. Si
        supérieur à zéro, le nombre estimé de valeurs distinctes dans la
        combinaison. Si inférieur à zéro, le négatif du nombre de valeurs
        distinctes divisé par le nombre de lignes. (La forme négative est
        utilisée quand <code class="command">ANALYZE</code> croit que le nombre de
        valeurs distinctes pourrait bien grossir en même temps que la
        table ; la forme positive est utilisée quand la colonne semble
        avoir un nombre fixe de valeurs possibles.) Par exemple, -1 indique une
        combinaison unique de colonnes pour laquelle le nombre de combinaisons
        distinctes est identique au nombre de lignes.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dependencies</code> <code class="type">pg_dependencies</code>
       </p>
       <p>
        Statistiques de dépendance fonctionnelle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_vals</code> <code class="type">text[]</code>
       </p>
       <p>
        Une liste des combinaisons de valeurs les plus communes dans les
        colonnes. (NULL si aucune valeur n'est plus commune que les autres.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_val_nulls</code> <code class="type">bool[]</code>
       </p>
       <p>
        Une liste de drapeaux NULL pour les combinaisons les plus communes de
        valeurs. (NULL quand <code class="structfield">most_common_vals</code>
        l'est.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_freqs</code> <code class="type">float8[]</code>
       </p>
       <p>
        Une liste des fréquences des combinaisons les plus communes, autrement
        dit le nombre d'occurrences de chacune divisé par le nombre total de
        lignes. (NULL quand <code class="structfield">most_common_vals</code> l'est.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">most_common_base_freqs</code> <code class="type">float8[]</code>
       </p>
       <p>
        Une liste des fréquences de base des combinaisons les plus communes,
        autrement dit un produit des fréquences par valeur. (NULL quand
        <code class="structfield">most_common_vals</code> l'est.)
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Le nombre maximum d'entrées dans le tableau peut être contrôlé sur une base
   par colonne en utilisant la commande <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
   TABLE SET STATISTICS</code></a> ou globalement en configurant le paramètre <a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>.
  </p></div></div></body></html>