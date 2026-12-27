---
title: "ALTER TEXT SEARCH PARSER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TEXT SEARCH PARSER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertsparser.html">18</a> / <a href="../17/sql-altertsparser.html">17</a> / <a href="../16/sql-altertsparser.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertstemplate.html" title="ALTER TEXT SEARCH TEMPLATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TEXT SEARCH DICTIONARY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TEXT SEARCH TEMPLATE</td></tr></table></div><a id="SQL-ALTERTSPARSER"></a><div class="titlepage"></div><a id="id-1.9.3.39.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TEXT SEARCH PARSER</span>

<div class="pgContent"><p>ALTER TEXT SEARCH PARSER — modifier la définition d'un analyseur de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER TEXT SEARCH PARSER <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TEXT SEARCH PARSER <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.39.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TEXT SEARCH PARSER</code> modifie la définition d'un
   analyseur de recherche plein texte. Actuellement, la seule fonctionnalité
   supportée est la modification du nom de l'analyseur.
  </p><p>
   Vous devez être superutilisateur pour utiliser <code class="command">ALTER TEXT SEARCH
   PARSER</code>.
  </p></div>

## Paramètres { id="id-1.9.3.39.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'analyseur de recherche plein texte (pouvant être qualifié du
      schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de l'analyseur de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de l'analyseur de recherche plein texte.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.39.7" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER TEXT SEARCH PARSER</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.39.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtsparser.html" title="CREATE TEXT SEARCH PARSER"><span class="refentrytitle">CREATE TEXT SEARCH PARSER</span></a>, <a class="xref" href="sql-droptsparser.html" title="DROP TEXT SEARCH PARSER"><span class="refentrytitle">DROP TEXT SEARCH PARSER</span></a></span></div>
