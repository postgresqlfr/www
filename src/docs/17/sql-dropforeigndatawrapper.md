---
title: "DROP FOREIGN DATA WRAPPER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP FOREIGN DATA WRAPPER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropforeigndatawrapper.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropforeigndatawrapper.html">16</a> / <a href="../15/sql-dropforeigndatawrapper.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropextension.html" title="DROP EXTENSION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropforeigntable.html" title="DROP FOREIGN TABLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP EXTENSION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP FOREIGN TABLE</td></tr></table></div><a id="SQL-DROPFOREIGNDATAWRAPPER"></a><div class="titlepage"></div><a id="id-1.9.3.112.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP FOREIGN DATA WRAPPER</span>

<div class="pgContent"><p>DROP FOREIGN DATA WRAPPER — Supprimer un wrapper de données distantes</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP FOREIGN DATA WRAPPER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.112.5" }

<div class="pgContent"><p>
   <code class="command">DROP FOREIGN DATA WRAPPER</code> supprime un wrapper de données
   distantes existant.
   Pour exécuter cette commande, l'utilisateur courant doit être le
   propriétaire du wrapper de données distantes.
  </p></div>

## Paramètres { id="id-1.9.3.112.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si le wrapper de données distantes
      n'existe pas. Un avertissement est émis dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un wrapper de données distantes existant.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant du wrapper de données
      distantes (tels que les serveurs), ainsi que tous les objets dépendants
      de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer le wrapper de données distantes si un objet dépend
      de celui-ci. C'est le cas par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.112.7" }

<div class="pgContent"><p>
   Supprimer le wrapper de données distantes <code class="literal">dbi</code> :
   </p><pre class="programlisting">
DROP FOREIGN DATA WRAPPER dbi;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.112.8" }

<div class="pgContent"><p>
   <code class="command">DROP FOREIGN DATA WRAPPER</code> est conforme à la norme ISO/IEC
   9075-9 (SQL/MED). La clause <code class="literal">IF EXISTS</code> est une extension
   <span class="productname">PostgreSQL</span> .
  </p></div>

## Voir aussi { id="id-1.9.3.112.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER"><span class="refentrytitle">ALTER FOREIGN DATA WRAPPER</span></a></span></div>
