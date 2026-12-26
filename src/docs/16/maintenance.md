<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 25. Planifier les tâches de maintenance</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="multibyte.html" title="24.3. Support des jeux de caractères" /><link rel="next" href="routine-vacuuming.html" title="25.1. Nettoyages réguliers" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Planifier les tâches de maintenance</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="multibyte.html" title="24.3. Support des jeux de caractères">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="routine-vacuuming.html" title="25.1. Nettoyages réguliers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">24.3. Support des jeux de caractères </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 25.1. Nettoyages réguliers</td></tr></table></div><div class="chapter" id="MAINTENANCE"><div class="titlepage"><div><div><h2 class="title">Chapitre 25. Planifier les tâches de maintenance</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="routine-vacuuming.html">25.1. Nettoyages réguliers</a></span></dt><dd><dl><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-BASICS">25.1.1. Bases du VACUUM</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-SPACE-RECOVERY">25.1.2. Récupérer l'espace disque</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-STATISTICS">25.1.3. Maintenir les statistiques de l'optimiseur</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-VISIBILITY-MAP">25.1.4. Mettre à jour la carte de visibilité</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND">25.1.5. Éviter les cycles des identifiants de transactions</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#AUTOVACUUM">25.1.6. Le démon auto-vacuum</a></span></dt></dl></dd><dt><span class="sect1"><a href="routine-reindex.html">25.2. Ré-indexation régulière</a></span></dt><dt><span class="sect1"><a href="logfile-maintenance.html">25.3. Maintenance du fichier de traces</a></span></dt></dl></div><a id="id-1.6.12.2" class="indexterm"></a><a id="id-1.6.12.3" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span>, comme tout SGBD, requiert que
  certaines tâches soient réalisées de façon régulière pour atteindre des
  performances optimales. Ces tâches sont <span class="emphasis"><em>requises</em></span>, mais
  elles sont répétitives par nature et peuvent être facilement automatisées
  en utilisant des outils standard comme les scripts
  <span class="application">cron</span> ou le <span class="application">Task
  Scheduler</span> de Windows. La responsabilité de la mise en place
  de ces scripts et du contrôle de leur bon fonctionnement relève de
  l'administrateur de la base.
 </p><p>
  Une opération de maintenance évidente est la sauvegarde régulière des
  données. Sans une sauvegarde récente, il est impossible de restaurer après
  un dommage grave (perte d'un disque, incendie, table supprimée par erreur,
  etc.). Les mécanismes de sauvegarde et restauration disponibles dans
  <span class="productname">PostgreSQL</span> sont détaillés dans le <a class="xref" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations">Chapitre 26</a>.
 </p><p>
  L'autre tâche primordiale est la réalisation périodique d'un
  <span class="quote">« <span class="quote">vacuum</span> »</span>, c'est-à-dire un <span class="quote">« <span class="quote">nettoyage</span> »</span> de la base
  de données. Cette opération est détaillée dans la <a class="xref" href="routine-vacuuming.html" title="25.1. Nettoyages réguliers">Section 25.1</a>. De la même façon, la mise à jour des
  statistiques utilisées par l'optimiseur de requêtes sera discutée dans
  <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="25.1.3. Maintenir les statistiques de l'optimiseur">Section 25.1.3</a>.
 </p><p>
  La gestion des fichiers de traces mérite aussi une attention régulière. Cela
  est détaillé dans la <a class="xref" href="logfile-maintenance.html" title="25.3. Maintenance du fichier de traces">Section 25.3</a>.
 </p><p>
  <a class="ulink" href="https://bucardo.org/check_postgres/" target="_top"><span class="application">check_postgres</span></a>
  est disponible pour surveiller la santé des bases de données et pour
  rapporter des conditions inhabituelles.
  <span class="application">check_postgres</span> s'intègre bien avec Nagios et
  MRTG, mais il peut aussi fonctionner de façon autonome.
 </p><p>
  <span class="productname">PostgreSQL</span> demande peu de maintenance par rapport
  à d'autres SGBD. Néanmoins, un suivi vigilant de ces tâches participera
  beaucoup à rendre le système productif et agréable à utiliser.
 </p></div></div></body></html>