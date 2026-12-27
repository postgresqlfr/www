---
title: "DROP PUBLICATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP PUBLICATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droppublication.html">18</a> / <a href="../17/sql-droppublication.html">17</a> / <a href="../16/sql-droppublication.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropprocedure.html" title="DROP PROCEDURE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droprole.html" title="DROP ROLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP PROCEDURE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP ROLE</td></tr></table></div><a id="SQL-DROPPUBLICATION"></a><div class="titlepage"></div><a id="id-1.9.3.125.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP PUBLICATION</span>

<div class="pgContent"><p>DROP PUBLICATION — supprime une: publication</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP PUBLICATION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.125.5" }

<div class="pgContent"><p>
   <code class="command">DROP PUBLICATION</code> supprime une publication existante de la
   base.
  </p><p>
   Une publication ne peut être supprimée que par son propriétaire ou un
   superutilisateur.
  </p></div>

## Paramètres { id="id-1.9.3.125.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne remonte pas d'erreur si la publication n'existe pas.  Une note est
      affichée dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une publication existante.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont aucune effet, puisqu'il n'y a pas de dépendances sur
      les publications.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.125.7" }

<div class="pgContent"><p>
   Supprime une publication :
   </p><pre class="programlisting">
DROP PUBLICATION mypublication;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.125.8" }

<div class="pgContent"><p>
   <code class="command">DROP PUBLICATION</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.125.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>, <a class="xref" href="sql-alterpublication.html" title="ALTER PUBLICATION"><span class="refentrytitle">ALTER PUBLICATION</span></a></span></div>
