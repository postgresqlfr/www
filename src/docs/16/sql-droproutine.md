---
title: "DROP ROUTINE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP ROUTINE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droproutine.html">18</a> / <a href="../17/sql-droproutine.html">17</a> / <strong>16</strong> / <a href="../15/sql-droproutine.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droprole.html" title="DROP ROLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droprule.html" title="DROP RULE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP ROLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP RULE</td></tr></table></div><a id="SQL-DROPROUTINE"></a><div class="titlepage"></div><a id="id-1.9.3.127.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP ROUTINE</span>

<div class="pgContent"><p>DROP ROUTINE — Supprimer une routine</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP ROUTINE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.127.5" }

<div class="pgContent"><p>
   <code class="command">DROP ROUTINE</code> supprime la définition d'une routine
   existante ou de plusieurs. Le terme <span class="quote">« <span class="quote">routine</span> »</span> inclut les
   fonctions d'agrégat, les fonctions normales et les
   procédures. Voir <a class="xref" href="sql-dropaggregate.html" title="DROP AGGREGATE"><span class="refentrytitle">DROP AGGREGATE</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a>, et <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a> pour
   la description des paramètres, plus d'exemples, et de détails.
  </p></div>

## Notes { id="SQL-DROPROUTINE-NOTES" }

<div class="pgContent"><p>
   Les règles de recherche utilisées par <code class="command">DROP ROUTINE</code> sont
   fondamentalement les mêmes que pour <code class="command">DROP
   PROCEDURE</code> ; en particulier, <code class="command">DROP ROUTINE</code>
   considère lui-aussi une liste d'arguments qui n'a pas de marqueurs
   <em class="replaceable"><code>argmode</code></em> comme utilisant
   probablement la définition du standard SQL pour laquelle des arguments
   <code class="literal">OUT</code> sont inclus dans la liste.
   (<code class="command">DROP AGGREGATE</code> et <code class="command">DROP FUNCTION</code> ne
   le fait pas.)
  </p><p>
   Dans certains cas où le même nom est partagé par des routines de type
   différent, il est possible que <code class="command">DROP ROUTINE</code> échoue avec
   une erreur d'ambiguïté quand une commande plus spécifique
   (<code class="command">DROP FUNCTION</code>, etc.) fonctionnerait. Indiquer
   précisément la liste des types d'arguments peut aussi résoudre de tels
   problèmes.
  </p><p>
   Ces règles de recherche sont aussi utilisées par d'autres commandes qui
   agissent sur les routines existantes, telles que <code class="command">ALTER
   ROUTINE</code> et <code class="command">COMMENT ON ROUTINE</code>.
  </p></div>

## Exemples { id="SQL-DROPROUTINE-EXAMPLES" }

<div class="pgContent"><p>
   Pour supprimer la routine <code class="literal">foo</code> pour le type
   <code class="type">integer</code> :
   </p><pre class="programlisting">
DROP ROUTINE foo(integer);
   </pre><p>
   Cette commande fonctionnera indépendamment du type de
   <code class="literal">foo</code> (fonction d'agrégat, fonction, procédure).
  </p></div>

## Compatibilité { id="SQL-DROPROUTINE-COMPATIBILITY" }

<div class="pgContent"><p>
   Cette commande se conforme au standard SQL, avec ces extensions
   <span class="productname">PostgreSQL</span> :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>Le standard autorise aussi la suppression d'une routine par commande.</p></li><li class="listitem"><p>L'option <code class="literal">IF EXISTS</code> est une extension.</p></li><li class="listitem"><p>La possibilité de spécifier les modes et noms des arguments est une
     extension, et les règles de recherche diffèrent quand les modes sont
     indiqués.</p></li><li class="listitem"><p>Les fonctions d'agrégat définies par les utilisateurs sont une
     extension.</p></li></ul></div><p>
  </p></div>

## Voir aussi { id="id-1.9.3.127.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-dropaggregate.html" title="DROP AGGREGATE"><span class="refentrytitle">DROP AGGREGATE</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a>, <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a>, <a class="xref" href="sql-alterroutine.html" title="ALTER ROUTINE"><span class="refentrytitle">ALTER ROUTINE</span></a></span><p>
   Notez qu'il n'existe pas de commande <code class="literal">CREATE ROUTINE</code>.
  </p></div>
