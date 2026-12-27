---
title: "PREPARE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">PREPARE</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-prepare.html">18</a> / <a href="../17/ecpg-sql-prepare.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-sql-prepare.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-open.html" title="OPEN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-set-autocommit.html" title="SET AUTOCOMMIT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">OPEN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SET AUTOCOMMIT</td></tr></table></div><a id="ECPG-SQL-PREPARE"></a><div class="titlepage"></div></div>

## PREPARE

<div class="pgContent"><p>PREPARE — prépare un ordre pour son exécution</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
PREPARE <em class="replaceable"><code>nom_préparé</code></em> FROM <em class="replaceable"><code>chaîne</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.13.3" }

<div class="pgContent"><p>
    <code class="command">PREPARE</code> prépare l'exécution d'un ordre
    spécifié dynamiquement sous forme d'une chaîne. C'est différent
    des ordres SQL directs <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a>, qui peuvent
    aussi être utilisés dans des programmes embarqués. La commande
    <a class="xref" href="sql-execute.html" title="EXECUTE"><span class="refentrytitle">EXECUTE</span></a> peut être utilisée pour exécuter
    les deux types de requêtes préparées.
   </p></div>

## Paramètres { id="id-1.7.5.20.13.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-PREPARE-PREPARED-NAME"><span class="term"><em class="replaceable"><code>nom_prepare</code></em></span> <a href="#ECPG-SQL-PREPARE-PREPARED-NAME" class="id_link">#</a></dt><dd><p>
       Un identifiant pour la requête préparée.
      </p></dd><dt id="ECPG-SQL-PREPARE-STRING"><span class="term"><em class="replaceable"><code>chaîne</code></em></span> <a href="#ECPG-SQL-PREPARE-STRING" class="id_link">#</a></dt><dd><p>
       Une chaîne littérale ou une variable hôte contenant un ordre
       SQL préparable, soit SELECT, INSERT, UPDATE ou DELETE.
       Utilisez des points d'interrogation (<code class="literal">?</code>)
       pour les valeurs de paramètres à fournir à l'exécution.
      </p></dd></dl></div></div>

## Notes { id="id-1.7.5.20.13.5" }

<div class="pgContent"><p>
    Dans une utilisation type, la <em class="replaceable"><code>chaîne</code></em> est
    une référence de variable à une chaîne contenant l'ordre SQL dynamiquement
    construit. Le cas d'une chaîne littérale n'est pas très utile ;
    vous pouvez tout autant écrire un ordre SQL direct <code class="command">PREPARE</code>.
   </p><p>
    Si vous utilisez une chaîne littérale, gardez à l'esprit que tout
    guillemet que vous souhaitez inclure dans l'ordre SQL doit être écrit
    avec des caractères d'échappement octal (<code class="literal">\042</code>) et non pas
    les idiomes habituels C <code class="literal">\"</code>. En effet, la chaîne est dans
    une section <code class="literal">EXEC SQL</code>, donc l'analyseur grammatical ECPG
    l'analyse suivant les règles SQL et non pas les règles C. Toute
    barre oblique inverse (<span class="quote">« <span class="quote">backslash</span> »</span>) sera plus tard
    gérée en suivant les règles C ; mais <code class="literal">\"</code> provoque
    une erreur de syntaxe immédiate parce qu'il est vu comme une fin de
    litéral.
   </p></div>

## Exemples { id="id-1.7.5.20.13.6" }

<div class="pgContent"><pre class="programlisting">
char *stmt = "SELECT * FROM test1 WHERE a = ? AND b = ?";

EXEC SQL ALLOCATE DESCRIPTOR outdesc;
EXEC SQL PREPARE foo FROM :stmt;

EXEC SQL EXECUTE foo USING SQL DESCRIPTOR indesc INTO SQL DESCRIPTOR outdesc;
   </pre></div>

## Compatibilité { id="id-1.7.5.20.13.7" }

<div class="pgContent"><p>
    <code class="command">PREPARE</code> est spécifié dans le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.13.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-connect.html" title="CONNECT">CONNECT</a>, <a class="xref" href="ecpg-sql-disconnect.html" title="DISCONNECT">DISCONNECT</a></span></div>
