---
title: "VAR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">VAR</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-var.html">18</a> / <a href="../17/ecpg-sql-var.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-sql-var.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-type.html" title="TYPE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-whenever.html" title="WHENEVER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">TYPE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> WHENEVER</td></tr></table></div><a id="ECPG-SQL-VAR"></a><div class="titlepage"></div></div>

## VAR

<div class="pgContent"><p>VAR — définit une variable</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
VAR <em class="replaceable"><code>nomvar</code></em> IS <em class="replaceable"><code>ctype</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.18.3" }

<div class="pgContent"><p>
    La commande <code class="command">VAR</code> assigne un nouveau type de données C
    à une variable hôte. La variable hôte doit être précédemment déclarée
    dans une section de déclaration.
   </p></div>

## Paramètres { id="id-1.7.5.20.18.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-VAR-VARNAME"><span class="term"><em class="replaceable"><code>nomvar</code></em></span> <a href="#ECPG-SQL-VAR-VARNAME" class="id_link">#</a></dt><dd><p>
       Un nom de variable C.
      </p></dd><dt id="ECPG-SQL-VAR-CTYPE"><span class="term"><em class="replaceable"><code>ctype</code></em></span> <a href="#ECPG-SQL-VAR-CTYPE" class="id_link">#</a></dt><dd><p>
       Une spécification de type C.
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.18.5" }

<div class="pgContent"><pre class="programlisting">
Exec sql begin declare section;
short a;
exec sql end declare section;
EXEC SQL VAR a IS int;
   </pre></div>

## Compatibilité { id="id-1.7.5.20.18.6" }

<div class="pgContent"><p>
    La commande <code class="command">VAR</code> est une extension PostgreSQL.
   </p></div>
