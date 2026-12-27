---
title: "DROP VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropview.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropview.html">16</a> / <a href="../15/sql-dropview.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropusermapping.html" title="DROP USER MAPPING">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-end.html" title="END">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP USER MAPPING </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> END</td></tr></table></div><a id="SQL-DROPVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.145.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP VIEW</span>

<div class="pgContent"><p>DROP VIEW — Supprimer une vue</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.145.5" }

<div class="pgContent"><p>
   <code class="command">DROP VIEW</code> supprime une vue existante. Seul le propriétaire de la vue
   peut exécuter cette commande.
  </p></div>

## Paramètres { id="id-1.9.3.145.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la vue (éventuellement qualifié du nom de schéma) à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la vue (d'autres vues, par exemple) sont
      automatiquement supprimés, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La vue n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.145.7" }

<div class="pgContent"><p>
   Supprimer la vue <code class="literal">genre</code> :
   </p><pre class="programlisting">DROP VIEW genre;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.145.8" }

<div class="pgContent"><p>
   Cette commande est conforme au standard SQL. Cependant, le standard n'autorise
   pas la suppression de plusieurs vues en une seule commande. De plus,
   l'option <code class="literal">IF EXISTS</code> est une extension de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.145.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterview.html" title="ALTER VIEW"><span class="refentrytitle">ALTER VIEW</span></a>, <a class="xref" href="sql-createview.html" title="CREATE VIEW"><span class="refentrytitle">CREATE VIEW</span></a></span></div>
