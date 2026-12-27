---
title: "DROP OPERATOR FAMILY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP OPERATOR FAMILY</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropopfamily.html">18</a> / <a href="../17/sql-dropopfamily.html">17</a> / <a href="../16/sql-dropopfamily.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropopclass.html" title="DROP OPERATOR CLASS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-drop-owned.html" title="DROP OWNED">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP OPERATOR CLASS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP OWNED</td></tr></table></div><a id="SQL-DROPOPFAMILY"></a><div class="titlepage"></div><a id="id-1.9.3.121.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP OPERATOR FAMILY</span>

<div class="pgContent"><p>DROP OPERATOR FAMILY — Supprimer une famille d'opérateur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP OPERATOR FAMILY [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexage</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.121.5" }

<div class="pgContent"><p>
   <code class="command">DROP OPERATOR FAMILY</code> supprime une famille d'opérateur
   existante. Pour exécuter cette commande, vous devez être le propriétaire de
   la famille d'opérateur.
  </p><p>
   <code class="command">DROP OPERATOR FAMILY</code> inclut la suppression de toutes
   classes d'opérateurs contenues dans la famille, mais elle ne supprime pas les
   opérateurs et fonctions référencées par la famille. Si des index dépendent
   des classes d'opérateurs de la famille, vous devez ajouter
   <code class="literal">CASCADE</code> pour que la suppression réussisse.
  </p></div>

## Paramètres { id="id-1.9.3.121.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si la famille d'opérateur n'existe pas. Un
      message de niveau « NOTICE » est enregistré dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la famille d'opérateur (quelque fois qualifié du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>methode_indexage</code></em></span></dt><dd><p>
      Le nom de la méthode d'accès à l'index associée à la famille d'opérateur.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant de cette famille
      d'opérateur, ainsi que tous les objets dépendants de ces objets (voir
      <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse la suppression de la famille d'opérateur si des objets en dépendent.
      C'est la valeur par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.121.7" }

<div class="pgContent"><p>
   Supprimer la famille d'opérateur B-tree <code class="literal">float_ops</code> :

   </p><pre class="programlisting">
DROP OPERATOR FAMILY float_ops USING btree;
   </pre><p>

   Cette commande échouera car il existe des index qui utilisent les classes
   d'opérateur de cette famille. Ajoutez <code class="literal">CASCADE</code> pour supprimer
   les index avec la famille d'opérateurs.
  </p></div>

## Compatibilité { id="id-1.9.3.121.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP OPERATOR FAMILY</code> dans
   le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.121.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY"><span class="refentrytitle">ALTER OPERATOR FAMILY</span></a>, <a class="xref" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY"><span class="refentrytitle">CREATE OPERATOR FAMILY</span></a>, <a class="xref" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS"><span class="refentrytitle">ALTER OPERATOR CLASS</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopclass.html" title="DROP OPERATOR CLASS"><span class="refentrytitle">DROP OPERATOR CLASS</span></a></span></div>
