---
title: "Chapitre 24. Planifier les tâches de maintenance"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Planifier les tâches de maintenance</span><div class="supported-versions">Supported Versions: <a href="../18/maintenance.html">18</a> / <strong>17</strong> / <a href="../16/maintenance.html">16</a> / <a href="../15/maintenance.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="multibyte.html" title="23.3. Support des jeux de caractères">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="routine-vacuuming.html" title="24.1. Nettoyages réguliers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.3. Support des jeux de caractères </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 24.1. Nettoyages réguliers</td></tr></table></div></div>

## Chapitre 24\. Planifier les tâches de maintenance { id="MAINTENANCE" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="routine-vacuuming.html">24.1. Nettoyages réguliers</a></span></dt><dd><dl><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-BASICS">24.1.1. Bases du VACUUM</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-SPACE-RECOVERY">24.1.2. Récupérer l'espace disque</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-STATISTICS">24.1.3. Maintenir les statistiques de l'optimiseur</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-VISIBILITY-MAP">24.1.4. Mettre à jour la carte de visibilité</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND">24.1.5. Éviter les cycles des identifiants de transactions</a></span></dt><dt><span class="sect2"><a href="routine-vacuuming.html#AUTOVACUUM">24.1.6. Le démon auto-vacuum</a></span></dt></dl></dd><dt><span class="sect1"><a href="routine-reindex.html">24.2. Ré-indexation régulière</a></span></dt><dt><span class="sect1"><a href="logfile-maintenance.html">24.3. Maintenance du fichier de traces</a></span></dt></dl></div><a id="id-1.6.11.2" class="indexterm"></a><a id="id-1.6.11.3" class="indexterm"></a><p>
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
  <span class="productname">PostgreSQL</span> sont détaillés dans le <a class="xref" href="backup.html" title="Chapitre 25. Sauvegardes et restaurations">Chapitre 25</a>.
 </p><p>
  L'autre tâche primordiale est la réalisation périodique d'un
  <span class="quote">« <span class="quote">vacuum</span> »</span>, c'est-à-dire un <span class="quote">« <span class="quote">nettoyage</span> »</span> de la base
  de données. Cette opération est détaillée dans la <a class="xref" href="routine-vacuuming.html" title="24.1. Nettoyages réguliers">Section 24.1</a>. De la même façon, la mise à jour des
  statistiques utilisées par l'optimiseur de requêtes sera discutée dans
  <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="24.1.3. Maintenir les statistiques de l'optimiseur">Section 24.1.3</a>.
 </p><p>
  La gestion des fichiers de traces mérite aussi une attention régulière. Cela
  est détaillé dans la <a class="xref" href="logfile-maintenance.html" title="24.3. Maintenance du fichier de traces">Section 24.3</a>.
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
 </p></div>
