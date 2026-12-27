---
title: "62.2. Algorithmes génétiques"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="geqo.html">Optimiseur génétique de requêtes
  (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>)</a></span> » <span class="breadcrumb-node">Algorithmes génétiques</span><div class="supported-versions">Supported Versions: <a href="../18/geqo-intro2.html">18</a> / <a href="../17/geqo-intro2.html">17</a> / <a href="../16/geqo-intro2.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="geqo-intro.html" title="62.1. Gérer les requêtes, un problème d'optimisation complexe">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes&#10;  (Genetic Query Optimizer)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="geqo-pg-intro.html" title="62.3. Optimisation génétique des requêtes (GEQO) dans&#10;   PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">62.1. Gérer les requêtes, un problème d'optimisation complexe </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 62.3. Optimisation génétique des requêtes (<acronym class="acronym">GEQO</acronym>) dans
   PostgreSQL</td></tr></table></div></div>

## 62\.2\. Algorithmes génétiques { id="GEQO-INTRO2" }

<div class="pgContent"><p>
   L'algorithme génétique (<acronym class="acronym">GA</acronym>) est une méthode
   d'optimisation heuristique qui opère par recherches
   aléatoires. L'ensemble des solutions possibles au problème d'optimisation
   est considéré comme une <em class="firstterm">population</em>
   d'<em class="firstterm">individus</em>. Le degré d'adaptation d'un individu
   à son environnement est indiqué par sa <em class="firstterm">valeur d'adaptation</em>
   (<span class="foreignphrase"><em class="foreignphrase">fitness</em></span>).
  </p><p>
   Les coordonnées d'un individu dans l'espace de recherche sont représentées
   par des <em class="firstterm">chromosomes</em>, en fait un ensemble de chaînes
   de caractères. Un <em class="firstterm">gène</em> est une sous-section de
   chromosome qui code la valeur d'un paramètre simple en cours d'optimisation.
   Les codages habituels d'un gène sont
   <em class="firstterm">binary</em> ou <em class="firstterm">integer</em>.
  </p><p>
   La simulation des opérations d'évolution
   (<em class="firstterm">recombinaison</em>, <em class="firstterm">mutation</em> et
   <em class="firstterm">sélection</em>) permet de trouver de nouvelles
   générations de points de recherche qui présentent une meilleure adaptation
   moyenne que leurs ancêtres. <a class="xref" href="geqo-intro2.html#GEQO-FIGURE" title="Figure 62.1. Structure d'un algorithme génétique">Figure 62.1</a>
   illustre ces étapes.
  </p><div class="figure" id="GEQO-FIGURE"><p class="title"><strong>Figure 62.1. Structure d'un algorithme génétique</strong></p><div class="figure-contents"><div class="mediaobject"><object type="image/svg+xml" data="genetic-algorithm.svg" width="100%"></object></div></div></div><br class="figure-break" /><p>
   Selon la <acronym class="acronym">FAQ</acronym> de <span class="systemitem">comp.ai.genetic</span>, on ne peut pas réellement
   affirmer qu'un <acronym class="acronym">GA</acronym> n'est pas purement une recherche
   aléatoire. Un <acronym class="acronym">GA</acronym> utilise des processus stochastiques, mais
   le résultat est assurément non-aléatoire (il est mieux qu'aléatoire).
  </p></div>
