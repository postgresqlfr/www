---
title: "DROP COLLATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP COLLATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropcollation.html">18</a> / <a href="../17/sql-dropcollation.html">17</a> / <a href="../16/sql-dropcollation.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropcast.html" title="DROP CAST">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropconversion.html" title="DROP CONVERSION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP CAST </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP CONVERSION</td></tr></table></div><a id="SQL-DROPCOLLATION"></a><div class="titlepage"></div><a id="id-1.9.3.106.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP COLLATION</span>

<div class="pgContent"><p>DROP COLLATION — supprime une collation</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP COLLATION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="SQL-DROPCOLLATION-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">DROP COLLATION</code> supprime une collation que vous avez défini auparavant.
   Pour pouvoir supprimer une collation, vous devez en être propriétaire.
  </p></div>

## Paramètres { id="id-1.9.3.106.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si la collation n'existe pas.
      Dans ce cas, un avertissement est généré.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la collation.
      Le nom de la collation peut être préfixé par le schéma.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui sont dépendants de la collation,
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer la collection si un quelconque objet en dépend.
      C'est l'option par défaut.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPCOLLATION-EXAMPLES" }

<div class="pgContent"><p>
   Pour supprimer la collation nommée
   <code class="literal">allemand</code>:
   </p><pre class="programlisting">
DROP COLLATION allemand;
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-DROPCOLLATION-COMPAT" }

<div class="pgContent"><p>
   La commande <code class="command">DROP COLLATION</code> est conforme au standard
   <acronym class="acronym">SQL</acronym> , sauf pour l'option <code class="literal">IF
    EXISTS</code> , qui est une extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir également { id="id-1.9.3.106.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altercollation.html" title="ALTER COLLATION"><span class="refentrytitle">ALTER COLLATION</span></a>, <a class="xref" href="sql-createcollation.html" title="CREATE COLLATION"><span class="refentrytitle">CREATE COLLATION</span></a></span></div>
