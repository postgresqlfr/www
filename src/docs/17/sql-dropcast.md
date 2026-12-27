---
title: "DROP CAST"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP CAST</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropcast.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropcast.html">16</a> / <a href="../15/sql-dropcast.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropaggregate.html" title="DROP AGGREGATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropcollation.html" title="DROP COLLATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP AGGREGATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP COLLATION</td></tr></table></div><a id="SQL-DROPCAST"></a><div class="titlepage"></div><a id="id-1.9.3.105.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP CAST</span>

<div class="pgContent"><p>DROP CAST — Supprimer un transtypage</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP CAST [ IF EXISTS ] (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>) [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="SQL-DROPCAST-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">DROP CAST</code> supprime un transtypage (conversion
   entre deux types de données) précédemment défini.
  </p><p>
   Seul le propriétaire du type de données source ou cible peut supprimer un transtypage.
   Les mêmes droits sont requis que pour la création d'un transtypage.
  </p></div>

## Paramètres { id="id-1.9.3.105.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_source</code></em></span></dt><dd><p>
      Le nom du type de données source du transtypage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_cible</code></em></span></dt><dd><p>
      Le nom du type de données cible du transtypage.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont pas d'effet car il n'y aucune dépendance
      dans les transtypages.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPCAST-EXAMPLES" }

<div class="pgContent"><p>
   Supprimer le transtypage du type <code class="type">text</code> en type
   <code class="type">int</code> :
   </p><pre class="programlisting">DROP CAST (text AS int);
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-DROPCAST-COMPAT" }

<div class="pgContent"><p>
   La commande <code class="command">DROP CAST</code> est conforme au standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.105.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createcast.html" title="CREATE CAST"><span class="refentrytitle">CREATE CAST</span></a></span></div>
