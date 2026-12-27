---
title: "DROP LANGUAGE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP LANGUAGE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droplanguage.html">18</a> / <strong>17</strong> / <a href="../16/sql-droplanguage.html">16</a> / <a href="../15/sql-droplanguage.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropindex.html" title="DROP INDEX">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP INDEX </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP MATERIALIZED VIEW</td></tr></table></div><a id="SQL-DROPLANGUAGE"></a><div class="titlepage"></div><a id="id-1.9.3.117.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP LANGUAGE</span>

<div class="pgContent"><p>DROP LANGUAGE — Supprimer un langage procédural</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP [ PROCEDURAL ] LANGUAGE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.117.5" }

<div class="pgContent"><p>
   <code class="command">DROP LANGUAGE</code> supprime la définition d'un langage
   procédural enregistré précédemment. Vous devez être un superutilisateur ou
   le propriétaire du langage pour utiliser <code class="command">DROP LANGUAGE</code>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    À partir de <span class="productname">PostgreSQL</span> 9.1, la plupart des
    langages procéduraux sont devenus des <span class="quote">« <span class="quote">extensions</span> »</span> et
    doivent du coup être supprimés avec la commande <a class="link" href="sql-dropextension.html" title="DROP EXTENSION"><code class="command">DROP EXTENSION</code></a>,
    et non pas avec <code class="command">DROP LANGUAGE</code>.
   </p></div></div>

## Paramètres { id="id-1.9.3.117.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si le langage n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du langage procédural à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent du langage (fonctions, par exemple) sont
      automatiquement supprimés, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Le langage n'est pas supprimé si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.117.7" }

<div class="pgContent"><p>
   Supprimer le langage procédural <code class="literal">plexemple</code> :

   </p><pre class="programlisting">DROP LANGUAGE plexemple;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.117.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP LANGUAGE</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.117.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterlanguage.html" title="ALTER LANGUAGE"><span class="refentrytitle">ALTER LANGUAGE</span></a>, <a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a></span></div>
