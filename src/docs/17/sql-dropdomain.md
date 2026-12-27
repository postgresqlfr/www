---
title: "DROP DOMAIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP DOMAIN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropdomain.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropdomain.html">16</a> / <a href="../15/sql-dropdomain.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropdatabase.html" title="DROP DATABASE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP DATABASE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP EVENT TRIGGER</td></tr></table></div><a id="SQL-DROPDOMAIN"></a><div class="titlepage"></div><a id="id-1.9.3.109.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP DOMAIN</span>

<div class="pgContent"><p>DROP DOMAIN — Supprimer un domaine</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP DOMAIN [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...]  [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.109.5" }

<div class="pgContent"><p>
   <code class="command">DROP DOMAIN</code> supprime un domaine. Seul le propriétaire
   d'un domaine peut le supprimer.
  </p></div>

## Paramètres { id="id-1.9.3.109.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) d'un domaine.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent du domaine (les colonnes de table, par exemple)
      sont automatiquement supprimés, ainsi que tous les objets dépendants de
      ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Le domaine n'est pas supprimé si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPDOMAIN-EXAMPLES" }

<div class="pgContent"><p>
   Supprimer le domaine <code class="type">boite</code> :

   </p><pre class="programlisting">DROP DOMAIN boite;
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-DROPDOMAIN-COMPATIBILITY" }

<div class="pgContent"><p>
   Cette commande est conforme au standard SQL, à l'exception de l'option
   <code class="literal">IF EXISTS</code> qui est une extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-DROPDOMAIN-SEE-ALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="refentrytitle">CREATE DOMAIN</span></a>, <a class="xref" href="sql-alterdomain.html" title="ALTER DOMAIN"><span class="refentrytitle">ALTER DOMAIN</span></a></span></div>
