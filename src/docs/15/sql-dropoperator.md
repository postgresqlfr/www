---
title: "DROP OPERATOR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP OPERATOR</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropoperator.html">18</a> / <a href="../17/sql-dropoperator.html">17</a> / <a href="../16/sql-dropoperator.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropopclass.html" title="DROP OPERATOR CLASS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP MATERIALIZED VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP OPERATOR CLASS</td></tr></table></div><a id="SQL-DROPOPERATOR"></a><div class="titlepage"></div><a id="id-1.9.3.119.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP OPERATOR</span>

<div class="pgContent"><p>DROP OPERATOR — Supprimer un opérateur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP OPERATOR [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> ) [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.119.5" }

<div class="pgContent"><p>
   <code class="command">DROP OPERATOR</code> supprime un opérateur.
   Seul le propriétaire de l'opérateur peut exécuter cette commande.
  </p></div>

## Paramètres { id="id-1.9.3.119.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'opérateur (éventuellement qualifié du nom du schéma) à supprimer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em></span></dt><dd><p>
      Le type de données de l'opérande gauche de l'opérateur ;
      <code class="literal">NONE</code> est utilisé si l'opérateur n'en a pas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
      Le type de données de l'opérande droit de l'opérateur.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de l'opérateur sont automatiquement supprimés
      (tels que les vues les utilisant), ainsi que tous les objets dépendants
      de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      L'opérateur n'est pas supprimé si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.119.7" }

<div class="pgContent"><p>
   Supprimer l'opérateur puissance <code class="literal">a^b</code> sur le type <code class="type">integer</code> :
   </p><pre class="programlisting">DROP OPERATOR ^ (integer, integer);
   </pre><p>
  </p><p>
   Supprimer l'opérateur de complément binaire <code class="literal">~b</code>
   sur le type <code class="type">bit</code> :
   </p><pre class="programlisting">DROP OPERATOR ~ (none, bit);
   </pre><p>
  </p><p>
   Supprimer de multiples opérateurs en une commande :
   </p><pre class="programlisting">
DROP OPERATOR ~ (none, bit), ^ (integer, integer);
   </pre></div>

## Compatibilité { id="id-1.9.3.119.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP OPERATOR</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.119.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="refentrytitle">CREATE OPERATOR</span></a>, <a class="xref" href="sql-alteroperator.html" title="ALTER OPERATOR"><span class="refentrytitle" id="SQL-ALTEROPERATOR-TITLE">ALTER OPERATOR</span></a></span></div>
