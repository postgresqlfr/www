<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>29.2. Panne pour disque saturé</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="disk-usage.html" title="29.1. Déterminer l'utilisation des disques" /><link rel="next" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="diskusage.html">Surveiller l'utilisation des disques</a></span> » <span class="breadcrumb-node">Panne pour disque saturé</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="disk-usage.html" title="29.1. Déterminer l'utilisation des disques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="diskusage.html" title="Chapitre 29. Surveiller l'utilisation des disques">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.1. Déterminer l'utilisation des disques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 30. Fiabilité et journaux de transaction</td></tr></table></div><div class="sect1" id="DISK-FULL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">29.2. Panne pour disque saturé <a href="#DISK-FULL" class="id_link">#</a></h2></div></div></div><p>
   La tâche la plus importante d'un administrateur de base de données,
   en ce qui concerne la surveillance des disques, est de s'assurer que les
   disques n'arrivent pas à saturation. Un disque de données plein ne corrompt pas
   les données mais peut empêcher toute activité. S'il s'agit
   du disque contenant les fichier WAL, une alerte
   PANIC et un arrêt du serveur peuvent survenir.
  </p><p>
   S'il n'est pas possible de libérer de la place sur le disque, il faut
   envisager le déplacement de quelques fichiers vers d'autres systèmes de
   fichiers à l'aide des <span class="foreignphrase"><em class="foreignphrase">tablespaces</em></span>. Voir la
   <a class="xref" href="manage-ag-tablespaces.html" title="23.6. Tablespaces">Section 23.6</a> pour plus d'informations.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
   Certains systèmes de fichiers réagissent mal à proximité des limites de remplissage.
   Il est donc préférable de ne pas attendre ce moment pour réagir.
   </p></div><p>
   Si le système supporte les quotas disque par utilisateur, la
   base de données est alors soumise au quota de
   l'utilisateur qui exécute le serveur de base de données. Dépasser ce
   quota a les mêmes conséquences néfastes qu'un disque plein.
  </p></div></div></body></html>