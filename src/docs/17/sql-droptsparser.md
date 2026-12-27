---
title: "DROP TEXT SEARCH PARSER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TEXT SEARCH PARSER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptsparser.html">18</a> / <strong>17</strong> / <a href="../16/sql-droptsparser.html">16</a> / <a href="../15/sql-droptsparser.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptsdictionary.html" title="DROP TEXT SEARCH DICTIONARY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptstemplate.html" title="DROP TEXT SEARCH TEMPLATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TEXT SEARCH DICTIONARY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TEXT SEARCH TEMPLATE</td></tr></table></div><a id="SQL-DROPTSPARSER"></a><div class="titlepage"></div><a id="id-1.9.3.138.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TEXT SEARCH PARSER</span>

<div class="pgContent"><p>DROP TEXT SEARCH PARSER — Supprimer un analyseur de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP TEXT SEARCH PARSER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.138.5" }

<div class="pgContent"><p>
   <code class="command">DROP TEXT SEARCH PARSER</code> supprime un analyseur
   existant de la recherche plein texte. Pour exécuter cette commande, vous
   devez être superutilisateur.
  </p></div>

## Paramètres { id="id-1.9.3.138.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si l'analyseur de recherche plein texte
      n'existe pas. Un message de niveau « NOTICE » est enregistré dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom de l'analyseur de recherche plein texte (quelque fois qualifié
      du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant de l'analyseur de
      recherche plein texte, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse la suppression de l'analyseur de recherche plein texte si des
      objets en dépendent. C'est la valeur par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.138.7" }

<div class="pgContent"><p>
   Supprimer l'analyseur de recherche plein texte
   <code class="literal">mon_analyseur</code> :

   </p><pre class="programlisting">
DROP TEXT SEARCH PARSER mon_analyseur;
   </pre><p>

   Cette commande échouera s'il existe des configurations qui utilisent ce
   dictionnaire.
   Ajoutez <code class="literal">CASCADE</code> pour supprimer ces configurations avec
   l'analyseur de recherche plein texte.
  </p></div>

## Compatibilité { id="id-1.9.3.138.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP TEXT SEARCH PARSER</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.138.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertsparser.html" title="ALTER TEXT SEARCH PARSER"><span class="refentrytitle">ALTER TEXT SEARCH PARSER</span></a>, <a class="xref" href="sql-createtsparser.html" title="CREATE TEXT SEARCH PARSER"><span class="refentrytitle">CREATE TEXT SEARCH PARSER</span></a></span></div>
