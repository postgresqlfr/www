---
title: "DROP SCHEMA"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP SCHEMA</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropschema.html">18</a> / <a href="../17/sql-dropschema.html">17</a> / <a href="../16/sql-dropschema.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droprule.html" title="DROP RULE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropsequence.html" title="DROP SEQUENCE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP RULE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP SEQUENCE</td></tr></table></div><a id="SQL-DROPSCHEMA"></a><div class="titlepage"></div><a id="id-1.9.3.129.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP SCHEMA</span>

<div class="pgContent"><p>DROP SCHEMA — Supprimer un schéma</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP SCHEMA [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.129.5" }

<div class="pgContent"><p>
   <code class="command">DROP SCHEMA</code> supprime des schémas de la base de données.
  </p><p>
   Un schéma ne peut être supprimé que par son propriétaire ou par un superutilisateur.
   Son propriétaire peut supprimer un schéma et tous les objets qu'il contient
   quand bien même il ne possède pas tous les objets contenus dans ce
   schéma.
  </p></div>

## Paramètres { id="id-1.9.3.129.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du schéma.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets (tables, fonctions...) contenus dans le schéma sont
      automatiquement supprimés, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Le schéma n'est pas supprimé s'il contient des objets. Comportement par défaut.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.129.7" }

<div class="pgContent"><p>
   Utiliser l'option <code class="literal">CASCADE</code> pourrait causer la suppression
   d'objets dans d'autres schémas que celui indiqué.
  </p></div>

## Exemples { id="id-1.9.3.129.8" }

<div class="pgContent"><p>
   Supprimer le schéma <code class="literal">mes_affaires</code> et son contenu :

   </p><pre class="programlisting">DROP SCHEMA mes_affaires CASCADE;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.129.9" }

<div class="pgContent"><p>
   <code class="command">DROP SCHEMA</code> est totalement compatible avec le standard
   SQL. Le standard n'autorise cependant pas la suppression de
   plusieurs schémas en une seule commande. L'option <code class="literal">IF EXISTS</code>
   est aussi une extension de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.129.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterschema.html" title="ALTER SCHEMA"><span class="refentrytitle">ALTER SCHEMA</span></a>, <a class="xref" href="sql-createschema.html" title="CREATE SCHEMA"><span class="refentrytitle">CREATE SCHEMA</span></a></span></div>
