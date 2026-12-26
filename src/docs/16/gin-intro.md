<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>70.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="gin.html" title="Chapitre 70. Index GIN" /><link rel="next" href="gin-builtin-opclasses.html" title="70.2. Classes d'opérateur natives" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gin.html" title="Chapitre 70. Index GIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gin.html" title="Chapitre 70. Index GIN">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gin-builtin-opclasses.html" title="70.2. Classes d'opérateur natives">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 70. Index GIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 70.2. Classes d'opérateur natives</td></tr></table></div><div class="sect1" id="GIN-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">70.1. Introduction <a href="#GIN-INTRO" class="id_link">#</a></h2></div></div></div><p>
   <acronym class="acronym">GIN</acronym> est l'acronyme de <span class="foreignphrase"><em class="foreignphrase">Generalized
   Inverted Index</em></span> (ou index générique inversé).
   <acronym class="acronym">GIN</acronym> est prévu pour traiter les cas où les éléments à
   indexer sont des valeurs composites, et où les requêtes devant utiliser
   l'index doivent rechercher des valeurs d'éléments apparaissant dans ces
   éléments composites. Par exemple, les éléments pourraient être des
   documents, et les requêtes pourraient être des recherches de documents
   contenant des mots spécifiques.
  </p><p>
   Nous utilisons le mot <em class="firstterm">élément</em>
   (<span class="foreignphrase"><em class="foreignphrase">item</em></span> en version originale) pour désigner
   une valeur composite qui doit être indexée, et le mot
   <em class="firstterm">clé</em> (<span class="foreignphrase"><em class="foreignphrase">clé</em></span> en version originale) pour
   désigner une des valeurs d'un élément. <acronym class="acronym">GIN</acronym> stocke et
   recherche toujours des clés, jamais des éléments eux-mêmes.
  </p><p>
   Un index <acronym class="acronym">GIN</acronym> stocke un jeu de paires de (clé, liste), où
   <em class="firstterm">liste</em> (<span class="foreignphrase"><em class="foreignphrase">posting list</em></span>
   en version originale) est un ensemble d'identifiants de ligne
   (<span class="foreignphrase"><em class="foreignphrase">row ID</em></span> en version originale) où la clé
   existe. Le même identifiant peut apparaître dans plusieurs listes,
   puisqu'un élément peut contenir plus d'une clé. Chaque clé est stockée une
   seule fois, ce qui fait qu'un index <acronym class="acronym">GIN</acronym> est très
   compact dans le cas où une clé apparaît de nombreuses fois.
  </p><p>
   <acronym class="acronym">GIN</acronym> est générique dans le sens où la méthode d'accès
   <acronym class="acronym">GIN</acronym> n'a pas besoin de connaître les opérations
   spécifiques qu'elle accélère. À la place, elle utilise les stratégies
   spécifiques définies pour des types de données. La stratégie définit
   comment extraire les clés des éléments à indexer et des conditions des
   requêtes, et comment déterminer si une ligne qui contient des valeurs de
   clés d'une requête répond réellement à la requête.
  </p><p>
   Un des avantages de <acronym class="acronym">GIN</acronym> est la possibilité qu'il offre
   que des types de données personnalisés avec des méthodes d'accès
   appropriées soient développés par un expert du domaine du type de données,
   plutôt que par un expert en bases de données. La méthode
   <acronym class="acronym">GiST</acronym> offre le même avantage.
  </p><p>
   L'implantation de <acronym class="acronym">GIN</acronym> dans
   <span class="productname">PostgreSQL</span> est principalement l'œuvre de Teodor
   Sigaev et Oleg Bartunov. Plus d'informations sur <acronym class="acronym">GIN</acronym>
   sont disponibles sur leur <a class="ulink" href="http://www.sai.msu.su/~megera/wiki/Gin" target="_top">site web</a>.
  </p></div></div></body></html>