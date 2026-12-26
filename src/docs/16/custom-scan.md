<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 61. Écrire un module de parcours personnalisé</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tablesample-support-functions.html" title="60.1. Fonctions de support d'une méthode d'échantillonnage" /><link rel="next" href="custom-scan-path.html" title="61.1. Créer des parcours de chemin personnalisés" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Écrire un module de parcours personnalisé</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tablesample-support-functions.html" title="60.1. Fonctions de support d'une méthode d'échantillonnage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="custom-scan-path.html" title="61.1. Créer des parcours de chemin personnalisés">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">60.1. Fonctions de support d'une méthode d'échantillonnage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 61.1. Créer des parcours de chemin personnalisés</td></tr></table></div><div class="chapter" id="CUSTOM-SCAN"><div class="titlepage"><div><div><h2 class="title">Chapitre 61. Écrire un module de parcours personnalisé</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="custom-scan-path.html">61.1. Créer des parcours de chemin personnalisés</a></span></dt><dd><dl><dt><span class="sect2"><a href="custom-scan-path.html#CUSTOM-SCAN-PATH-CALLBACKS">61.1.1. Fonctions callbacks d'un parcours de chemin personnalisé</a></span></dt></dl></dd><dt><span class="sect1"><a href="custom-scan-plan.html">61.2. Créer des parcours de plans personnalisés</a></span></dt><dd><dl><dt><span class="sect2"><a href="custom-scan-plan.html#CUSTOM-SCAN-PLAN-CALLBACKS">61.2.1. Fonctions callbacks d'un plan de parcours personnalisé</a></span></dt></dl></dd><dt><span class="sect1"><a href="custom-scan-execution.html">61.3. Exécution de parcours personnalisés</a></span></dt><dd><dl><dt><span class="sect2"><a href="custom-scan-execution.html#CUSTOM-SCAN-EXECUTION-CALLBACKS">61.3.1. Fonction callbacks d'exécution d'un parcours personnalisé</a></span></dt></dl></dd></dl></div><a id="id-1.10.12.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> supporte un ensemble de
  fonctionnalités expérimentales destinées à permettre à
  des modules d'extension d'ajouter de nouveaux types de parcours au
  système. Contrairement aux <a class="link" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">wrapper de
   données distantes</a>, qui sont seulement en charge de savoir
  comment parcourir leurs propres tables distantes, un module de parcours
  personnalisé peut fournir une méthode alternative de parcours de
  n'importe quelle relation du système. Typiquement, la motivation pour
  écrire un module de parcours personnalisé serait d'utiliser des
  optimisations non supportées par le système de base, telles que la
  mise en cache ou certaines formes d'accélération matérielles. Ce
  chapitre décrit les grandes lignes de l'écriture d'un nouveau module
  de parcours personnalisé.
 </p><p>
  Développer un nouveau type de parcours personnalisé est un
  processus en trois étapes. Premièrement, lors de la planification,
  il est nécessaire de générer des chemins d'accès représentant un
  parcours utilisant la stratégie proposée. Deuxièmement, si l'un de
  ces chemins d'accès est sélectionné par le planificateur comme
  la stratégie optimale pour parcourir une relation particulière,
  le chemin d'accès doit être converti en plan. Finalement, il doit
  être possible d'exécuter le plan et de générer le même résultat
  qui aurait été généré pour tous les autres chemins d'accès visant
  la même relation.
 </p></div></div></body></html>