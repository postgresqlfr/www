<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>14.5. Configuration avec une perte acceptée</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="populate.html" title="14.4. Remplir une base de données" /><link rel="next" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="performance-tips.html">Conseils sur les performances</a></span> » <span class="breadcrumb-node">Configuration avec une perte acceptée</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="populate.html" title="14.4. Remplir une base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">14.4. Remplir une base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 15. Requêtes parallélisées</td></tr></table></div><div class="sect1" id="NON-DURABILITY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">14.5. Configuration avec une perte acceptée <a href="#NON-DURABILITY" class="id_link">#</a></h2></div></div></div><a id="id-1.5.13.8.2" class="indexterm"></a><p>
   La durabilité est une fonctionnalité des serveurs de bases de données
   permettant de garantir l'enregistrement des transactions validées même si
   le serveur s'arrête brutalement, par exemple en cas de coupure électrique.
   Néanmoins, la durabilité ajoute une surcharge significative. Si votre base
   de données n'a pas besoin de cette garantie,
   <span class="productname">PostgreSQL</span> peut être configuré pour fonctionner
   bien plus rapidement. Voici des modifications de configuration que vous
   pouvez faire pour améliorer les performances dans ce cas. Sauf indication
   contraire, la durabilité des transactions est garantie dans le cas d'un
   crash du serveur de bases de données ; seul un arrêt brutal du
   système d'exploitation crée un risque de perte de données ou de corruption
   quand ces paramètres sont utilisés.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Placer le répertoire des données dans un système de fichiers en mémoire
      (par exemple un disque <acronym class="acronym">RAM</acronym>). Ceci élimine toutes les
      entrées/sorties disque de la base de données. Cela limite aussi la
      quantité de mémoire disponible (et peut-être aussi du swap).
     </p></li><li class="listitem"><p>
      Désactiver <a class="xref" href="runtime-config-wal.html#GUC-FSYNC">fsync</a> ; il n'est pas nécessaire
      d'écrire les données sur disque.
     </p></li><li class="listitem"><p>
       Désactiver <a class="xref" href="runtime-config-wal.html#GUC-SYNCHRONOUS-COMMIT">synchronous_commit</a> ; il n'est pas
       forcément nécessaire d'écrire les journaux de transactions
       <acronym class="acronym">WAL</acronym> à chaque validation de transaction. Ce
       paramètre engendre un risque de perte de transactions (mais pas de
       corruption de données) dans le cas d'un arrêt brutal de la
       <span class="emphasis"><em>base de données</em></span>.
      </p></li><li class="listitem"><p>
       Désactiver <a class="xref" href="runtime-config-wal.html#GUC-FULL-PAGE-WRITES">full_page_writes</a> ; il n'est pas
       nécessaire de se prémunir contre les écritures de pages partielles.
      </p></li><li class="listitem"><p>
       Augmenter <a class="xref" href="runtime-config-wal.html#GUC-MAX-WAL-SIZE">max_wal_size</a> et <a class="xref" href="runtime-config-wal.html#GUC-CHECKPOINT-TIMEOUT">checkpoint_timeout</a> ; cela réduit les fréquences
       des checkpoints, mais augmente l'espace disque nécessaire dans
       <code class="filename">pg_wal</code>.
      </p></li><li class="listitem"><p>
       Créer des <a class="link" href="sql-createtable.html#SQL-CREATETABLE-UNLOGGED">tables non
       journalisées</a> pour éviter des écritures dans les journaux de
       transactions (<acronym class="acronym">WAL</acronym>), bien que cela rende les tables
       non résistantes à un arrêt brutal.
      </p></li></ul></div><p>
   </p></div></div></body></html>