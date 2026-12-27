---
title: "DROP CONVERSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP CONVERSION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropconversion.html">18</a> / <a href="../17/sql-dropconversion.html">17</a> / <a href="../16/sql-dropconversion.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropcollation.html" title="DROP COLLATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropdatabase.html" title="DROP DATABASE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP COLLATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP DATABASE</td></tr></table></div><a id="SQL-DROPCONVERSION"></a><div class="titlepage"></div><a id="id-1.9.3.107.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP CONVERSION</span>

<div class="pgContent"><p>DROP CONVERSION — Supprimer une conversion</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP CONVERSION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="SQL-DROPCONVERSION-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">DROP CONVERSION</code> supprime une conversion précédemment
   définie. Seul son propriétaire peut supprimer une conversion.
  </p></div>

## Paramètres { id="id-1.9.3.107.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la conversion (éventuellement qualifié du nom de schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont pas d'effet car il n'existe pas de dépendances sur
      les conversions.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPCONVERSION-EXAMPLES" }

<div class="pgContent"><p>
   Supprimer la conversion nommée <code class="literal">mon_nom</code> :
   </p><pre class="programlisting">DROP CONVERSION mon_nom;
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-DROPCONVERSION-COMPAT" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP CONVERSION</code> dans le
   standard SQL. Par contre, une instruction <code class="command">DROP
    TRANSLATION</code> est disponible. Elle va de paire avec l'instruction
   <code class="command">CREATE TRANSLATION</code> qui est similaire à l'instruction
   <code class="command">CREATE CONVERSION</code> de PostgreSQL.
  </p></div>

## Voir aussi { id="id-1.9.3.107.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterconversion.html" title="ALTER CONVERSION"><span class="refentrytitle">ALTER CONVERSION</span></a>, <a class="xref" href="sql-createconversion.html" title="CREATE CONVERSION"><span class="refentrytitle">CREATE CONVERSION</span></a></span></div>
