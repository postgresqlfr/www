<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>26.2. Sauvegarde de niveau système de fichiers</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="backup-dump.html" title="26.1. Sauvegarde SQL" /><link rel="next" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="backup.html">Sauvegardes et restaurations</a></span> » <span class="breadcrumb-node">Sauvegarde de niveau système de fichiers</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="backup-dump.html" title="26.1. Sauvegarde SQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">26.1. Sauvegarde <acronym class="acronym">SQL</acronym> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 26.3. Archivage continu et récupération d'un instantané (PITR)</td></tr></table></div><div class="sect1" id="BACKUP-FILE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">26.2. Sauvegarde de niveau système de fichiers <a href="#BACKUP-FILE" class="id_link">#</a></h2></div></div></div><p>
   Une autre stratégie de sauvegarde consiste à copier les fichiers utilisés
   par <span class="productname">PostgreSQL</span> pour le stockage des données.
   Dans la <a class="xref" href="creating-cluster.html" title="19.2. Créer un groupe de base de données">Section 19.2</a>, l'emplacement de ces fichiers
   est précisé. N'importe quelle méthode de sauvegarde peut être utilisée,
   par exemple :
   </p><pre class="programlisting">tar -cf sauvegarde.tar /usr/local/pgsql/data</pre><p>
  </p><p>
   Cependant, deux restrictions rendent cette méthode peu pratique ou en tout
   cas inférieure à la méthode <span class="application">pg_dump</span>.

   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Le serveur de base de données <span class="emphasis"><em>doit</em></span> être arrêté pour
      obtenir une sauvegarde utilisable. Toutes les demi-mesures, comme la
      suppression des connexions, ne fonctionnent <span class="emphasis"><em>pas</em></span>
      (principalement parce que <code class="command">tar</code> et les outils
      similaires ne font pas une image atomique de l'état du système de
      fichiers, mais aussi à cause du cache disque du serveur). Les
      informations concernant la façon d'arrêter le serveur
      <span class="productname">PostgreSQL</span> se trouvent dans la <a class="xref" href="server-shutdown.html" title="19.5. Arrêter le serveur">Section 19.5</a>.
     </p><p>
      Le serveur doit également être arrêté avant de restaurer les données.
     </p></li><li class="listitem"><p>
      Quiconque s'est aventuré dans les détails de l'organisation de la base
      de données peut être tenté de ne sauvegarder et restaurer que certaines
      tables ou bases de données particulières. Ce n'est
      <span class="emphasis"><em>pas</em></span> utilisable sans les fichiers de validation
      <code class="filename">pg_xact/*</code> qui contiennent l'état de la validation
      de chaque transaction. Un fichier de table n'est utilisable qu'avec
      cette information. Bien entendu, il est impossible de ne restaurer
      qu'une table et les données <code class="filename">pg_xact</code> associées car
      cela rendrait toutes les autres tables du serveur inutilisables. Les
      sauvegardes du système de fichiers fonctionnent, de ce fait, uniquement
      pour les sauvegardes et restaurations complètes d'une instance.
     </p></li></ol></div><p>
  </p><p>
   Une autre approche à la sauvegarde du système de fichiers consiste à
   réaliser une <span class="quote">« <span class="quote">image cohérente</span> »</span>
   (<span class="foreignphrase"><em class="foreignphrase">consistent snapshot</em></span>) du répertoire des
   données. Il faut pour cela que le système de fichiers supporte cette
   fonctionnalité (et que l'administrateur fasse confiance à cette
   technologie). La procédure typique consiste à réaliser une <span class="quote">« <span class="quote">image
   gelée</span> »</span>(<span class="foreignphrase"><em class="foreignphrase">frozen snapshot</em></span>) du volume
   contenant la base de données et ensuite de copier entièrement le
   répertoire de données(pas seulement quelques parties, voir plus haut) de
   l'image sur un périphérique de sauvegarde, puis de libérer l'image gelée.
   Ceci fonctionne même si le serveur de la base de données est en cours
   d'exécution. Néanmoins, une telle sauvegarde copie les fichiers de la base
   de données dans un état où le serveur n'est pas correctement arrêté ;
   du coup, au lancement du serveur à partir des données sauvegardées,
   PostgreSQL peut penser que le serveur s'est arrêté brutalement et rejouer
   les journaux de transactions. Ce n'est pas un problème, mais il faut en
   être conscient (et s'assurer d'inclure les journaux de transactions dans
   la sauvegarde). Vous pouvez réaliser un <code class="command">CHECKPOINT</code>
   avant de prendre la sauvegarde pour réduire le temps de restauration.
  </p><p>
   Si la base de données est répartie sur plusieurs systèmes de fichiers, il
   n'est peut-être pas possible d'obtenir des images gelées exactement
   simultanées de tous les disques. Si les fichiers de données et les
   journaux de transactions se trouvent sur des disques différents, par
   exemple, ou si les tablespaces sont sur des systèmes de fichiers
   différents, une sauvegarde par image n'est probablement pas utilisable
   parce que ces dernières <span class="emphasis"><em>doivent</em></span> être simultanées. La
   documentation du système de fichiers doit être étudiée avec attention
   avant de faire confiance à la technique d'images cohérentes dans de telles
   situations.
  </p><p>
   S'il n'est pas possible d'obtenir des images simultanées, il est toujours
   possible d'éteindre le serveur de bases de données suffisamment longtemps
   pour établir toutes les images gelées. Une autre possibilité est de faire
   une sauvegarde de la base en archivage continu
   (<a class="xref" href="continuous-archiving.html#BACKUP-BASE-BACKUP" title="26.3.2. Réaliser une sauvegarde de base">Section 26.3.2</a>) parce que ces sauvegardes ne sont
   pas sensibles aux modifications des fichiers pendant la sauvegarde. Cela
   n'impose d'activer l'archivage en continu que pendant la période de
   sauvegarde ; la restauration est faite en utilisant la restauration
   d'archive en ligne(<a class="xref" href="continuous-archiving.html#BACKUP-PITR-RECOVERY" title="26.3.4. Restauration à partir d'un archivage continu">Section 26.3.4</a>).
  </p><p>
   Une autre option consiste à utiliser <span class="application">rsync</span> pour
   réaliser une sauvegarde du système de fichiers. Ceci se fait tout d'abord
   en lançant <span class="application">rsync</span> alors que le serveur de bases
   de données est en cours d'exécution, puis en arrêtant le serveur juste
   assez longtemps pour lancer <code class="command">rsync --checksum</code> une
   deuxième fois (<code class="option">--checksum</code> est nécessaire car
   <code class="command">rsync</code> n'a une granularité que d'une seconde quand il
   teste par horodatage de modification). Le deuxième
   <span class="application">rsync</span> est beaucoup plus rapide que le premier
   car il a relativement peu de données à transférer et le résultat final est
   cohérent, le serveur étant arrêté. Cette méthode permet de réaliser une
   sauvegarde du système de fichiers avec un arrêt minimal.
  </p><p>
   Une sauvegarde des fichiers de données va être généralement plus
   volumineuse qu'une sauvegarde SQL. (<span class="application">pg_dump</span> ne
   sauvegarde pas le contenu des index, mais la commande pour les recréer).
   Cependant, une sauvegarde des fichiers de données peut être plus rapide.
  </p></div></div></body></html>