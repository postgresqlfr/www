---
title: "Chapitre 60. Optimiseur génétique de requêtes (Genetic Query Optimizer)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Optimiseur génétique de requêtes
  (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>)</span><div class="supported-versions">Supported Versions: <a href="../18/geqo.html">18</a> / <strong>17</strong> / <a href="../16/geqo.html">16</a> / <a href="../15/geqo.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="custom-scan-execution.html" title="59.3. Exécution de parcours personnalisés">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="geqo-intro.html" title="60.1. Gérer les requêtes, un problème d'optimisation complexe">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">59.3. Exécution de parcours personnalisés </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 60.1. Gérer les requêtes, un problème d'optimisation complexe</td></tr></table></div></div>

## Chapitre 60\. Optimiseur génétique de requêtes (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>) { id="GEQO" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="geqo-intro.html">60.1. Gérer les requêtes, un problème d'optimisation complexe</a></span></dt><dt><span class="sect1"><a href="geqo-intro2.html">60.2. Algorithmes génétiques</a></span></dt><dt><span class="sect1"><a href="geqo-pg-intro.html">60.3. Optimisation génétique des requêtes (<acronym class="acronym">GEQO</acronym>) dans
   PostgreSQL</a></span></dt><dd><dl><dt><span class="sect2"><a href="geqo-pg-intro.html#GEQO-PG-INTRO-GEN-POSSIBLE-PLANS">60.3.1. Génération par le <acronym class="acronym">GEQO</acronym> des plans envisageables</a></span></dt><dt><span class="sect2"><a href="geqo-pg-intro.html#GEQO-FUTURE">60.3.2. Tâches à réaliser pour la future implantation du <acronym class="acronym">GEQO</acronym>
   </a></span></dt></dl></dd><dt><span class="sect1"><a href="geqo-biblio.html">60.4. Lectures supplémentaires</a></span></dt></dl></div><p>
  </p><div class="note"><h3 class="title">Auteur</h3><p>
    Écrit par Martin Utesch (<code class="email">&lt;<a class="email" href="mailto:utesch@aut.tu-freiberg.de">utesch@aut.tu-freiberg.de</a>&gt;</code>)
    de l'Institut de Contrôle Automatique à l'Université des Mines et de
    Technologie de Freiberg, en Allemagne.
   </p></div><p>
 </p></div>
