<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>69.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spgist.html" title="Chapitre 69. Index SP-GiST" /><link rel="next" href="spgist-builtin-opclasses.html" title="69.2. Classes d'opérateur internes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="spgist.html">Index SP-GiST</a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spgist.html" title="Chapitre 69. Index SP-GiST">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spgist.html" title="Chapitre 69. Index SP-GiST">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spgist-builtin-opclasses.html" title="69.2. Classes d'opérateur internes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 69. Index SP-GiST </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 69.2. Classes d'opérateur internes</td></tr></table></div><div class="sect1" id="SPGIST-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">69.1. Introduction <a href="#SPGIST-INTRO" class="id_link">#</a></h2></div></div></div><p>
   <acronym class="acronym">SP-GiST</acronym> est une abréviation pour les espaces géographiques
   partitionnées avec <acronym class="acronym">GiST</acronym>. <acronym class="acronym">SP-GiST</acronym>
   supporte les arbres de recherche partitionnés, qui facilitent le développement
   d'un grand nombre de structures de données non balancées différentes, comme
   les <span class="foreignphrase"><em class="foreignphrase">quadtree</em></span>, les arbres k-d et les arbres de
   <span class="foreignphrase"><em class="foreignphrase">radix</em></span>.
   Le principal intérêt de ces structures et la division régulière de l'espace de recherche
   en partitions de taille égales. Les recherches qui correspondent bien avec la règle
   de partitionnement peuvent être très rapides.
  </p><p>
   Ces fameuses structures de données ont été initialement conçues pour une
   exécution en mémoire. Dans la mémoire principale, elles sont généralement
   conçues comme un ensemble de nœuds alloués dynamiquement et reliés entre eux
   par des pointeurs. Cette organisation ne peut pas être transposée directement
   sur disque car ces suites de pointeurs peuvent nécessiter un nombre d'accès
   disque trop important. Au contraire, les structures de données adaptées
   au disque devraient permettre de charger simultanément un grand nombre de données
   (<span class="foreignphrase"><em class="foreignphrase">high fanout</em></span>) pour minimiser les accès disque.
   Le challenge proposé par <acronym class="acronym">SP-GiST</acronym> est de faire correspondre
   les nœuds des arbres de recherche avec les pages du disque de manière à ce
   qu'une recherche ne nécessite qu'un faible nombre d'accès disque, même si
   il nécessite de traverser plusieurs nœuds.
  </p><p>
   Tout comme <acronym class="acronym">GiST</acronym>, <acronym class="acronym">SP-GiST</acronym> est destiné
   à permettre le développement de types de données personnalisées, disposant
   des méthodes d'accès appropriées, par un expert du domaine plutôt que par
   un expert en base de données.
  </p><p>
   Une partie des informations fournies ici sont extraites du
   <a class="ulink" href="https://www.cs.purdue.edu/spgist/" target="_top">site web</a> du projet
   d'indexation SP-GiST de l'université Purdue.
   L'implémentation de <acronym class="acronym">SP-GiST</acronym> dans <span class="productname">PostgreSQL</span>
   est principalement maintenue par Teodor Sigaev et Oleg Bartunov, plus
   d'informations sont disponibles sur leur
   
   <a class="ulink" href="http://www.sai.msu.su/~megera/wiki/spgist_dev" target="_top">site web</a>.
  </p></div></div></body></html>