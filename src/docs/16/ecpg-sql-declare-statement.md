---
title: "DECLARE STATEMENT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DECLARE STATEMENT</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-declare-statement.html">18</a> / <a href="../17/ecpg-sql-declare-statement.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-sql-declare-statement.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-declare.html" title="DECLARE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-describe.html" title="DESCRIBE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DECLARE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DESCRIBE</td></tr></table></div><a id="ECPG-SQL-DECLARE-STATEMENT"></a><div class="titlepage"></div></div>

## DECLARE STATEMENT

<div class="pgContent"><p>DECLARE STATEMENT — declare un identifiant d'ordre SQL</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
EXEC SQL [ AT <em class="replaceable"><code>connection_name</code></em> ] DECLARE <em class="replaceable"><code>statement_name</code></em> STATEMENT
</pre></div>

## Description { id="id-1.7.5.20.7.3" }

<div class="pgContent"><p>
     <code class="command">DECLARE STATEMENT</code> déclare un identifiant d'ordre SQL.
     L'identifiant d'ordre SQL peut être associé avec une connexion.
     Quand l'identifiant est utilisé pour des commandes SQL dynamiques, les commandes
     sont exécutées en utilisant la connexion associée.
     L'espace de nommage de la déclaration est une unité précompilée, et de
     multiples déclaration au même identifiant d'ordre SQL n'est pas permis.
     Notez que si le précompilateur s'exécute en mode compatible Informix et
     qu'un ordre SQL est déclaré, alors "database" ne peut être utilisée
     comme nom de curseur.
    </p></div>

## Paramètres { id="id-1.7.5.20.7.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DECLARE-STATEMENT-CONNECTION-NAME"><span class="term"><em class="replaceable"><code>connection_name</code></em></span> <a href="#ECPG-SQL-DECLARE-STATEMENT-CONNECTION-NAME" class="id_link">#</a></dt><dd><p>
        Un nom de connexion à une base de données établie par la commande <code class="command">CONNECT</code>.
       </p><p>
        La clause AT peut être omise, mais de telles commandes n'ont pas de significations.
       </p></dd></dl></div><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DECLARE-STATEMENT-STATEMENT-NAME"><span class="term"><em class="replaceable"><code>statement_name</code></em></span> <a href="#ECPG-SQL-DECLARE-STATEMENT-STATEMENT-NAME" class="id_link">#</a></dt><dd><p>
        Le nom de l'identifiant d'ordre SQL, soit un identifiant SQL ou une variable hôte.
       </p></dd></dl></div></div>

## Notes { id="id-1.7.5.20.7.5" }

<div class="pgContent"><p>
     L'association n'est valide que si la déclaration est physiquement placée en haut de la commande dynamique.
    </p></div>

## Exemples { id="id-1.7.5.20.7.6" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL CONNECT TO postgres AS con1;
EXEC SQL AT con1 DECLARE sql_stmt STATEMENT;
EXEC SQL DECLARE cursor_name CURSOR FOR sql_stmt;
EXEC SQL PREPARE sql_stmt FROM :dyn_string;
EXEC SQL OPEN cursor_name;
EXEC SQL FETCH cursor_name INTO :column1;
EXEC SQL CLOSE cursor_name;
</pre></div>

## Compatibilité { id="id-1.7.5.20.7.7" }

<div class="pgContent"><p>
     <code class="command">DECLARE STATEMENT</code> est une extension du standard SQL,
     mais peut être utilisé avec d'autres moteurs de bases de données.
    </p></div>

## Voir aussi { id="id-1.7.5.20.7.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-connect.html" title="CONNECT">CONNECT</a>, <a class="xref" href="ecpg-sql-declare.html" title="DECLARE">DECLARE</a>, <a class="xref" href="ecpg-sql-open.html" title="OPEN">OPEN</a></span></div>
