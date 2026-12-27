---
title: "68.5. Exemples"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gist.html">Index GiST</a></span> » <span class="breadcrumb-node">Exemples</span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/gist-examples.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gist-implementation.html" title="68.4. Implémentation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gist.html" title="Chapitre 68. Index GiST">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spgist.html" title="Chapitre 69. Index SP-GiST">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">68.4. Implémentation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 69. Index SP-GiST</td></tr></table></div></div>

## 68\.5\. Exemples { id="GIST-EXAMPLES" }

<div class="pgContent"><p>
   La distribution source de <span class="productname">PostgreSQL</span> inclut
   plusieurs exemples de méthodes d'indexation implémentées selon
   <acronym class="acronym">GiST</acronym>. Le système principal fournit des fonctionnalités
   de recherche plein texte (indexation des <code class="type">tsvector</code> et
   <code class="type">tsquery</code>) ainsi que des fonctionnalités équivalentes aux R-Tree
   pour certains types de données géométriques
   (voir <code class="filename">src/backend/access/gist/gistproc.c</code>). Les modules
   <code class="filename">contrib</code> suivants contiennent aussi des classes d'opérateurs
   <acronym class="acronym">GiST</acronym> :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="filename">btree_gist</code></span></dt><dd><p>Fonctionnalités équivalentes aux B-Tree pour plusieurs types de
      données</p></dd><dt><span class="term"><code class="filename">cube</code></span></dt><dd><p>Indexation de cubes multi-dimensionnels</p></dd><dt><span class="term"><code class="filename">hstore</code></span></dt><dd><p>Module pour le stockage des paires (clé, valeur)</p></dd><dt><span class="term"><code class="filename">intarray</code></span></dt><dd><p>RD-Tree pour tableaux uni-dimensionnels de valeurs int4</p></dd><dt><span class="term"><code class="filename">ltree</code></span></dt><dd><p>Indexation des structures de type arbre</p></dd><dt><span class="term"><code class="filename">pg_trgm</code></span></dt><dd><p>Similarité textuelle par correspondance de trigrammes</p></dd><dt><span class="term"><code class="filename">seg</code></span></dt><dd><p>Indexation pour les <span class="quote">« <span class="quote">nombres
       flottants</span> »</span></p></dd></dl></div></div>
