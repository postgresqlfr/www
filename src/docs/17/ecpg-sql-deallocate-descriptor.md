---
title: "DEALLOCATE DESCRIPTOR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DEALLOCATE DESCRIPTOR</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-deallocate-descriptor.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-deallocate-descriptor.html">16</a> / <a href="../15/ecpg-sql-deallocate-descriptor.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-connect.html" title="CONNECT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-declare.html" title="DECLARE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CONNECT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DECLARE</td></tr></table></div><a id="ECPG-SQL-DEALLOCATE-DESCRIPTOR"></a><div class="titlepage"></div></div>

## DEALLOCATE DESCRIPTOR

<div class="pgContent"><p>DEALLOCATE DESCRIPTOR — désalloue une zone de descripteur SQL</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DEALLOCATE DESCRIPTOR <em class="replaceable"><code>name</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.5.3" }

<div class="pgContent"><p>
    <code class="command">DEALLOCATE DESCRIPTOR</code> désalloue une zone de
    descripteur SQL nommée.
   </p></div>

## Paramètres { id="id-1.7.5.20.5.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DEALLOCATE-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>name</code></em></span> <a href="#ECPG-SQL-DEALLOCATE-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Le nom du descripteur qui va être désalloué.
       Il est sensible à la casse. Cela peut-être un identifiant SQL
       ou une variable hôte.
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.5.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL DEALLOCATE DESCRIPTOR mydesc;
   </pre></div>

## Compatibilité { id="id-1.7.5.20.5.6" }

<div class="pgContent"><p>
    <code class="command">DEALLOCATE DESCRIPTOR</code> est spécifié dans le
    standard SQL
   </p></div>

## See Also { id="id-1.7.5.20.5.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR">ALLOCATE DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">GET DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-set-descriptor.html" title="SET DESCRIPTOR">SET DESCRIPTOR</a></span></div>
