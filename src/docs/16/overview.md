---
title: "Chapitre 52. Présentation des mécanismes internes de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Présentation des mécanismes internes de PostgreSQL</span><div class="supported-versions">Supported Versions: <a href="../18/overview.html">18</a> / <a href="../17/overview.html">17</a> / <strong>16</strong> / <a href="../15/overview.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="internals.html" title="Partie VII. Internes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="query-path.html" title="52.1. Chemin d'une requête">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Partie VII. Internes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.1. Chemin d'une requête</td></tr></table></div></div>

## Chapitre 52\. Présentation des mécanismes internes de PostgreSQL { id="OVERVIEW" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="query-path.html">52.1. Chemin d'une requête</a></span></dt><dt><span class="sect1"><a href="connect-estab.html">52.2. Établissement des connexions</a></span></dt><dt><span class="sect1"><a href="parser-stage.html">52.3. Étape d'analyse</a></span></dt><dd><dl><dt><span class="sect2"><a href="parser-stage.html#PARSER-STAGE-PARSER">52.3.1. Analyseur</a></span></dt><dt><span class="sect2"><a href="parser-stage.html#PARSER-STAGE-TRANSFORMATION-PROCESS">52.3.2. Processus de transformation</a></span></dt></dl></dd><dt><span class="sect1"><a href="rule-system.html">52.4. Système de règles de <span class="productname">PostgreSQL</span></a></span></dt><dt><span class="sect1"><a href="planner-optimizer.html">52.5. Planificateur/Optimiseur</a></span></dt><dd><dl><dt><span class="sect2"><a href="planner-optimizer.html#PLANNER-OPTIMIZER-GENERATING-POSSIBLE-PLANS">52.5.1. Générer les plans possibles</a></span></dt></dl></dd><dt><span class="sect1"><a href="executor.html">52.6. Exécuteur</a></span></dt></dl></div><div class="note"><h3 class="title">Auteur</h3><p>
   Ce chapitre est extrait de <a class="xref" href="biblio.html#SIM98" title="Enhancement of the ANSI SQL Implementation of PostgreSQL">[sim98]</a>, mémoire de maîtrise
   (Master's Thesis) de Stefan Simkovics. Cette maîtrise a été préparée à
   l'université de technologie de Vienne sous la direction du professeur
   (O.Univ.Prof.Dr.) Georg Gottlob et de l'assistante d'université
   (Univ.Ass.) Mag. Katrin Seyr.
  </p></div><p>
  Ce chapitre présente la structure interne du serveur
  <span class="productname">PostgreSQL</span>.
  La lecture des sections qui suivent permet de se faire une idée de la
  façon dont une requête est exécutée.
  Ce chapitre a, au contraire, pour but d'aider le lecteur à
  comprendre la suite des opérations effectuées sur le serveur depuis la
  réception d'une requête jusqu'au retour des résultats.
 </p></div>
