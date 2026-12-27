---
title: "DROP GROUP"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP GROUP</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropgroup.html">18</a> / <a href="../17/sql-dropgroup.html">17</a> / <a href="../16/sql-dropgroup.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropfunction.html" title="DROP FUNCTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropindex.html" title="DROP INDEX">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP FUNCTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP INDEX</td></tr></table></div><a id="SQL-DROPGROUP"></a><div class="titlepage"></div><a id="id-1.9.3.115.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP GROUP</span>

<div class="pgContent"><p>DROP GROUP — Supprimer un rôle de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP GROUP [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ... ]
  </pre></div>

## Description { id="id-1.9.3.115.5" }

<div class="pgContent"><p>
   <code class="command">DROP GROUP</code> est désormais un alias de
   <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a>.
  </p></div>

## Compatibilité { id="id-1.9.3.115.6" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP GROUP</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.115.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a></span></div>
