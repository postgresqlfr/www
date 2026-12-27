---
title: "ALTER ROUTINE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER ROUTINE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterroutine.html">18</a> / <a href="../17/sql-alterroutine.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterroutine.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterrole.html" title="ALTER ROLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterrule.html" title="ALTER RULE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER ROLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER RULE</td></tr></table></div><a id="SQL-ALTERROUTINE"></a><div class="titlepage"></div><a id="id-1.9.3.27.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER ROUTINE</span>

<div class="pgContent"><p>ALTER ROUTINE — Modifier la définition d'une routine</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER ROUTINE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    <em class="replaceable"><code>action</code></em> [ ... ] [ RESTRICT ]
ALTER ROUTINE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER ROUTINE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER ROUTINE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER ROUTINE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>

<span class="phrase">où <em class="replaceable"><code>action</code></em> peut
être :</span>

    IMMUTABLE | STABLE | VOLATILE
    [ NOT ] LEAKPROOF
    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    PARALLEL { UNSAFE | RESTRICTED | SAFE }
    COST <em class="replaceable"><code>cout_exécution</code></em>
    ROWS <em class="replaceable"><code>nb_lignes_résultat</code></em>
    SET <em class="replaceable"><code>paramètre_configuration</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | DEFAULT }
    SET <em class="replaceable"><code>paramètre_configuration</code></em> FROM CURRENT
    RESET <em class="replaceable"><code>paramètre_configuration</code></em>
    RESET ALL
  </pre></div>

## Description { id="id-1.9.3.27.5" }

<div class="pgContent"><p>
   <code class="command">ALTER ROUTINE</code> modifie la définition d'une routine, qui
   peut être une fonction d'agrégat, une fonction normale ou une procédure.
   Voir <a class="xref" href="sql-alteraggregate.html" title="ALTER AGGREGATE"><span class="refentrytitle">ALTER AGGREGATE</span></a>, <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a>, et <a class="xref" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="refentrytitle">ALTER PROCEDURE</span></a> pour
   la description des paramètres, plus d'exemples et plus de détails.
  </p></div>

## Exemples { id="id-1.9.3.27.6" }

<div class="pgContent"><p>
   Pour renommer la routine <code class="literal">foo</code> ayant un argument de type
   <code class="type">integer</code> en <code class="literal">foobar</code> :
   </p><pre class="programlisting">
ALTER ROUTINE foo(integer) RENAME TO foobar;
   </pre><p>
   Cette commande fonctionnera indépendamment du fait que <code class="literal">foo</code>
   soit une fonction d'agrégat, une fonction ou une procédure.
  </p></div>

## Compatibilité { id="id-1.9.3.27.7" }

<div class="pgContent"><p>
   Cette commande est partiellement compatible avec la commande <code class="command">ALTER
   ROUTINE</code> du standard SQL. Voir <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a>
   et <a class="xref" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="refentrytitle">ALTER PROCEDURE</span></a> pour plus de détails. Autoriser les
   noms de routine à se référer à des noms de fonctions d'agrégat est une
   extension de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.27.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alteraggregate.html" title="ALTER AGGREGATE"><span class="refentrytitle">ALTER AGGREGATE</span></a>, <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a>, <a class="xref" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="refentrytitle">ALTER PROCEDURE</span></a>, <a class="xref" href="sql-droproutine.html" title="DROP ROUTINE"><span class="refentrytitle">DROP ROUTINE</span></a></span><p>
   Veuillez noter qu'il n'existe pas de commande <code class="literal">CREATE
   ROUTINE</code>.
  </p></div>
