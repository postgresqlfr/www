---
title: "DROP ACCESS METHOD"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP ACCESS METHOD</span><div class="supported-versions">Supported Versions: <a href="../18/sql-drop-access-method.html">18</a> / <a href="../17/sql-drop-access-method.html">17</a> / <a href="../16/sql-drop-access-method.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-do.html" title="DO">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropaggregate.html" title="DROP AGGREGATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DO </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP AGGREGATE</td></tr></table></div><a id="SQL-DROP-ACCESS-METHOD"></a><div class="titlepage"></div><a id="id-1.9.3.103.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP ACCESS METHOD</span>

<div class="pgContent"><p>DROP ACCESS METHOD — Supprimer une méthode d'accès</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP ACCESS METHOD [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.103.5" }

<div class="pgContent"><p>
   <code class="command">DROP ACCESS METHOD</code> supprime une méthode d'accès
   existante. Les superutilisateurs sont les seuls à pouvoir supprimer une
   méthode d'accès.
  </p></div>

## Paramètres { id="id-1.9.3.103.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Dans le cas où la méthode d'accès n'existe pas, ce paramètre indique de
      renvoyer un message plutôt qu'une erreur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom de la méthode d'accès à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprimer automatiquement les objets qui dépendent de la méthode d'accès
      (tels que classes d'opérateurs, familles d'opérateurs, index), ainsi que
      tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Empêche la suppression de la méthode d'accès s'il existe des objets qui
      en dépendent. C'est le comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.103.7" }

<div class="pgContent"><p>
   Supprimer la méthode d'accès <code class="literal">heptree</code> :
   </p><pre class="programlisting">
DROP ACCESS METHOD heptree;
   </pre></div>

## Compatibilité { id="id-1.9.3.103.8" }

<div class="pgContent"><p>
   <code class="command">DROP ACCESS METHOD</code> est une
   extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.103.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-create-access-method.html" title="CREATE ACCESS METHOD"><span class="refentrytitle">CREATE ACCESS METHOD</span></a></span></div>
