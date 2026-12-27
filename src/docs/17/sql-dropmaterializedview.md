---
title: "DROP MATERIALIZED VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP MATERIALIZED VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropmaterializedview.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropmaterializedview.html">16</a> / <a href="../15/sql-dropmaterializedview.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droplanguage.html" title="DROP LANGUAGE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropoperator.html" title="DROP OPERATOR">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP LANGUAGE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP OPERATOR</td></tr></table></div><a id="SQL-DROPMATERIALIZEDVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.118.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP MATERIALIZED VIEW</span>

<div class="pgContent"><p>DROP MATERIALIZED VIEW — supprimer une vue matérialisée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.118.5" }

<div class="pgContent"><p>
   <code class="command">DROP MATERIALIZED VIEW</code> supprime une vue matérialisée
   existante. Pour exécuter cette commande, vous devez être le propriétaire
   de la vue matérialisée.
  </p></div>

## Paramètres { id="id-1.9.3.118.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si la vue matérialisée n'existe pas. Un
      message d'avertissement est renvoyé dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la vue matérialisée (potentiellement qualifié du schéma) à
      supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant de la vue matérialisée
      (comme d'autres vues matérialisées ou des vues standards), ainsi que
      tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer la vue matérialisée si des objets dependent de lui.
      C'est le comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.118.7" }

<div class="pgContent"><p>
   Cette commande supprimera la vue matérialisée appelée
   <code class="literal">resume_commandes</code> :
   </p><pre class="programlisting">
DROP MATERIALIZED VIEW resume_commandes;
   </pre></div>

## Compatibilité { id="id-1.9.3.118.8" }

<div class="pgContent"><p>
   <code class="command">DROP MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.118.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="refentrytitle">ALTER MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><span class="refentrytitle">REFRESH MATERIALIZED VIEW</span></a></span></div>
