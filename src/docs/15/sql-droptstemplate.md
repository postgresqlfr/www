---
title: "DROP TEXT SEARCH TEMPLATE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TEXT SEARCH TEMPLATE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptstemplate.html">18</a> / <a href="../17/sql-droptstemplate.html">17</a> / <a href="../16/sql-droptstemplate.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptsparser.html" title="DROP TEXT SEARCH PARSER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptransform.html" title="DROP TRANSFORM">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TEXT SEARCH PARSER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TRANSFORM</td></tr></table></div><a id="SQL-DROPTSTEMPLATE"></a><div class="titlepage"></div><a id="id-1.9.3.139.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TEXT SEARCH TEMPLATE</span>

<div class="pgContent"><p>DROP TEXT SEARCH TEMPLATE — Supprimer un modèle de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP TEXT SEARCH TEMPLATE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.139.5" }

<div class="pgContent"><p>
   <code class="command">DROP TEXT SEARCH TEMPLATE</code> supprime un modèle
   existant de la recherche plein texte. Pour exécuter cette commande, vous
   devez superutilisateur.
  </p></div>

## Paramètres { id="id-1.9.3.139.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si le modèle de recherche plein texte
      n'existe pas. Un message de niveau « NOTICE » est enregistré dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom du modèle de recherche plein texte (quelque fois qualifié
      du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant de ce modèle de
      recherche plein texte, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse la suppression du modèle de recherche plein texte si des
      objets en dépendent. C'est la valeur par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.139.7" }

<div class="pgContent"><p>
   Supprimer le modèle de recherche plein texte
   <code class="literal">thesaurus</code> :

   </p><pre class="programlisting">
DROP TEXT SEARCH TEMPLATE thesaurus;
   </pre><p>

   Cette commande échouera s'il existe des dictionnaires qui utilisent ce
   modèles.
   Ajoutez <code class="literal">CASCADE</code> pour supprimer ces dictionnaires avec le
   modèle de recherche plein texte.
  </p></div>

## Compatibilité { id="id-1.9.3.139.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DROP TEXT SEARCH TEMPLATE</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.139.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertstemplate.html" title="ALTER TEXT SEARCH TEMPLATE"><span class="refentrytitle">ALTER TEXT SEARCH TEMPLATE</span></a>, <a class="xref" href="sql-createtstemplate.html" title="CREATE TEXT SEARCH TEMPLATE"><span class="refentrytitle">CREATE TEXT SEARCH TEMPLATE</span></a></span></div>
