---
title: "SET AUTOCOMMIT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">SET AUTOCOMMIT</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-set-autocommit.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-set-autocommit.html">16</a> / <a href="../15/ecpg-sql-set-autocommit.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-prepare.html" title="PREPARE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-set-connection.html" title="SET CONNECTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">PREPARE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SET CONNECTION</td></tr></table></div><a id="ECPG-SQL-SET-AUTOCOMMIT"></a><div class="titlepage"></div></div>

## SET AUTOCOMMIT

<div class="pgContent"><p>SET AUTOCOMMIT — configure le comportement de l'autocommit pour la session en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
SET AUTOCOMMIT { = | TO } { ON | OFF }
   </pre></div>

## Description { id="id-1.7.5.20.14.3" }

<div class="pgContent"><p>
    <code class="command">SET AUTOCOMMIT</code> configure le comportement de l'autocommit
    pour la session en cours de la base de données. Par défaut, les programmes
    SQL embarqués ne sont <span class="emphasis"><em>pas</em></span> en mode autocommit, donc
    <code class="command">COMMIT</code> doit être exécuté explicitement quand il est
    voulu. Cette commande modifie le mode autocommit pour la session, où
    chaque requête individuelle est validée implicitement.
   </p></div>

## Compatibilité { id="id-1.7.5.20.14.4" }

<div class="pgContent"><p>
    <code class="command">SET AUTOCOMMIT</code> est une extension de PostgreSQL ECPG.
   </p></div>
