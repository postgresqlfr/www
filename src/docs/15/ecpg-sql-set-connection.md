---
title: "SET CONNECTION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">SET CONNECTION</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-set-connection.html">18</a> / <a href="../17/ecpg-sql-set-connection.html">17</a> / <a href="../16/ecpg-sql-set-connection.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-set-autocommit.html" title="SET AUTOCOMMIT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-set-descriptor.html" title="SET DESCRIPTOR">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET AUTOCOMMIT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SET DESCRIPTOR</td></tr></table></div><a id="ECPG-SQL-SET-CONNECTION"></a><div class="titlepage"></div></div>

## SET CONNECTION

<div class="pgContent"><p>SET CONNECTION — sélectionne une connexion de base</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
SET CONNECTION [ TO | = ] <em class="replaceable"><code>nom_connexion</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.15.3" }

<div class="pgContent"><p>
    <code class="command">SET CONNECTION</code> configure la connexion à la base de
    données <span class="quote">« <span class="quote">actuelle</span> »</span>, qui est celle que toutes les commandes
    utilisent, sauf en cas de surcharge.
   </p></div>

## Paramètres { id="id-1.7.5.20.15.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_connexion</code></em></span></dt><dd><p>
       Un nom de connexion établi par la commande <code class="command">CONNECT</code>.
      </p></dd><dt><span class="term"><code class="literal">CURRENT</code></span></dt><dd><p>
       Configure la connexion comme la connexion actuelle
       (donc rien n'arrive).
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.15.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL SET CONNECTION TO con2;
EXEC SQL SET CONNECTION = con1;
   </pre></div>

## Compatibility { id="id-1.7.5.20.15.6" }

<div class="pgContent"><p>
    <code class="command">SET CONNECTION</code> est indiqué dans le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.15.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-connect.html" title="CONNECT">CONNECT</a>, <a class="xref" href="ecpg-sql-disconnect.html" title="DISCONNECT">DISCONNECT</a></span></div>
