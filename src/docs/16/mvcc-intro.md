<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>13.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané" /><link rel="next" href="transaction-iso.html" title="13.2. Isolation des transactions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="mvcc.html">Contrôle d'accès simultané</a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="transaction-iso.html" title="13.2. Isolation des transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 13. Contrôle d'accès simultané </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 13.2. Isolation des transactions</td></tr></table></div><div class="sect1" id="MVCC-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">13.1. Introduction <a href="#MVCC-INTRO" class="id_link">#</a></h2></div></div></div><a id="id-1.5.12.4.2" class="indexterm"></a><a id="id-1.5.12.4.3" class="indexterm"></a><a id="id-1.5.12.4.4" class="indexterm"></a><a id="id-1.5.12.4.5" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> fournit un ensemble d'outils
   pour les développeurs qui souhaitent gérer des accès simultanés aux données.
   En interne, la cohérence des données est obtenue avec l'utilisation d'un
   modèle multiversion (Multiversion Concurrency Control, <acronym class="acronym">MVCC</acronym>).
   Cela signifie que chaque requête SQL voit une image des données (une
   <em class="firstterm">version de la base de données</em>) telle qu'elles
   étaient quelques temps auparavant, quel que soit l'état actuel des données
   sous-jacentes.
   Cela évite que les requêtes puissent voir des données non cohérentes
   produites par des transactions concurrentes effectuant des mises à jour
   sur les mêmes lignes de données, fournissant ainsi une
   <em class="firstterm">isolation des transactions</em> pour chaque session de la
   base de données. <acronym class="acronym">MVCC</acronym>, en évitant les méthodes des verrous
   des systèmes de bases de données traditionnels, minimise la
   durée des verrous pour permettre des performances raisonnables dans
   des environnements multiutilisateurs.
  </p><p>
   Le principal avantage de l'utilisation du modèle <acronym class="acronym">MVCC</acronym>
   pour le contrôle des accès simultanés, contrairement au verrouillage, est que, dans
   les verrous acquis par <acronym class="acronym">MVCC</acronym> pour récupérer (en lecture)
   des données, aucun conflit n'intervient avec les verrous acquis pour écrire
   des données. Du coup, lire ne bloque jamais l'écriture et écrire ne bloque
   jamais la lecture.
   <span class="productname">PostgreSQL</span> maintient cette garantie même quand
   il fournit le niveau d'isolation le plus strict au moyen d'un niveau
   <em class="firstterm">Serializable Snapshot Isolation</em> (<acronym class="acronym">SSI</acronym>)
   innovant.
  </p><p>
   Des possibilités de verrouillage des tables ou des lignes sont aussi disponibles
   dans <span class="productname">PostgreSQL</span> pour les applications qui n'ont
   pas besoin en général d'une isolation complète des transactions et
   préfèrent gérer explicitement les points de conflits particuliers. Néanmoins,
   un bon usage de <acronym class="acronym">MVCC</acronym> fournira généralement de
   meilleures performances que les verrous. De plus, les verrous informatifs
   définis par l'utilisateur fournissent un mécanisme d'acquisition de verrous
   qui n'est pas lié à une transaction.
  </p></div></div></body></html>