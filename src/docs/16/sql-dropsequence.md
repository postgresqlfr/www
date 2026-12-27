---
title: "DROP SEQUENCE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP SEQUENCE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropsequence.html">18</a> / <a href="../17/sql-dropsequence.html">17</a> / <strong>16</strong> / <a href="../15/sql-dropsequence.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropschema.html" title="DROP SCHEMA">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropserver.html" title="DROP SERVER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP SCHEMA </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP SERVER</td></tr></table></div><a id="SQL-DROPSEQUENCE"></a><div class="titlepage"></div><a id="id-1.9.3.130.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP SEQUENCE</span>

<div class="pgContent"><p>DROP SEQUENCE — Supprimer une séquence</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP SEQUENCE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.130.5" }

<div class="pgContent"><p>
   <code class="command">DROP SEQUENCE</code> permet de supprimer les générateurs de
   nombres séquentiels. Une séquence peut seulement être supprimée par son
   propriétaire ou par un superutilisateur.
  </p></div>

## Paramètres { id="id-1.9.3.130.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la séquence (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la séquence sont automatiquement supprimés,
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La séquence n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.130.7" }

<div class="pgContent"><p>
   Supprimer la séquence <code class="literal">serie</code> :

   </p><pre class="programlisting">DROP SEQUENCE serie;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.130.8" }

<div class="pgContent"><p>
   <code class="command">DROP SEQUENCE</code> est conforme au standard <acronym class="acronym">SQL</acronym>.
   Cependant, le standard n'autorise pas la suppression de plusieurs séquences en une seule
   commande. De plus, l'option <code class="literal">IF EXISTS</code> est une extension
   de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.130.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a>, <a class="xref" href="sql-altersequence.html" title="ALTER SEQUENCE"><span class="refentrytitle">ALTER SEQUENCE</span></a></span></div>
