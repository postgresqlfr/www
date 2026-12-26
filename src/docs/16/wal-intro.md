<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>30.3. Write-Ahead Logging (WAL)</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="checksums.html" title="30.2. Sommes de contrôle pour les données" /><link rel="next" href="wal-async-commit.html" title="30.4. Validation asynchrone (Asynchronous Commit)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="wal.html">Fiabilité et journaux de transaction</a></span> » <span class="breadcrumb-node">Write-Ahead Logging (<acronym class="acronym">WAL</acronym>)</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="checksums.html" title="30.2. Sommes de contrôle pour les données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="wal-async-commit.html" title="30.4. Validation asynchrone (Asynchronous Commit)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">30.2. Sommes de contrôle pour les données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 30.4. Validation asynchrone (Asynchronous Commit)</td></tr></table></div><div class="sect1" id="WAL-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">30.3. Write-Ahead Logging (<acronym class="acronym">WAL</acronym>) <a href="#WAL-INTRO" class="id_link">#</a></h2></div></div></div><a id="id-1.6.17.5.2" class="indexterm"></a><a id="id-1.6.17.5.3" class="indexterm"></a><p>
   <em class="firstterm">Write-Ahead Logging</em> (ou <acronym class="acronym">WAL</acronym>,
   pour « écriture de journaux en amont »)
   est une méthode courante pour garantir l'intégrité des
   données. Une description détaillée peut être trouvée dans la plupart
   des livres sur le traitement transactionnel, sinon tous.
   En résumé, le concept central
   du <acronym class="acronym">WAL</acronym> est de ne modifier les fichiers de
   données (donc les tables et les index) qu'après que les changements
   ont été journalisés,
   c'est-à-dire qu'après que les enregistrements décrivant ces changements
   ont été écrits sur du stockage permanent.
   Si nous suivons cette procédure, nous n'avons
   pas besoin d'écrire les pages de données vers le disque à chaque
   validation de transaction car nous savons que, dans l'éventualité
   d'une défaillance, nous serons capables de récupérer la base de
   données en utilisant le journal : chaque changement qui n'a pas été
   appliqué aux pages de données peut être ré-exécuté depuis les
   enregistrements du journal. (Ceci est une récupération
   <span class="foreignphrase"><em class="foreignphrase">roll-forward</em></span>,
   aussi connue sous le nom de REDO).
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Comme les journaux de transactions permettent de restaurer le contenu des
    fichiers de base de données après un arrêt brutal, un système de
    fichiers journalisé n'est pas nécessaire pour stocker avec fiabilité
    les fichiers de données ou les journaux de transactions.
    En fait, le
    surcroît de travail lié à la journalisation peut réduire les performances,
    tout spécialement si la journalisation cause l'écriture des
    <span class="emphasis"><em>données</em></span> sur disque.
    Heureusement, l'écriture des données lors de la journalisation
    peut souvent être désactivée avec une option de montage du système de
    fichiers, par exemple <code class="literal">data=writeback</code> sur un système de
    fichiers Linux ext3. Par contre, les systèmes de fichiers journalisés
    accélèrent le redémarrage après un arrêt brutal.
   </p></div><p>
   Utiliser les journaux de transactions permet de réduire de façon
   significative le nombre d'écritures sur le disque : seul le journal
   a besoin d'être écrit sur le disque pour garantir qu'une
   transaction a été validée, il n'y a pas besoin d'écrire dans chaque fichier de
   données modifié par la transaction. Ce journal est écrit séquentiellement,
   ainsi le coût de vidage sur disque du journal est largement moindre
   que le coût d'écriture des pages de données.
   Ceci est tout spécialement vrai pour
   les serveurs gérant beaucoup de petites transactions touchant différentes
   parties du stockage de données. De plus, quand le serveur traite beaucoup de
   petites transactions en parallèle, un <code class="function">fsync</code> du
   journal des transactions peut suffire pour enregistrer plusieurs
   transactions.
  </p><p>
   Les journaux de transactions rendent possible le support de sauvegarde
   en ligne et de récupération à un moment donné dans le temps,
   comme décrit dans la <a class="xref" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)">Section 26.3</a>.
   En archivant les journaux de transaction,
   nous permettons un retour à tout instant couvert par les données
   disponibles dans les journaux de transaction : nous installons
   simplement une ancienne sauvegarde physique de la base de données et nous
   rejouons les journaux de transactions jusqu'au moment désiré. Qui plus est,
   la sauvegarde physique n'a pas besoin d'être une image instantanée de
   l'état de la base de données  --  si elle a été faite pendant une
   longue période de temps, alors rejouer les journaux de transactions pour
   cette période corrigera toute incohérence interne.
  </p></div></div></body></html>