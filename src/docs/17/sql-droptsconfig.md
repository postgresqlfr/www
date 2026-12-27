---
title: "DROP TEXT SEARCH CONFIGURATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TEXT SEARCH CONFIGURATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptsconfig.html">18</a> / <strong>17</strong> / <a href="../16/sql-droptsconfig.html">16</a> / <a href="../15/sql-droptsconfig.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptablespace.html" title="DROP TABLESPACE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptsdictionary.html" title="DROP TEXT SEARCH DICTIONARY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TABLESPACE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TEXT SEARCH DICTIONARY</td></tr></table></div><a id="SQL-DROPTSCONFIG"></a><div class="titlepage"></div><a id="id-1.9.3.136.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TEXT SEARCH CONFIGURATION</span>

<div class="pgContent"><p>DROP TEXT SEARCH CONFIGURATION — Supprimer une configuration de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP TEXT SEARCH CONFIGURATION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.136.5" }

<div class="pgContent"><p>
   <code class="command">DROP TEXT SEARCH CONFIGURATION</code> supprime une configuration
   existante de la recherche plein texte. Pour exécuter cette commande, vous
   devez être le propriétaire de la configuration.
  </p></div>

## Paramètres { id="id-1.9.3.136.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si la configuration de recherche plein texte
      n'existe pas. Un message de niveau « NOTICE » est enregistré dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom de la configuration de recherche plein texte (quelque fois qualifié
      du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant de cette configuration de
      recherche plein texte, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse la suppression de la configuration de recherche plein texte si des
      objets en dépendent. C'est la valeur par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.136.7" }

<div class="pgContent"><p>
   Supprimer la configuration de recherche plein texte <code class="literal">my_english</code> :

   </p><pre class="programlisting">
DROP TEXT SEARCH CONFIGURATION my_english;
   </pre><p>

   Cette commande échouera s'il existe des index qui référencent la
   configuration dans des appels <code class="function">to_tsvector</code>.
   Ajoutez <code class="literal">CASCADE</code> pour supprimer ces index avec la
   configuration de recherche plein texte.
  </p></div>

## Compatibilité { id="id-1.9.3.136.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP TEXT SEARCH CONFIGURATION</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.136.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION"><span class="refentrytitle">ALTER TEXT SEARCH CONFIGURATION</span></a>, <a class="xref" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION"><span class="refentrytitle">CREATE TEXT SEARCH CONFIGURATION</span></a></span></div>
