---
title: "ALTER STATISTICS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER STATISTICS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterstatistics.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterstatistics.html">16</a> / <a href="../15/sql-alterstatistics.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterserver.html" title="ALTER SERVER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER SERVER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER SUBSCRIPTION</td></tr></table></div><a id="SQL-ALTERSTATISTICS"></a><div class="titlepage"></div><a id="id-1.9.3.32.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER STATISTICS</span>

<div class="pgContent"><p>ALTER STATISTICS — 
   Modifier la définition d'un objet statistique étendu
  </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER STATISTICS <em class="replaceable"><code>name</code></em> SET STATISTICS { <em class="replaceable"><code>nouvelle_cible</code></em> | DEFAULT }
  </pre></div>

## Description { id="id-1.9.3.32.5" }

<div class="pgContent"><p>
   <code class="command">ALTER STATISTICS</code> change les paramètres d'un objet
   statistiques étendu existant. Tous les paramètres qui n'ont pas été
   spécifiquement positionnés dans la commande <code class="command">ALTER
   STATISTICS</code> conservent leurs précédentes valeurs.
  </p><p>
   Vous devez être propriétaire de l'objet statistique pour pouvoir utiliser
   <code class="command">ALTER STATISTICS</code>. Pour changer le schéma d'un objet
   statistiques, vous devez également avoir le droit <code class="literal">CREATE</code>
   sur le nouveau schéma. Pour modifier le propriétaire, vous devez être capable
   d'utiliser <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et
   ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma d'un objet
   statistique. (Ces restrictions assurent que la modification du propriétaire
   ne fasse rien que vous ne pourriez faire en supprimant et recréant l'objet
   statistiques. Néanmoins, un superutilisateur peut de toute façon modifier
   le propriétaire de n'importe quel objet statistique.)
  </p></div>

## Paramètres { id="id-1.9.3.32.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom (éventuellement qualifié du nom du schéma) de l'objet statistique
       devant être modifié.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
       Le nom d'utilisateur du nouveau propriétaire de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
       Le nouveau schéma de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_cible</code></em></span></dt><dd><p>
       La cible de la récupération de statistiques pour cet objet lors des
       prochaines opérations <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>.  La cible est
       contenue dans l'intervalle 0 à 10000. Sinon, configurez la à
       <code class="literal">DEFAULT</code>
       pour revenir à l'utilisation de la cible statistique par défaut
       du système (<a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>).
       (La configurer à -1 est l'ancienne façon d'obtenir le même
       résultat.) Pour plus d'informations sur
       l'utilisation des statistiques par l'optimiseur de
       <span class="productname">PostgreSQL</span>, référez-vous à <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>.
      </p></dd></dl></div><p>
  </p></div>

## Compatibilité { id="id-1.9.3.32.7" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">ALTER STATISTICS</code> dans le standard
   SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.32.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createstatistics.html" title="CREATE STATISTICS"><span class="refentrytitle">CREATE STATISTICS</span></a>, <a class="xref" href="sql-dropstatistics.html" title="DROP STATISTICS"><span class="refentrytitle">DROP STATISTICS</span></a></span></div>
