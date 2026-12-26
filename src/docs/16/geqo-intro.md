<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>62.1. Gérer les requêtes, un problème d'optimisation complexe</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes (Genetic Query Optimizer)" /><link rel="next" href="geqo-intro2.html" title="62.2. Algorithmes génétiques" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="geqo.html">Optimiseur génétique de requêtes
  (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>)</a></span> » <span class="breadcrumb-node">Gérer les requêtes, un problème d'optimisation complexe</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes&#10;  (Genetic Query Optimizer)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes&#10;  (Genetic Query Optimizer)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="geqo-intro2.html" title="62.2. Algorithmes génétiques">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 62. Optimiseur génétique de requêtes
  (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 62.2. Algorithmes génétiques</td></tr></table></div><div class="sect1" id="GEQO-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">62.1. Gérer les requêtes, un problème d'optimisation complexe <a href="#GEQO-INTRO" class="id_link">#</a></h2></div></div></div><p>
   De tous les opérateurs relationnels, le plus difficile à exécuter et à
   optimiser est la jointure (<em class="firstterm">join</em>). Le nombre de plans
   de requêtes possibles croît exponentiellement avec le nombre de jointures
   de la requête. Un effort supplémentaire d'optimisation est nécessité par
   le support de différentes <em class="firstterm">méthodes de jointure</em>
   (boucles imbriquées, jointures de hachage, jointures de fusion...) pour
   exécuter des jointures individuelles et différents
   <em class="firstterm">index</em> (B-tree, hash, GiST et GIN...) pour accéder
   aux relations.
  </p><p>
   L'optimiseur standard de requêtes pour <span class="productname">PostgreSQL</span>
   réalise une <em class="firstterm">recherche quasi-exhaustive</em> sur
   l'ensemble des stratégies alternatives. Cet algorithme,
   introduit à l'origine dans la base de données System R d'IBM, produit un ordre
   de jointure quasi-optimal mais peut occuper beaucoup de temps et de
   mémoire à mesure que le nombre de jointures d'une requête augmente.
   L'optimiseur ordinaire de requêtes de <span class="productname">PostgreSQL</span>
   devient donc inapproprié pour les requêtes qui joignent un grand nombre de tables.
  </p><p>
   L'Institut de Contrôle Automatique de l'Université des Mines et de
   Technologie basé à Freiberg, en Allemagne, a rencontré des difficultés
   lorsqu'il s'est agi d'utiliser <span class="productname">PostgreSQL</span>
   comme moteur d'un système d'aide à la décision reposant sur une base de
   connaissance utilisé pour la maintenance d'une grille
   de courant électrique. Le SGBD devait gérer des requêtes
   à nombreuses jointures pour la machine d'inférence de la base de
   connaissances. Le nombre de jointures de ces requêtes empêchait
   l'utilisation de l'optimiseur de requête standard.
  </p><p>
   La suite du document décrit le codage d'un <em class="firstterm">algorithme
    génétique</em> de résolution de l'ordonnancement des jointures
   qui soit efficace pour les requêtes à jointures nombreuses.
  </p></div></div></body></html>