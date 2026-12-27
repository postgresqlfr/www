---
title: "DROP OWNED"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP OWNED</span><div class="supported-versions">Supported Versions: <a href="../18/sql-drop-owned.html">18</a> / <strong>17</strong> / <a href="../16/sql-drop-owned.html">16</a> / <a href="../15/sql-drop-owned.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropopfamily.html" title="DROP OPERATOR FAMILY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droppolicy.html" title="DROP POLICY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP OPERATOR FAMILY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP POLICY</td></tr></table></div><a id="SQL-DROP-OWNED"></a><div class="titlepage"></div><a id="id-1.9.3.122.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP OWNED</span>

<div class="pgContent"><p>DROP OWNED — Supprimer les objets de la base possédés par un rôle</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP OWNED BY { <em class="replaceable"><code>nom</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.122.5" }

<div class="pgContent"><p>
   <code class="command">DROP OWNED</code> supprime tous les objets de la base qui ont
   pour propriétaire un des rôles spécifiés. Tout droit donné à un des rôles
   sur ces objets ainsi qu'aux objets partagés (bases de données, tablespaces,
   paramètres de configuration) sera aussi supprimé.
  </p></div>

## Paramètres { id="id-1.9.3.122.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un rôle dont les objets seront supprimés et dont les droits
      seront révoqués.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui dépendent des objets affectés,
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer les objets possédés par un rôle si un autre objet de
      la base dépend de ces objets. C'est la valeur par défaut.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.122.7" }

<div class="pgContent"><p>
   <code class="command">DROP OWNED</code> est souvent utilisé pour préparer la suppression
   d'un ou plusieurs rôles. Comme <code class="command">DROP OWNED</code> affecte seulement
   les objets de la base en cours, il est généralement nécessaire d'exécuter
   cette commande dans chaque base contenant des objets appartenant au rôle à
   supprimer.
  </p><p>
   Utiliser l'option <code class="literal">CASCADE</code> pourrait demander la
   suppression d'objets appartenant à d'autres utilisateurs.
  </p><p>
   La commande <a class="link" href="sql-reassign-owned.html" title="REASSIGN OWNED"><code class="command">REASSIGN OWNED</code></a>
   est une alternative qui
   ré-affecte la propriété de tous les objets de la base possédés par un ou
   plusieurs rôles. Néanmoins, <code class="command">REASSIGN OWNED</code> ne gère pas
   les droits des autre objets.
  </p><p>
   Les bases de données et les tablespaces appartenant au(x) rôle(s) ne seront
   pas supprimés.
  </p><p>
   Voir <a class="xref" href="role-removal.html" title="21.4. Supprimer des rôles">Section 21.4</a> pour plus d'informations.
  </p></div>

## Compatibilité { id="id-1.9.3.122.8" }

<div class="pgContent"><p>
   La commande <code class="command">DROP OWNED</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.122.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-reassign-owned.html" title="REASSIGN OWNED"><span class="refentrytitle">REASSIGN OWNED</span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a></span></div>
