---
title: "Chapitre 59. Écrire un wrapper de données distantes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Écrire un wrapper de données distantes</span><div class="supported-versions">Supported Versions: <a href="../18/fdwhandler.html">18</a> / <a href="../17/fdwhandler.html">17</a> / <a href="../16/fdwhandler.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="fdw-functions.html" title="59.1. Fonctions d'un wrapper de données distantes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 58. Écrire un gestionnaire de langage procédural </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 59.1. Fonctions d'un wrapper de données distantes</td></tr></table></div></div>

## Chapitre 59\. Écrire un wrapper de données distantes { id="FDWHANDLER" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="fdw-functions.html">59.1. Fonctions d'un wrapper de données distantes</a></span></dt><dt><span class="sect1"><a href="fdw-callbacks.html">59.2. Routines callback des wrappers de données distantes</a></span></dt><dd><dl><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-SCAN">59.2.1. Routines des FDW pour parcourir les tables distantes</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-UPPER-PLANNING">59.2.2. Routines FDW pour optimiser le traitement après parcours/jointure</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-JOIN-SCAN">59.2.3. Routines des FDW pour le parcours des jointures distantes</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-UPDATE">59.2.4. Routines FDW pour la mise à jour des tables distantes</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-TRUNCATE">59.2.5. Routines FDW pour <code class="command">TRUNCATE</code></a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-ROW-LOCKING">59.2.6. Routines FDW pour le verrouillage des lignes</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-EXPLAIN">59.2.7. Routines FDW pour <code class="command">EXPLAIN</code></a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-ANALYZE">59.2.8. Routines FDW pour <code class="command">ANALYZE</code></a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-IMPORT">59.2.9. Routines FDW pour <code class="command">IMPORT FOREIGN SCHEMA</code></a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-PARALLEL">59.2.10. Routines FDW pour une exécution parallélisée</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-ASYNC">59.2.11. Routines FDW pour les exécutions asynchrones</a></span></dt><dt><span class="sect2"><a href="fdw-callbacks.html#FDW-CALLBACKS-REPARAMETERIZE-PATHS">59.2.12. Routines FDW pour la reparamétrisation des chemins</a></span></dt></dl></dd><dt><span class="sect1"><a href="fdw-helpers.html">59.3. Fonctions d'aide pour les wrapper de données distantes</a></span></dt><dt><span class="sect1"><a href="fdw-planning.html">59.4. Planification de la requête avec un wrapper de données distantes</a></span></dt><dt><span class="sect1"><a href="fdw-row-locking.html">59.5. Le verrouillage de ligne dans les wrappers de données distantes</a></span></dt></dl></div><a id="id-1.10.10.2" class="indexterm"></a><p>
  Toutes les opérations sur une table distante sont gérées via un
  wrapper de données distantes. Ce dernier est un ensemble de fonctions
  que PostgreSQL appelle. Le wrapper de données
  distantes est responsable de la récupération des données à partir de
  la source de données distante et de leur renvoi à l'exécuteur
  <span class="productname">PostgreSQL</span>. Si la mise à jour de tables distantes
  doit être supportée, le wrapper doit aussi gérer cela.
  Ce chapitre indique comment
  écrire un nouveau wrapper de données distantes.
 </p><p>
  Les wrappers de données distantes incluent dans la distribution
  standard sont de bons exemples lorsque vous essayez d'écrire les
  vôtres. Regardez dans le sous-répertoire
  <code class="filename">contrib</code> du répertoire des sources. La
  page de référence <a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>
  contient aussi des détails utiles.
 </p><div class="note"><h3 class="title">Note</h3><p>
   Le standard SQL spécifie une interface pour l'écriture des wrappers
   de données distantes. Néanmoins, PostgreSQL n'implémente pas cette
   API car l'effort nécessaire pour cela serait trop important. De
   toute façon, l'API standard n'est pas encore très adoptée.
  </p></div></div>
