<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>25.2. Ré-indexation régulière</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="routine-vacuuming.html" title="25.1. Nettoyages réguliers" /><link rel="next" href="logfile-maintenance.html" title="25.3. Maintenance du fichier de traces" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="maintenance.html">Planifier les tâches de maintenance</a></span> » <span class="breadcrumb-node">Ré-indexation régulière</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="routine-vacuuming.html" title="25.1. Nettoyages réguliers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="maintenance.html" title="Chapitre 25. Planifier les tâches de maintenance">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logfile-maintenance.html" title="25.3. Maintenance du fichier de traces">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">25.1. Nettoyages réguliers </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 25.3. Maintenance du fichier de traces</td></tr></table></div><div class="sect1" id="ROUTINE-REINDEX"><div class="titlepage"><div><div><h2 class="title" style="clear: both">25.2. Ré-indexation régulière <a href="#ROUTINE-REINDEX" class="id_link">#</a></h2></div></div></div><a id="id-1.6.12.11.2" class="indexterm"></a><p>
   Dans certains cas, il est intéressant de reconstruire périodiquement les
   index par la commande <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a> ou par une série
   d'étapes individuelles de reconstruction.
  </p><p>
   Les blocs devenus complètement vides d'un index B-tree sont réclamées pour
   leur ré-utilisation. Mais, il existe toujours une possibilité
   d'utilisation peu efficace de l'espace : si, sur un bloc, seulement
   quelques clés d'index ont été supprimés, le bloc reste alloué. En
   conséquence, si seulement quelques clés sont supprimées, vous devrez vous
   attendre à ce que l'espace disque soit très mal utilisé. Dans de tels cas,
   la réindexation périodique est recommandée.
  </p><p>
   Le potentiel d'inflation des index qui ne sont pas des index B-tree n'a pas
   été particulièrement analysé. Surveiller périodiquement la taille physique
   de ces index est une bonne idée.
  </p><p>
   De plus, pour les index B-tree, un index tout juste construit est
   légèrement plus rapide qu'un index qui a été mis à jour plusieurs fois
   parce que les blocs adjacents logiquement sont habituellement aussi
   physiquement adjacents dans un index nouvellement créé(cette considération
   ne s'applique pas aux index non B-tree). Il pourrait être intéressant de
   ré-indexer périodiquement simplement pour améliorer la vitesse d'accès.
  </p><p>
   <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a> peut être utilisé en toute sécurité et très
   facilement dans tous les cas. Cette commande nécessite un verrou
   <code class="literal">ACCESS EXCLUSIVE</code> par défaut. De ce fait, il est souvent
   préférable de l'exécuter avec l'option <code class="literal">CONCURRENTLY</code> qui
   requiert seulement un verrou <code class="literal">SHARE UPDATE EXCLUSIVE</code>.
  </p></div></div></body></html>