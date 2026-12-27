---
title: "ALTER LANGUAGE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER LANGUAGE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterlanguage.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterlanguage.html">16</a> / <a href="../15/sql-alterlanguage.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterindex.html" title="ALTER INDEX">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterlargeobject.html" title="ALTER LARGE OBJECT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER INDEX </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER LARGE OBJECT</td></tr></table></div><a id="SQL-ALTERLANGUAGE"></a><div class="titlepage"></div><a id="id-1.9.3.17.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER LANGUAGE</span>

<div class="pgContent"><p>ALTER LANGUAGE — Modifier la définition d'un langage procédural</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER LANGUAGE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre><pre class="synopsis">ALTER LANGUAGE <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div>

## Description { id="id-1.9.3.17.5" }

<div class="pgContent"><p>
   <code class="command">ALTER LANGUAGE</code> modifie la définition d'un langage.  Les
   seules fonctionnalités disponibles sont le changement de nom et de
   propriétaire du langage. Vous devez être soit un superutilisateur soit le
   propriétaire du langage pour utiliser <code class="command">ALTER LANGUAGE</code>.
  </p></div>

## Paramètres { id="id-1.9.3.17.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du langage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du langage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>new_owner</code></em></span></dt><dd><p>
      Le nouveau propriétaire du langage
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.17.7" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER LANGUAGE</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.17.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a>, <a class="xref" href="sql-droplanguage.html" title="DROP LANGUAGE"><span class="refentrytitle">DROP LANGUAGE</span></a></span></div>
