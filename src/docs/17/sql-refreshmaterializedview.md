---
title: "REFRESH MATERIALIZED VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REFRESH MATERIALIZED VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-refreshmaterializedview.html">18</a> / <strong>17</strong> / <a href="../16/sql-refreshmaterializedview.html">16</a> / <a href="../15/sql-refreshmaterializedview.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-reassign-owned.html" title="REASSIGN OWNED">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-reindex.html" title="REINDEX">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">REASSIGN OWNED </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> REINDEX</td></tr></table></div><a id="SQL-REFRESHMATERIALIZEDVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.162.1" class="indexterm"></a></div>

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
   </p><pre class="programlisting">
REFRESH MATERIALIZED VIEW resume_commandes;
   </pre><p>
  </p><p>
   Cette commande libèrera le stockage associé avec la vue matérialisée
   <code class="literal">stats_base_annuel</code> et la laissera dans un état non
   parcourable :
   </p><pre class="programlisting">
REFRESH MATERIALIZED VIEW stats_base_annuel WITH NO DATA;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.162.9" }

<div class="pgContent"><p>
   <code class="command">REFRESH MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.162.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="refentrytitle">ALTER MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW"><span class="refentrytitle">DROP MATERIALIZED VIEW</span></a></span></div>
