---
title: "70.7. Exemples"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Exemples</span><div class="supported-versions">Supported Versions: <a href="../16/gin-examples.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gin-limit.html" title="70.6. Limitations">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gin.html" title="Chapitre 70. Index GIN">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="brin.html" title="Chapitre 71. Index BRIN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">70.6. Limitations </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 71. Index BRIN</td></tr></table></div></div>

## 70\.7\. Exemples { id="GIN-EXAMPLES" }

<div class="pgContent"><p>
   Le noyau de la distribution <span class="productname">PostgreSQL</span> inclut la
   classe d'opérateurs <acronym class="acronym">GIN</acronym> précédemment montrée dans <a class="xref" href="gin-builtin-opclasses.html#GIN-BUILTIN-OPCLASSES-TABLE" title="Tableau 70.1. Classes d'opérateur GIN natives">Tableau 70.1</a>. Les modules
   <code class="filename">contrib</code> suivants contiennent aussi des classes
   d'opérateurs <acronym class="acronym">GIN</acronym> :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="filename">btree-gin</code></span></dt><dd><p>Fonctionnalité équivalente à B-Tree pour plusieurs types de données</p></dd><dt><span class="term"><code class="filename">hstore</code></span></dt><dd><p>Module pour le stockage des paires (clé, valeur)</p></dd><dt><span class="term">intarray</span></dt><dd><p>Support amélioré pour le type <code class="type">int[]</code></p></dd><dt><span class="term"><code class="filename">pg_trgm</code></span></dt><dd><p>Similarité de texte par correspondance de trigramme</p></dd></dl></div></div>
