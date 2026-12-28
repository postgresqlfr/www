---
title: "54.29. pg_stats_ext_exprs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_stats_ext_exprs</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-stats-ext-exprs.html">18</a> / <a href="../17/view-pg-stats-ext-exprs.html">17</a> / <a href="../16/view-pg-stats-ext-exprs.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.28. pg_stats_ext</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 54. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/view-pg-stats-ext-exprs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-tables.html" title="54.30. pg_tables">54.30. pg_tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.29\. <code class="structname">pg\_stats\_ext\_exprs</code> { id="VIEW-PG-STATS-EXT-EXPRS" }

<div class="pgContent"><a id="id-1.10.5.33.2" class="indexterm"></a><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.28. pg_stats_ext</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 54. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/view-pg-stats-ext-exprs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-tables.html" title="54.30. pg_tables">54.30. pg_tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/view-pg-stats-ext-exprs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
