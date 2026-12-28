---
title: "REFRESH MATERIALIZED VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REFRESH MATERIALIZED VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-refreshmaterializedview.html">18</a> / <strong>17</strong> / <a href="../16/sql-refreshmaterializedview.html">16</a> / <a href="../15/sql-refreshmaterializedview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-reassign-owned.html" title="REASSIGN OWNED"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> REASSIGN OWNED</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-refreshmaterializedview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-reindex.html" title="REINDEX">REINDEX <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-REFRESHMATERIALIZEDVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.162.1" class="indexterm"></a></div>

## <span class="refentrytitle">REFRESH MATERIALIZED VIEW</span>

<div class="pgContent"><p>REFRESH MATERIALIZED VIEW — remplacer le contenu d'une vue matérialisée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
REFRESH MATERIALIZED VIEW [ CONCURRENTLY ] <em class="replaceable"><code>nom</code></em>
    [ WITH [ NO ] DATA ]
  </pre></div>

## Description { id="id-1.9.3.162.5" }

<div class="pgContent"><p>
   <code class="command">REFRESH MATERIALIZED VIEW</code> remplace le contenu entier d'une
   vue matérialisée. Pour exécuter cette commande, vous devez avoir le droit
   <code class="literal">MAINTAIN</code> sur
   la vue matérialisée. L'ancien contenu est supprimé. Si <code class="literal">WITH
   DATA</code> est ajouté, la requête de la vue est exécutée pour fournir les
   nouvelles données et la vue matérialisée est laissé dans un état parcourable.
   Si <code class="literal">WITH NO DATA</code> est indiqué, aucune nouvelle donnée n'est
   générée et la vue matérialisée est laissée dans un état non parcourable.
  </p><p>
   <code class="literal">CONCURRENTLY</code> et <code class="literal">WITH NO DATA</code> ne peuvent
   pas être utilisées ensemble.
  </p></div>

## Paramètres { id="id-1.9.3.162.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">CONCURRENTLY</code></span></dt><dd><p>
      Rafraichit les données de la vue matérialisée sans bloquer les lectures
      de la vue matérialisée. Sans cette option, un rafraichissement des données
      qui affecte un grand nombre de lignes aura tendance à utiliser moins de
      ressources et à se terminer plus rapidement, mais pourrait bloquer les
      autres connexions qui essaieraient de lire la vue matérialisée. Cette
      option pourrait être plus rapide dans les cas où le nombre de lignes mises
      à jour est plus petit.
     </p><p>
      Cette option est seulement autorisée s'il existe au moins un index
      <code class="literal">UNIQUE</code> sur la vue matérialisée utilisant uniquement
      les noms de colonnes et incluant toutes les lignes ; autrement dit,
      cela ne peut pas être un index fonctionnel ou partiel (incluant une clause
      <code class="literal">WHERE</code>).
     </p><p>
      Cette option peut seulement être utilisée quand la vue matérialisée est déjà
      peuplée.
     </p><p>
      Même avec cette option, seul un <code class="literal">REFRESH</code> peut être exécuté
      à un instant t sur une vue matérialisé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Ne renvoie pas d'erreur si la vue matérialisée n'existe pas. Un
      message d'avertissement est renvoyé dans ce cas.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.162.7" }

<div class="pgContent"><p>
   S'il existe une clause <code class="literal">ORDER BY</code> dans la requête de
   définition de la vue, le contenu original de la vue matérialisée sera trié de
   cette façon. Cependant, <code class="command">REFRESH MATERIALIZED VIEW</code> ne
   garantit pas de préserver cet ordre.
  </p><p>
   Quand <code class="command">REFRESH MATERIALIZED VIEW</code> est en cours
   d'exécution, le paramètre <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié temporairement en
   <code class="literal">pg_catalog, pg_temp</code>.
  </p></div>

## Exemples { id="id-1.9.3.162.8" }

<div class="pgContent"><p>
   Cette commande remplacera le contenu de la vue matérialisée
   <code class="literal">resume_commandes</code> en utilisant la requête indiquée dans
   la définition de la vue matérialisée et en la laissant dans un état
   parcourable :
   </p></div>

```sql
REFRESH MATERIALIZED VIEW resume_commandes;
   
```

<div class="pgContent"><p>
  </p><p>
   Cette commande libèrera le stockage associé avec la vue matérialisée
   <code class="literal">stats_base_annuel</code> et la laissera dans un état non
   parcourable :
   </p></div>

```sql
REFRESH MATERIALIZED VIEW stats_base_annuel WITH NO DATA;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.162.9" }

<div class="pgContent"><p>
   <code class="command">REFRESH MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.162.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="refentrytitle">ALTER MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW"><span class="refentrytitle">DROP MATERIALIZED VIEW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-reassign-owned.html" title="REASSIGN OWNED"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> REASSIGN OWNED</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-refreshmaterializedview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-reindex.html" title="REINDEX">REINDEX <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-refreshmaterializedview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/refresh_materialized_view.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
