---
title: "DROP OPERATOR CLASS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP OPERATOR CLASS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropopclass.html">18</a> / <a href="../17/sql-dropopclass.html">17</a> / <strong>16</strong> / <a href="../15/sql-dropopclass.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropoperator.html" title="DROP OPERATOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropopfamily.html" title="DROP OPERATOR FAMILY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP OPERATOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP OPERATOR FAMILY</td></tr></table></div><a id="SQL-DROPOPCLASS"></a><div class="titlepage"></div><a id="id-1.9.3.120.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP OPERATOR CLASS</span>

<div class="pgContent"><p>DROP OPERATOR CLASS — Supprimer une classe d'opérateurs</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP OPERATOR CLASS [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_index</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.120.5" }

<div class="pgContent"><p>
   <code class="command">DROP OPERATOR CLASS</code> supprime une classe d'opérateurs.
   Seul le propriétaire de la classe peut la supprimer.
  </p><p>
   <code class="command">DROP OPERATOR CLASS</code> ne supprime aucun des opérateurs et
   aucune des fonctions référencés par la classe. Si un index dépend de la
   classe d'opérateurs, vous devez indiquer <code class="literal">CASCADE</code> pour que
   la suppression se fasse réellement.
  </p></div>

## Paramètres { id="id-1.9.3.120.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) d'une classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>méthode_index</code></em></span></dt><dd><p>
      Le nom de la méthode d'accès aux index pour laquelle l'opérateur est défini.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de cette classe sont automatiquement supprimés
      (tels que les index), ainsi que tous les objets dépendants de ces objets
      (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La classe d'opérateurs n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.120.7" }

<div class="pgContent"><p>
   <code class="command">DROP OPERATOR CLASS</code> ne supprimera pas la famille
   d'opérateur contenant la classe, même si la famille en devient vide (en
   particulier, dans le cas où la famille a été implicitement créée par
   <code class="command">CREATE OPERATOR CLASS</code>). Avoir une famille d'opérateur
   vide est sans risque. Pour plus de clareté, il est préférable de supprimer
   la famille avec <code class="command">DROP OPERATOR FAMILY</code> ; ou encore
   mieux, utilisez <code class="command">DROP OPERATOR FAMILY</code> dès le début.
  </p></div>

## Exemples { id="id-1.9.3.120.8" }

<div class="pgContent"><p>
   Supprimer la classe d'opérateurs <code class="literal">widget_ops</code> des index
   de type arbre-balancé (B-tree) :

   </p><pre class="programlisting">DROP OPERATOR CLASS widget_ops USING btree;
   </pre><p>

   La commande échoue si un index utilise la classe
   d'opérateur. <code class="literal">CASCADE</code> permet de supprimer ces index simultanément.
  </p></div>

## Compatibilité { id="id-1.9.3.120.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP OPERATOR CLASS</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.120.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS"><span class="refentrytitle">ALTER OPERATOR CLASS</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopfamily.html" title="DROP OPERATOR FAMILY"><span class="refentrytitle">DROP OPERATOR FAMILY</span></a></span></div>
