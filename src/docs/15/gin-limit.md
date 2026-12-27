---
title: "70.6. Limitations"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Limitations</span><div class="supported-versions">Supported Versions: <a href="../16/gin-limit.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gin-tips.html" title="70.5. Conseils et astuces sur GIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gin.html" title="Chapitre 70. Index GIN">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gin-examples.html" title="70.7. Exemples">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">70.5. Conseils et astuces sur GIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 70.7. Exemples</td></tr></table></div></div>

## 70\.6\. Limitations { id="GIN-LIMIT" }

<div class="pgContent"><p>
   <acronym class="acronym">GIN</acronym> part de l'hypothèse que les opérateurs indexables
   sont stricts. Cela signifie que la fonction
   <code class="function">extractValue</code> ne sera pas appelée du tout sur une
   valeur d'élément nul (à la place, une entrée d'index factice sera créée
   automatiquement), et que la fonction <code class="function">extractQuery</code> ne
   sera pas appelée non plus pour une valeur de requête nulle (à la place, la
   requête est considérée comme impossible à satisfaire). Notez toutefois que
   des valeurs de clé nulles contenues dans un élément composite ou une
   valeur de requête non nul sont supportées.
  </p></div>
