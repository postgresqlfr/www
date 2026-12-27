---
title: "ALTER TEXT SEARCH TEMPLATE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TEXT SEARCH TEMPLATE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertstemplate.html">18</a> / <a href="../17/sql-altertstemplate.html">17</a> / <strong>16</strong> / <a href="../15/sql-altertstemplate.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertsparser.html" title="ALTER TEXT SEARCH PARSER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertrigger.html" title="ALTER TRIGGER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TEXT SEARCH PARSER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TRIGGER</td></tr></table></div><a id="SQL-ALTERTSTEMPLATE"></a><div class="titlepage"></div><a id="id-1.9.3.40.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TEXT SEARCH TEMPLATE</span>

<div class="pgContent"><p>ALTER TEXT SEARCH TEMPLATE — modifier la définition d'un modèle de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER TEXT SEARCH TEMPLATE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TEXT SEARCH TEMPLATE <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.40.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TEXT SEARCH TEMPLATE</code> modifie la définition d'un
   modèle de recherche plein texte. Actuellement, la seule fonctionnalité
   supportée est la modification du nom du modèle.
  </p><p>
   Vous devez être superutilisateur pour utiliser <code class="command">ALTER TEXT SEARCH
   TEMPLATE</code>.
  </p></div>

## Paramètres { id="id-1.9.3.40.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du modèle de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du modèle de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma du modèle de recherche plein texte.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.40.7" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER TEXT SEARCH TEMPLATE</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.40.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtstemplate.html" title="CREATE TEXT SEARCH TEMPLATE"><span class="refentrytitle">CREATE TEXT SEARCH TEMPLATE</span></a>, <a class="xref" href="sql-droptstemplate.html" title="DROP TEXT SEARCH TEMPLATE"><span class="refentrytitle">DROP TEXT SEARCH TEMPLATE</span></a></span></div>
