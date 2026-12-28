---
title: "52.28. pg_stats_ext"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_stats_ext</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-stats-ext.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-stats-ext.html">16</a> / <a href="../15/view-pg-stats-ext.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-stats.html" title="52.27. pg_stats"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.27. pg_stats</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 52. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/view-pg-stats-ext.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-stats-ext-exprs.html" title="52.29. pg_stats_ext_exprs">52.29. pg_stats_ext_exprs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.28\. <code class="structname">pg\_stats\_ext</code> { id="VIEW-PG-STATS-EXT" }

<div class="pgContent"><a id="id-1.10.5.32.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_stats_ext</code> fournit un accès aux
   informations sur chaque objet statistique étendu dans la base,
   combinant les informations enregistrées dans les catalogues <a class="link" href="catalog-pg-statistic-ext.html" title="51.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>
   et <a class="link" href="catalog-pg-statistic-ext-data.html" title="51.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.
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
   <a class="link" href="catalog-pg-statistic-ext.html" title="51.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.
  </p><div class="table" id="id-1.10.5.32.5"><p class="title"><strong>Tableau 52.28. Colonnes de <code class="structname">pg_stats_ext</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_stats_ext" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">statistics_schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant l'objet de statistique étendue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">statistics_name</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-statistic-ext.html" title="51.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>.<code class="structfield">stxname</code>)
       </p>
       <p>
        Nom de l'objet de statistiques étendues
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">statistics_owner</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Propriétaire des statistiques étendues
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attnames</code> <code class="type">name[]</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="51.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attname</code>)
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
       (référence <a class="link" href="catalog-pg-statistic-ext-data.html" title="51.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.<code class="structfield">stxdinherit</code>)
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-stats.html" title="52.27. pg_stats"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.27. pg_stats</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 52. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/view-pg-stats-ext.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-stats-ext-exprs.html" title="52.29. pg_stats_ext_exprs">52.29. pg_stats_ext_exprs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/view-pg-stats-ext.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
