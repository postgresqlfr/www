---
title: "DROP TRANSFORM"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TRANSFORM</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptransform.html">18</a> / <a href="../17/sql-droptransform.html">17</a> / <strong>16</strong> / <a href="../15/sql-droptransform.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptstemplate.html" title="DROP TEXT SEARCH TEMPLATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptrigger.html" title="DROP TRIGGER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TEXT SEARCH TEMPLATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TRIGGER</td></tr></table></div><a id="SQL-DROPTRANSFORM"></a><div class="titlepage"></div><a id="id-1.9.3.140.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TRANSFORM</span>

<div class="pgContent"><p>DROP TRANSFORM — supprime une transformation</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP TRANSFORM [ IF EXISTS ] FOR <em class="replaceable"><code>nom_type</code></em>
LANGUAGE <em class="replaceable"><code>nom_lang</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="SQL-DROPTRANSFORM-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">DROP TRANSFORM</code> supprime une transformation définie
   précédement.
  </p><p>
   Pour pouvoir supprimer une transformation, vous devez être propriétaire
   du type et du langage. Ce sont les mêmes droits nécessaires lors
   de la création d'une transformation.
  </p></div>

## Paramètres { id="id-1.9.3.140.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Permet de ne pas générer d'erreur si la transformation n'existe
      pas alors qu'on tente de la supprimer. Une notification est
      simplement renvoyée dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_type</code></em></span></dt><dd><p>
      Le nom du type de données de la transformation.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_lang</code></em></span></dt><dd><p>
      Le nom du langage de la transformation.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement tous les objets dépendants de la
      transformation, ainsi que tous les objets dépendants de ces objets
      (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Si des objets sont dépendants de la transformation, elle ne pourra
      pas être supprimée. Ce comportement est celui par défaut.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPTRANSFORM-EXAMPLES" }

<div class="pgContent"><p>
   Pour supprimer une relation du type <code class="type">hstore</code> et du
   langage <code class="literal">plpython3u</code> :
   </p><pre class="programlisting">
DROP TRANSFORM FOR hstore LANGUAGE plpython3u;
   </pre></div>

## Compatibilité { id="SQL-DROPTRANSFORM-COMPAT" }

<div class="pgContent"><p>
   Cette forme de <code class="command">DROP TRANSFORM</code> est une extension
   <span class="productname">PostgreSQL</span>.  Voir <a class="xref" href="sql-createtransform.html" title="CREATE TRANSFORM"><span class="refentrytitle">CREATE TRANSFORM</span></a> pour plus de détails.
  </p></div>

## Voir aussi { id="id-1.9.3.140.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtransform.html" title="CREATE TRANSFORM"><span class="refentrytitle">CREATE TRANSFORM</span></a></span></div>
