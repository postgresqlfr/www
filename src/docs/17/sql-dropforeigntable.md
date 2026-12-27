---
title: "DROP FOREIGN TABLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP FOREIGN TABLE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropforeigntable.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropforeigntable.html">16</a> / <a href="../15/sql-dropforeigntable.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropfunction.html" title="DROP FUNCTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP FOREIGN DATA WRAPPER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP FUNCTION</td></tr></table></div><a id="SQL-DROPFOREIGNTABLE"></a><div class="titlepage"></div><a id="id-1.9.3.113.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP FOREIGN TABLE</span>

<div class="pgContent"><p>DROP FOREIGN TABLE — Supprime une table distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP FOREIGN TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.113.5" }

<div class="pgContent"><p>
   <code class="command">DROP FOREIGN TABLE</code> supprime une table distante.
  </p><p>
   Vous devez être propriétaire de la table distante pour utiliser <code class="command">DROP FOREIGN TABLE</code>.
  </p></div>

## Paramètres { id="id-1.9.3.113.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Permet de ne pas retourner d'erreur si la table distante n'existe pas. Une simple notice est alors rapportée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la table distante à supprimer.
      Il est aussi possible de spécifier le schéma qui contient cette table.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui dépendent de cette table
      distante (comme les vues par exemple), ainsi que tous les objets
      dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Permet de spécifier que la table distante ne sera pas supprimée si des objets
      en dépendent. Il s'agit du comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.113.7" }

<div class="pgContent"><p>
   Pour supprimer deux tables distantes, <code class="literal">films</code> et
   <code class="literal">distributeurs</code>:
   </p><pre class="programlisting">
DROP FOREIGN TABLE films, distributeurs;
   </pre><p>
   Cette commande va échouer s'il existe des objets qui dépendent de <code class="literal">films</code>
   ou <code class="literal">distributeurs</code>. Par exemple, si des contraintes sont liées à des
   colonnes de <code class="literal">films</code>. Dans ce cas de figure, ajoutez l'option
   cascade <code class="literal">CASCADE</code> pour forcer la suppression de ces objets.
  </p></div>

## Compatibilité { id="id-1.9.3.113.8" }

<div class="pgContent"><p>
   Cette commande est conforme avec le standard ISO/IEC 9075-9 (SQL/MED),
   aux exceptions prêtes que ce standard n'accepte la suppression que d'une
   table distante par commande, et de l'option <code class="literal">IF EXISTS</code>,
   qui est une spécificité de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.113.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE"><span class="refentrytitle">ALTER FOREIGN TABLE</span></a>, <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a></span></div>
