---
title: "Chapitre 76. Comment le planificateur utilise les statistiques"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Comment le planificateur utilise les statistiques</span><div class="supported-versions">Supported Versions: <a href="../18/planner-stats-details.html">18</a> / <a href="../17/planner-stats-details.html">17</a> / <strong>16</strong> / <a href="../15/planner-stats-details.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bki-example.html" title="75.6. Exemple BKI">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="row-estimation-examples.html" title="76.1. Exemples d'estimation des lignes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">75.6. Exemple BKI </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 76.1. Exemples d'estimation des lignes</td></tr></table></div></div>

## Chapitre 76\. Comment le planificateur utilise les statistiques { id="PLANNER-STATS-DETAILS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="row-estimation-examples.html">76.1. Exemples d'estimation des lignes</a></span></dt><dt><span class="sect1"><a href="multivariate-statistics-examples.html">76.2. Exemples de statistiques multivariées</a></span></dt><dd><dl><dt><span class="sect2"><a href="multivariate-statistics-examples.html#FUNCTIONAL-DEPENDENCIES">76.2.1. Dépendances fonctionnelles</a></span></dt><dt><span class="sect2"><a href="multivariate-statistics-examples.html#MULTIVARIATE-NDISTINCT-COUNTS">76.2.2. Nombre N-Distinct Multivarié</a></span></dt><dt><span class="sect2"><a href="multivariate-statistics-examples.html#MCV-LISTS">76.2.3. Listes MCV</a></span></dt></dl></dd><dt><span class="sect1"><a href="planner-stats-security.html">76.3. Statistiques de l'optimiseur et sécurité</a></span></dt></dl></div><p>
  Ce chapitre est construit sur les informations fournies dans <a class="xref" href="using-explain.html" title="14.1. Utiliser EXPLAIN">Section 14.1</a> et <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a> pour montrer
  certains détails supplémentaires sur la façon dont le planificateur
  utilise les statistiques système pour estimer le nombre de lignes que chaque
  partie d'une requête pourrait renvoyer. C'est une partie
  importante du processus de planification, fournissant une
  bonne partie des informations pour le calcul des coûts.
 </p><p>
  Le but de ce chapitre n'est pas de documenter le code en détail mais plutôt
  de présenter un aperçu du
  fonctionnement. Ceci aidera peut-être la phase d'apprentissage pour quelqu'un
  souhaitant lire le code.
 </p></div>
