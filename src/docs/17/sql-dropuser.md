---
title: "DROP USER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP USER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropuser.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropuser.html">16</a> / <a href="../15/sql-dropuser.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptype.html" title="DROP TYPE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropusermapping.html" title="DROP USER MAPPING">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TYPE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP USER MAPPING</td></tr></table></div><a id="SQL-DROPUSER"></a><div class="titlepage"></div><a id="id-1.9.3.143.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP USER</span>

<div class="pgContent"><p>DROP USER — Supprimer un rôle de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP USER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...]
  </pre></div>

## Description { id="id-1.9.3.143.5" }

<div class="pgContent"><p>
   <code class="command">DROP USER</code> est une autre façon de faire un
   <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a>.
  </p></div>

## Compatibilité { id="id-1.9.3.143.6" }

<div class="pgContent"><p>
   L'instruction <code class="command">DROP USER</code> est une extension
   <span class="productname">PostgreSQL</span>. Le standard SQL laisse la
   définition des utilisateurs à l'implantation.
  </p></div>

## Voir aussi { id="id-1.9.3.143.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a></span></div>
