---
title: "DESCRIBE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DESCRIBE</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-describe.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-describe.html">16</a> / <a href="../15/ecpg-sql-describe.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-declare-statement.html" title="DECLARE STATEMENT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-disconnect.html" title="DISCONNECT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DECLARE STATEMENT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DISCONNECT</td></tr></table></div><a id="ECPG-SQL-DESCRIBE"></a><div class="titlepage"></div></div>

## DESCRIBE

<div class="pgContent"><p>DESCRIBE — obtient des informations à propos d'une requête préparée ou d'un jeu de résultat</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DESCRIBE [ OUTPUT ] <em class="replaceable"><code>nom_prepare</code></em> USING [ SQL ] DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em>
DESCRIBE [ OUTPUT ] <em class="replaceable"><code>nom_prepare</code></em> INTO [ SQL ] DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em>
DESCRIBE [ OUTPUT ] <em class="replaceable"><code>nom_prepare</code></em> INTO <em class="replaceable"><code>nom_sqlda</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.8.3" }

<div class="pgContent"><p>
    <code class="command">DESCRIBE</code> récupère des informations sur les
    métadonnées à propos des colonnes de résultat contenues dans
    une requête préparée, sans déclencher la récupération d'un
    enregistrement.
   </p></div>

## Paramètres { id="id-1.7.5.20.8.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DESCRIBE-PREPARED-NAME"><span class="term"><em class="replaceable"><code>nom_prepare</code></em></span> <a href="#ECPG-SQL-DESCRIBE-PREPARED-NAME" class="id_link">#</a></dt><dd><p>
       Le nom d'une requête préparée. Cela peut être un identifiant
       SQL ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-DESCRIBE-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>nom_descripteur</code></em></span> <a href="#ECPG-SQL-DESCRIBE-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Un nom de descripteur. Il est sensible à la casse. Cela peut
       être un identifiant SQL ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-DESCRIBE-SQLDA-NAME"><span class="term"><em class="replaceable"><code>nom_sqlda</code></em></span> <a href="#ECPG-SQL-DESCRIBE-SQLDA-NAME" class="id_link">#</a></dt><dd><p>
       Le nom d'une variable SQLDA.
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.8.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL ALLOCATE DESCRIPTOR mydesc;
EXEC SQL PREPARE stmt1 FROM :sql_stmt;
EXEC SQL DESCRIBE stmt1 INTO SQL DESCRIPTOR mydesc;
EXEC SQL GET DESCRIPTOR mydesc VALUE 1 :charvar = NAME;
EXEC SQL DEALLOCATE DESCRIPTOR mydesc;
   </pre></div>

## Compatibilité { id="id-1.7.5.20.8.6" }

<div class="pgContent"><p>
    <code class="command">DESCRIBE</code> est spécifié dans le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.8.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR">ALLOCATE DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">GET DESCRIPTOR</a></span></div>
