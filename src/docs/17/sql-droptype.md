---
title: "DROP TYPE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TYPE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptype.html">18</a> / <strong>17</strong> / <a href="../16/sql-droptype.html">16</a> / <a href="../15/sql-droptype.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptrigger.html" title="DROP TRIGGER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropuser.html" title="DROP USER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TRIGGER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP USER</td></tr></table></div><a id="SQL-DROPTYPE"></a><div class="titlepage"></div><a id="id-1.9.3.142.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TYPE</span>

<div class="pgContent"><p>DROP TYPE — Supprimer un type de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP TYPE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.142.5" }

<div class="pgContent"><p>
   <code class="command">DROP TYPE</code> supprime un type de données utilisateur.
   Seul son propriétaire peut le supprimer.
  </p></div>

## Paramètres { id="id-1.9.3.142.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du type de données (éventuellement qualifié du nom de schéma) à
      supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent du type (colonnes de table, fonctions, opérateurs...)
      sont automatiquement supprimés, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Le type n'est pas supprimé si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPTYPE-EXAMPLES" }

<div class="pgContent"><p>
   Supprimer le type de données <code class="type">boite</code> :
   </p><pre class="programlisting">DROP TYPE boite;
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-DROPTYPE-COMPATIBILITY" }

<div class="pgContent"><p>
   Cette commande est similaire à celle du standard SQL en dehors
   de l'option <code class="literal">IF EXISTS</code> qui est une extension
   <span class="productname">PostgreSQL</span>.
   La majorité de la commande <code class="command">CREATE TYPE</code> et les mécanismes
   d'extension de type de données de <span class="productname">PostgreSQL</span>
   diffèrent du standard.
  </p></div>

## Voir aussi { id="SQL-DROPTYPE-SEE-ALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertype.html" title="ALTER TYPE"><span class="refentrytitle">ALTER TYPE</span></a>, <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a></span></div>
