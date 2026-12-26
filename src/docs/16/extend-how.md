<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.1. L'extensibilité</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="extend.html" title="Chapitre 38. Étendre SQL" /><link rel="next" href="extend-type-system.html" title="38.2. Le système des types de PostgreSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">L'extensibilité</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="extend.html" title="Chapitre 38. Étendre SQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="extend-type-system.html" title="38.2. Le système des types de PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 38. Étendre <acronym class="acronym">SQL</acronym> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.2. Le système des types de <span class="productname">PostgreSQL</span></td></tr></table></div><div class="sect1" id="EXTEND-HOW"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.1. L'extensibilité <a href="#EXTEND-HOW" class="id_link">#</a></h2></div></div></div><p>
   <span class="productname">PostgreSQL</span> est extensible parce qu'il opère
   grâce à un système de catalogues. Quiconque est familier des systèmes de
   bases de données relationnelles standard sait que les informations
   concernant les bases, les tables, les colonnes, etc. y sont stockées dans ce
   qu'on nomme communément des catalogues systèmes (certains systèmes appellent
   cela le dictionnaire de données). Pour l'utilisateur, les catalogues
   ressemblent à des tables ordinaires, mais le <acronym class="acronym">SGBD</acronym>
   y enregistre ses registres  internes. À la différence
   des autres systèmes, <span class="productname">PostgreSQL</span> enregistre
   beaucoup d'informations dans ses catalogues : non seulement
   l'information concernant les tables et les colonnes, mais aussi
   l'information concernant les types de données, les fonctions, les méthodes
   d'accès, etc.
  </p><p>
   Ces tables peuvent être modifiées par l'utilisateur. Qui plus est,
   puisque <span class="productname">PostgreSQL</span> fonde ses opérations sur ces
   tables, il peut être étendu par les utilisateurs. En comparaison, les systèmes de bases de
   données conventionnels ne peuvent être étendus qu'en modifiant les
   procédures dans le code source ou en installant des modules spécifiquement
   écrits par le vendeur du <acronym class="acronym">SGBD</acronym>.
  </p><p>
   De plus, le serveur <span class="productname">PostgreSQL</span> peut
   incorporer du code utilisateur par chargement dynamique. C'est-à-dire
   que l'utilisateur peut indiquer un fichier de code objet (par exemple une
   bibliothèque partagée) qui code un nouveau type ou une nouvelle fonction
   et <span class="productname">PostgreSQL</span> le charge au besoin.
   Il est encore plus facile d'ajouter au serveur du code écrit en
   <acronym class="acronym">SQL</acronym>. La possibilité de modifier son fonctionnement
   <span class="quote">« <span class="quote">à la volée</span> »</span> fait de <span class="productname">PostgreSQL</span>
   un outil unique pour le prototypage rapide de nouvelles applications et
   de structures de stockage.
  </p></div></div></body></html>