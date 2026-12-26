<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>30.6. Vue interne des journaux de transaction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="wal-configuration.html" title="30.5. Configuration des journaux de transaction" /><link rel="next" href="logical-replication.html" title="Chapitre 31. Réplication logique" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="wal.html">Fiabilité et journaux de transaction</a></span> » <span class="breadcrumb-node">Vue interne des journaux de transaction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="wal-configuration.html" title="30.5. Configuration des journaux de transaction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication.html" title="Chapitre 31. Réplication logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">30.5. Configuration des journaux de transaction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 31. Réplication logique</td></tr></table></div><div class="sect1" id="WAL-INTERNALS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">30.6. Vue interne des journaux de transaction <a href="#WAL-INTERNALS" class="id_link">#</a></h2></div></div></div><a id="id-1.6.17.8.2" class="indexterm"></a><p>
   Le mécanisme <acronym class="acronym">WAL</acronym> est automatiquement activé ;
   aucune action n'est requise de la part de l'administrateur, sauf
   s'assurer que l'espace disque requis par les journaux de transaction
   est présent et que tous les réglages nécessaires sont faits (voir
   la <a class="xref" href="wal-configuration.html" title="30.5. Configuration des journaux de transaction">Section 30.5</a>).
  </p><p>
   Les enregistrements <acronym class="acronym">WAL</acronym> sont ajoutés aux journaux
   <acronym class="acronym">WAL</acronym>, enregistrement après enregistrement. La position
   d'insertion est donnée par le
   <span class="foreignphrase"><em class="foreignphrase">Log Sequence Number</em></span> (<acronym class="acronym">LSN</acronym>,
   pour numéro de séquence de journal)
   qui est un décalage d'octets (<span class="foreignphrase"><em class="foreignphrase">offset</em></span>)
   au sein des journaux de transactions,
   qui s'incrémente de manière monotone à chaque enregistrement. Les valeurs du
   <acronym class="acronym">LSN</acronym> sont renvoyées en tant que type de données <a class="link" href="datatype-pg-lsn.html" title="8.20. Type pg_lsn"><code class="type">pg_lsn</code></a>. Les valeurs peuvent
   être comparées pour calculer le volume de données <acronym class="acronym">WAL</acronym>
   les séparant, permettant ainsi de mesurer l'avancement de la réplication et
   de la restauration.
  </p><p>
   Les journaux de transactions sont un ensemble de fichiers stockés dans le répertoire
   <code class="filename">pg_wal</code> sous celui des données,
   chacun d'une taille de 16 Mo normalement (cette
   taille pouvant être modifiée en modifiant l'option
   <code class="option">--wal-segsize</code> d'<span class="application">initdb</span>).
   Chaque fichier est divisé en
   pages de généralement 8 ko (cette taille pouvant être modifiée
   avec l'option <code class="option">--with-wal-blocksize</code> de
   configure). Les en-têtes d'une entrée de journal sont décrites dans
   <code class="filename">access/xlogrecord.h</code> ; le contenu d'une entrée
   dépend du type de l'événement qui est enregistré. Les fichiers sont nommés
   suivant des nombres continûment incrémentés, commençant par
   <code class="filename">000000010000000000000001</code>. Les nombres ne bouclent
   pas, mais cela prendra beaucoup, beaucoup de temps pour épuiser le stock de nombres
   disponibles.
  </p><p>
   Il est avantageux que les journaux soient situés sur un autre disque que
   celui des fichiers principaux de la base de données.  Cela peut
   se faire en déplaçant le répertoire
   <code class="filename">pg_wal</code> vers un autre emplacement
   (serveur arrêté, bien sûr) et en créant dans le répertoire principal de
   données un lien symbolique de l'emplacement original vers le nouveau.
  </p><p>
   Le but de <acronym class="acronym">WAL</acronym> est de s'assurer que le journal est écrit
   avant de modifier les enregistrements de la base,
   mais cela peut être mis en échec par
   des disques<a id="id-1.6.17.8.7.2" class="indexterm"></a> qui
   rapportent une écriture
   réussie au noyau quand, en fait, ils ont seulement mis en cache
   les données et ne les ont pas encore stockées sur le disque. Une
   coupure de courant dans ce genre de situation peut mener à
   une corruption irrécupérable des données.  Les administrateurs
   devraient s'assurer que les disques contenant les journaux de
   transaction de <span class="productname">PostgreSQL</span> ne
   produisent pas ce genre de faux rapports.
   (Voir <a class="xref" href="wal-reliability.html" title="30.1. Fiabilité">Section 30.1</a>.)
  </p><p>
   Après qu'un checkpoint a été fait et le journal vidé sur disque,
   la position du checkpoint est sauvegardée dans le
   fichier <code class="filename">pg_control</code>.  Donc, au début de la
   récupération, le serveur lit en premier
   <code class="filename">pg_control</code> et ensuite l'entrée du
   checkpoint ; ensuite, il opère le REDO en progressant
   à partir de la position du journal indiquée dans l'entrée du
   checkpoint. Parce que l'ensemble du contenu des pages de
   données est sauvegardé dans le journal à la première modification de
   page après un checkpoint (en supposant que <a class="xref" href="runtime-config-wal.html#GUC-FULL-PAGE-WRITES">full_page_writes</a> n'est pas désactivé), toutes les pages
   modifiées depuis le checkpoint seront restaurées dans un état cohérent.
  </p><p>
   Pour gérer le cas où <code class="filename">pg_control</code> est corrompu, nous
   devrions permettre le parcours des segments de journaux
   existants en ordre inverse  --  du plus récent au plus ancien  --  pour
   trouver le dernier checkpoint. Ceci n'a pas encore été implémenté.
   <code class="filename">pg_control</code> est assez petit (moins d'une page disque)
   pour ne pas être sujet aux problèmes d'écriture partielle et, au moment où
   ceci est écrit, il n'y a eu aucun rapport de défaillance d'une base
   due uniquement à l'incapacité à lire <code class="filename">pg_control</code>.
   Donc, bien qu'étant théoriquement un point faible,
   <code class="filename">pg_control</code> ne semble pas être un problème en pratique.
  </p></div></div></body></html>