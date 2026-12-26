<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 75. Déclaration du catalogue système et contenu initial</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="two-phase.html" title="74.4. Transactions en deux phases" /><link rel="next" href="system-catalog-declarations.html" title="75.1. Règles de déclaration de catalogue système" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Déclaration du catalogue système et contenu initial</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="two-phase.html" title="74.4. Transactions en deux phases">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="system-catalog-declarations.html" title="75.1. Règles de déclaration de catalogue système">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">74.4. Transactions en deux phases </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 75.1. Règles de déclaration de catalogue système</td></tr></table></div><div class="chapter" id="BKI"><div class="titlepage"><div><div><h2 class="title">Chapitre 75. Déclaration du catalogue système et contenu initial</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="system-catalog-declarations.html">75.1. Règles de déclaration de catalogue système</a></span></dt><dt><span class="sect1"><a href="system-catalog-initial-data.html">75.2. Données initiales du catalogue système</a></span></dt><dd><dl><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-INITIAL-DATA-FORMAT">75.2.1. Format de fichier de données</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-ASSIGNMENT">75.2.2. Affectation d'OID</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-REFERENCES">75.2.3. Recherche de référence d'OID</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-AUTO-ARRAY-TYPES">75.2.4. Création automatique des types de tableau</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-RECIPES">75.2.5. Recettes pour éditer les fichiers de données</a></span></dt></dl></dd><dt><span class="sect1"><a href="bki-format.html">75.3. Format des fichiers <acronym class="acronym">BKI</acronym></a></span></dt><dt><span class="sect1"><a href="bki-commands.html">75.4. Commandes <acronym class="acronym">BKI</acronym></a></span></dt><dt><span class="sect1"><a href="bki-structure.html">75.5. Structure du fichier <acronym class="acronym">BKI</acronym> de <span class="quote">« <span class="quote">bootstrap</span> »</span></a></span></dt><dt><span class="sect1"><a href="bki-example.html">75.6. Exemple BKI</a></span></dt></dl></div><p>
  <span class="productname">PostgreSQL</span> utilise de nombreux catalogues systèmes
  différents pour garder la trace de l'existence et les propriétés des objets
  des bases de données, tels que les tables et les fonctions.  Il n'y a aucune
  différence physique entre un catalogue système et une table utilisateur
  standard, mais le code C des processus clients connaît la structure et les
  propriétés de chaque catalogue, et peut les manipuler directement à un bas
  niveau.  Ainsi, par exemple, il est déconseillé de tenter de modifier la
  structure d'un catalogue à la volée ; cela casserait de nombreuses suppositions
  inscrites dans le code C sur comment les lignes du catalogues sont arrangées.
  Mais les structures des catalogues peuvent changer entre plusieurs versions
  majeures.
 </p><p>
  Les structures des catalogues sont déclarées dans des en-têtes de fichiers C
  spécialement formatées dans le répertoire
  <code class="filename">src/include/catalog/</code> du code source.
  Il existe pour chaque catalogue un fichier d'en-tête nommé d'après le catalogue
  (par exemple, <code class="filename">pg_class.h</code> pour
  <code class="structname">pg_class</code>), qui définit l'ensemble des colonnes que
  le catalogue a, ainsi que certaines autres propriétés basiques telles que son
  OID.
 </p><p>
  Beaucoup des catalogues ont des données initiales qui doivent être chargées
  à l'intérieur durant la phase de <span class="quote">« <span class="quote">bootstrap</span> »</span>
  d'<span class="application">initdb</span>, pour amener le système à un point où il
  est capable d'exécuter des ordres SQL.  (Par exemple,
  <code class="filename">pg_class.h</code> doit contenir une entrée pour lui-même, ainsi
  qu'autant d'entrées pour chacun des autres catalogues système et index.)
  Ces données initiales sont conservées dans un format éditable dans des
  fichiers de données qui sont également stockés dans le répertoire
  <code class="filename">src/include/catalog/</code>.  Par exemple,
  <code class="filename">pg_proc.dat</code> décrit toutes les lignes initiales qui
  doivent être insérées dans le catalogue <code class="structname">pg_proc</code>.
 </p><p>
  Pour créer les fichiers de catalogue et y charger ces données initiales,
  un processus client fonctionnant en mode <span class="quote">« <span class="quote">bootstrap</span> »</span> lit un fichier
  <acronym class="acronym">BKI</acronym> (Backend Interface) contenant les commandes et les
  données initiales.  Le fichier <code class="filename">postgres.bki</code> utilisé
  dans ce mode est préparé à partir des en-têtes et fichiers de données
  susmentionnés, en même temps que la création d'une distribution
  <span class="productname">PostgreSQL</span>, par un script Perl nommé
  <code class="filename">genbki.pl</code>.
  Bien qu'il soit spécifique à une version précise de
  <span class="productname">PostgreSQL</span>, <code class="filename">postgres.bki</code> ne
  dépend pas de la plateforme et est installé dans le sous-répertoire
  <code class="filename">share</code> de l'arborescence installée.
 </p><p>
  <code class="filename">genbki.pl</code> produit également des fichiers d'en-tête
  dérivés pour chaque catalogue, par exemple <code class="filename">pg_class_d.h</code>
  pour le catalogue <code class="structname">pg_class</code>.  Ce fichier contient des
  définitions de macro automatiquement générées, et peut contenir d'autres
  macros, déclarations d'énumérations, etc qui peuvent être utiles pour du code
  C client qui lit un catalogue en particulier.
 </p><p>
  La plupart des développeurs de PostgreSQL n'ont pas besoin de se préoccuper
  directement du fichier <acronym class="acronym">BKI</acronym>, mais presque toutes les
  fonctionnalités non triviales ajoutées dans les processus clients
  nécessiteront de modifier les fichiers d'en-tête de catalogue et/ou les
  fichiers de données initiales.  Le reste de ce chapitre donne des informations
  sur ce sujet, et par souci de complétude décrit le format de fichier
  <acronym class="acronym">BKI</acronym>.
 </p></div></div></body></html>