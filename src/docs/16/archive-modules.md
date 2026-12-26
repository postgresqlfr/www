<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 51. Modules d'archivage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication" /><link rel="next" href="archive-module-init.html" title="51.1. Fonctions d'initialisation" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Modules d'archivage</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="archive-module-init.html" title="51.1. Fonctions d'initialisation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 50. Tracer la progression de la réplication </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.1. Fonctions d'initialisation</td></tr></table></div><div class="chapter" id="ARCHIVE-MODULES"><div class="titlepage"><div><div><h2 class="title">Chapitre 51. Modules d'archivage</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="archive-module-init.html">51.1. Fonctions d'initialisation</a></span></dt><dt><span class="sect1"><a href="archive-module-callbacks.html">51.2. Fonctions de support d'un module d'archivage</a></span></dt><dd><dl><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-STARTUP">51.2.1. Fonction de rappel au démarrage</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-CHECK">51.2.2. Fonction de vérification</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-ARCHIVE">51.2.3. Fonction d'archivage</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-SHUTDOWN">51.2.4. Fonction d'arrêt</a></span></dt></dl></dd></dl></div><a id="id-1.8.16.2" class="indexterm"></a><p>
  PostgreSQL fournit l'infrastructure nécessaire à la création de modules
  personnalisés pour l'archivage continu (voir
  <a class="xref" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)">Section 26.3</a>). Alors que l'archivage via une
  commande shell (par exemple, <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-COMMAND">archive_command</a>) est bien
  plus simple, un module d'archivage personnalisé sera souvent considéré plus
  robuste et plus performant.
 </p><p>
  Quand un <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-LIBRARY">archive_library</a> personnalisé est configuré,
  PostgreSQL soumettra les fichiers segment WAL complets au module, et le
  serveur évitera de recycler ou supprimer ces fichiers segment WAL jusqu'à ce
  que le module indique qu'ils ont été archivés avec succès. C'est au final au
  module de décider quoi faire avec chaque fichier segment WAL, mais de
  nombreuses recommandations sont listées sur
  <a class="xref" href="continuous-archiving.html#BACKUP-ARCHIVING-WAL" title="26.3.1. Configurer l'archivage des journaux de transactions">Section 26.3.1</a>.
 </p><p>
  Les modules d'archivage doivent au moins comporter une fonction
  d'initialisation (voir <a class="xref" href="archive-module-init.html" title="51.1. Fonctions d'initialisation">Section 51.1</a>) ainsi que les
  fonctions de support requises (voir <a class="xref" href="archive-module-callbacks.html" title="51.2. Fonctions de support d'un module d'archivage">Section 51.2</a>). Cependant,
  les modules d'archivage peuvent également faire bien plus (par exemple,
  déclarer des paramètres de configuration et démarrer des processus d'arrière-plan).
 </p><p>
  Le module <code class="filename">contrib/basic_archive</code> contient un exemple
  fonctionnel, qui démontre quelques techniques utiles.
 </p></div></div></body></html>