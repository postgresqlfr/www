---
title: "DROP RULE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP RULE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droprule.html">18</a> / <strong>17</strong> / <a href="../16/sql-droprule.html">16</a> / <a href="../15/sql-droprule.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droproutine.html" title="DROP ROUTINE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropschema.html" title="DROP SCHEMA">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP ROUTINE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP SCHEMA</td></tr></table></div><a id="SQL-DROPRULE"></a><div class="titlepage"></div><a id="id-1.9.3.128.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP RULE</span>

<div class="pgContent"><p>DROP RULE — Supprimer une règle de réécriture</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP RULE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.128.5" }

<div class="pgContent"><p>
   <code class="command">DROP RULE</code> supprime une règle de réécriture.
  </p></div>

## Paramètres { id="id-1.9.3.128.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la règle à supprimer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table ou vue sur laquelle
      s'applique la règle.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la règle sont automatiquement supprimés,
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La règle n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.128.7" }

<div class="pgContent"><p>
   Suppression de la règle de réécriture <code class="literal">nouvellerègle</code> :

   </p><pre class="programlisting">DROP RULE nouvellerègle ON matable;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.128.8" }

<div class="pgContent"><p>
   <code class="command">DROP RULE</code> est une extension du langage par
   <span class="productname">PostgreSQL</span> comme tout le système de
   réécriture des requêtes.
  </p></div>

## Voir aussi { id="id-1.9.3.128.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createrule.html" title="CREATE RULE"><span class="refentrytitle">CREATE RULE</span></a>, <a class="xref" href="sql-alterrule.html" title="ALTER RULE"><span class="refentrytitle">ALTER RULE</span></a></span></div>
