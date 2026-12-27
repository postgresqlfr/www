---
title: "ALLOCATE DESCRIPTOR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">ALLOCATE DESCRIPTOR</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-allocate-descriptor.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-allocate-descriptor.html">16</a> / <a href="../15/ecpg-sql-allocate-descriptor.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-connect.html" title="CONNECT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.14. Commandes SQL Embarquées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> CONNECT</td></tr></table></div><a id="ECPG-SQL-ALLOCATE-DESCRIPTOR"></a><div class="titlepage"></div></div>

## ALLOCATE DESCRIPTOR

<div class="pgContent"><p>ALLOCATE DESCRIPTOR — alloue une zone de descripteur SQL</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALLOCATE DESCRIPTOR <em class="replaceable"><code>name</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.3.3" }

<div class="pgContent"><p>
    <code class="command">ALLOCATE DESCRIPTOR</code> alloue une nouvelle zone de descripteur
    SQL nommée, qui pourra être utilisée pour échanger des données entre le
    serveur PostgreSQL et le programme hôte.
   </p><p>
    Les zones de descripteur devraient être libérées après utilisation
    avec la commande <code class="command">DEALLOCATE DESCRIPTOR</code>.
   </p></div>

## Paramètres { id="id-1.7.5.20.3.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-ALLOCATE-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>name</code></em></span> <a href="#ECPG-SQL-ALLOCATE-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Un nom de descripeur SQL, sensible à la casse. Il peut être un
       identifiant SQL ou une variable hôte.
      </p></dd></dl></div></div>

## Exemple { id="id-1.7.5.20.3.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL ALLOCATE DESCRIPTOR mydesc;
   </pre></div>

## Compatibilité { id="id-1.7.5.20.3.6" }

<div class="pgContent"><p>
    <code class="command">ALLOCATE DESCRIPTOR</code> est spécifié par
    le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.3.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-deallocate-descriptor.html" title="DEALLOCATE DESCRIPTOR">DEALLOCATE DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">GET DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-set-descriptor.html" title="SET DESCRIPTOR">SET DESCRIPTOR</a></span></div>
