---
title: "DROP FUNCTION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP FUNCTION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropfunction.html">18</a> / <a href="../17/sql-dropfunction.html">17</a> / <strong>16</strong> / <a href="../15/sql-dropfunction.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropforeigntable.html" title="DROP FOREIGN TABLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropgroup.html" title="DROP GROUP">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP FOREIGN TABLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP GROUP</td></tr></table></div><a id="SQL-DROPFUNCTION"></a><div class="titlepage"></div><a id="id-1.9.3.114.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP FUNCTION</span>

<div class="pgContent"><p>DROP FUNCTION — Supprimer une fonction</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP FUNCTION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>modearg</code></em> ] [ <em class="replaceable"><code>nomarg</code></em> ] <em class="replaceable"><code>typearg</code></em> [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.114.5" }

<div class="pgContent"><p>
   <code class="command">DROP FUNCTION</code> supprime la définition d'une fonction.
   Seul le propriétaire de la fonction peut exécuter cette commande. Les
   types d'argument de la fonction doivent être
   précisés car plusieurs fonctions peuvent exister avec le même
   nom et des listes différentes d'arguments.
  </p></div>

## Paramètres { id="id-1.9.3.114.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la fonction. Si
      aucune liste d'argument n'est spécifiée, le nom doit être unique dans son
      schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>modearg</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>, <code class="literal">OUT</code>,
      <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>. Sans précision, la valeur
      par défaut est
      <code class="literal">IN</code>. <code class="command">DROP FUNCTION</code> ne s'intéresse pas
      aux arguments <code class="literal">OUT</code> car seuls ceux
      en entrée déterminent l'identité de la fonction.
      Il est ainsi suffisant de lister les arguments <code class="literal">IN</code>,
      <code class="literal">INOUT</code> et <code class="literal">VARIADIC</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nomarg</code></em></span></dt><dd><p>
      Le nom d'un argument.
      <code class="command">DROP FUNCTION</code> ne tient pas compte des noms
      des arguments car seuls les types de données sont nécessaires
      pour déterminer l'identité de la fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>typearg</code></em></span></dt><dd><p>
      Le(s) type(s) de données des arguments de la fonction (éventuellement
      qualifié(s) du nom du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la fonction (opérateurs ou triggers)
      sont automatiquement supprimés, ainsi que tous les objets dépendants de
      ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La fonction n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPFUNCTION-EXAMPLES" }

<div class="pgContent"><p>
   Supprimer la fonction de calcul d'une racine carrée :

   </p><pre class="programlisting">DROP FUNCTION sqrt(integer);
   </pre><p>
  </p><p>
   Supprimer plusieurs fonctions en une commande :
   </p><pre class="programlisting">
DROP FUNCTION sqrt(integer), sqrt(bigint);
   </pre><p>
   Si le nom de fonction est unique dans son schéma, il peut être utilisé sans
   liste d'argument :
   </p><pre class="programlisting">
DROP FUNCTION update_employee_salaries;
   </pre><p>
   Veuillez noter que c'est différent de :
   </p><pre class="programlisting">
DROP FUNCTION update_employee_salaries();
   </pre><p>
   Qui se réfère à une fonction avec zéro argument, alors que la première
   variante peut se référer à une fonction ayant n'importe quel nombre
   d'arguments, y compris zéro, du moment que le nom est unique.
  </p></div>

## Compatibilité { id="SQL-DROPFUNCTION-COMPATIBILITY" }

<div class="pgContent"><p>
   Cette commande est conforme avec le standard SQL, avec ces extensions
   <span class="productname">PostgreSQL</span> :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Le standard n'autorise qu'une seule fonction à être supprimée par
      commande.
     </p></li><li class="listitem"><p>L'option <code class="literal">IF EXISTS</code></p></li><li class="listitem"><p>La possibilité de spécifier les modes et noms d'argument.</p></li></ul></div><p>
  </p></div>

## Voir aussi { id="id-1.9.3.114.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a></span></div>
