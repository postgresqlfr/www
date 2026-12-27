---
title: "DROP TABLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TABLE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptable.html">18</a> / <strong>17</strong> / <a href="../16/sql-droptable.html">16</a> / <a href="../15/sql-droptable.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropsubscription.html" title="DROP SUBSCRIPTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptablespace.html" title="DROP TABLESPACE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP SUBSCRIPTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TABLESPACE</td></tr></table></div><a id="SQL-DROPTABLE"></a><div class="titlepage"></div><a id="id-1.9.3.134.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TABLE</span>

<div class="pgContent"><p>DROP TABLE — Supprimer une table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.134.5" }

<div class="pgContent"><p>
   <code class="command">DROP TABLE</code> supprime des tables de la base de données.
   Seuls le propriétaire de la table, le propriétaire du schéma et un
   superutilisateur peuvent détruire une table. <a class="link" href="sql-delete.html" title="DELETE"><code class="command">DELETE</code></a> et <a class="link" href="sql-truncate.html" title="TRUNCATE"><code class="command">TRUNCATE</code></a> sont utilisées
   pour supprimer les lignes d'une table sans détruire la table.
  </p><p>
   <code class="command">DROP TABLE</code> supprime tout index, règle, trigger
   ou contrainte qui existe sur la table cible. Néanmoins, pour supprimer une
   table référencée par une vue ou par une contrainte de clé étrangère d'une
   autre table, <code class="literal">CASCADE</code> doit être ajouté. (<code class="literal">CASCADE</code>
   supprime complètement une vue dépendante mais dans le cas de la clé
   étrangère, il ne supprime que la contrainte, pas l'autre table.)
  </p></div>

## Paramètres { id="id-1.9.3.134.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la table à supprimer (éventuellement qualifié du nom
      du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la table (vues, par exemple) sont
      automatiquement supprimés, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La table n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.134.7" }

<div class="pgContent"><p>
   Supprimer les deux tables <code class="literal">films</code> et
   <code class="literal">distributeurs</code> :

   </p><pre class="programlisting">DROP TABLE films, distributeurs;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.134.8" }

<div class="pgContent"><p>
   Cette commande est conforme au standard SQL. Cependant, le standard
   n'autorise pas la suppression de plusieurs tables en une seule commande.
   De plus, l'option <code class="literal">IF EXISTS</code> est une extension de
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.134.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a>, <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a></span></div>
