<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2. Bref historique de PostgreSQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="intro-whatis.html" title="1. Définition de PostgreSQL" /><link rel="next" href="notation.html" title="3. Conventions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="preface.html">Préface</a></span> » <span class="breadcrumb-node">Bref historique de <span class="productname">PostgreSQL</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="intro-whatis.html" title="1. Définition de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="preface.html" title="Préface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="notation.html" title="3. Conventions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">1. Définition de <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 3. Conventions</td></tr></table></div><div class="sect1" id="HISTORY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2. Bref historique de <span class="productname">PostgreSQL</span> <a href="#HISTORY" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="history.html#HISTORY-BERKELEY">2.1. Le projet <span class="productname">POSTGRES</span> à Berkeley</a></span></dt><dt><span class="sect2"><a href="history.html#HISTORY-POSTGRES95">2.2. <span class="productname">Postgres95</span></a></span></dt><dt><span class="sect2"><a href="history.html#HISTORY-POSTGRESQL">2.3. <span class="productname">PostgreSQL</span></a></span></dt></dl></div><a id="id-1.3.5.2" class="indexterm"></a><p>
  Le système de bases de données relationnelles objet
  <span class="productname">PostgreSQL</span> est issu de
  <span class="productname">POSTGRES</span>, programme écrit à l'Université de
  Californie à Berkeley. Après plus d'une vingtaine d'années de développement,
  <span class="productname">PostgreSQL</span> annonce être devenu la base de données
  libre de référence.
 </p><div class="sect2" id="HISTORY-BERKELEY"><div class="titlepage"><div><div><h3 class="title">2.1. Le projet <span class="productname">POSTGRES</span> à Berkeley <a href="#HISTORY-BERKELEY" class="id_link">#</a></h3></div></div></div><p>
   Le projet <span class="productname">POSTGRES</span>, mené par le professeur
   Michael Stonebraker, était sponsorisé par le <acronym class="acronym">DARPA</acronym>
   (acronyme de <span class="foreignphrase"><em class="foreignphrase">Defense Advanced Research Projects
    Agency</em></span>), l'<acronym class="acronym">ARO</acronym> (acronyme de
   <span class="foreignphrase"><em class="foreignphrase">Army Research Office</em></span>), la
   <acronym class="acronym">NSF</acronym> (acronyme de <span class="foreignphrase"><em class="foreignphrase">National Science
    Foundation</em></span>) et ESL, Inc. Le développement de
   <span class="productname">POSTGRES</span> a débuté en 1986. Les concepts initiaux
   du système ont été présentés dans <a class="xref" href="biblio.html#STON86">[ston86]</a> et la définition
   du modèle de données initial apparut dans <a class="xref" href="biblio.html#ROWE87">[rowe87]</a>. Le
   système de règles fut décrit dans <a class="xref" href="biblio.html#STON87A">[ston87a]</a> et l'architecture
   du gestionnaire de stockage dans <a class="xref" href="biblio.html#STON87B">[ston87b]</a>.
  </p><p>
   Depuis, plusieurs versions majeures de <span class="productname">POSTGRES</span>
   ont vu le jour. La première <span class="quote">« <span class="quote">démo</span> »</span> devint opérationnelle en
   1987 et fut présentée en 1988 lors de la conférence
   <acronym class="acronym">ACM-SIGMOD</acronym>. La version 1, décrite dans <a class="xref" href="biblio.html#STON90A">[ston90a]</a>, fut livrée à quelques utilisateurs externes en juin
   1989. Suite à la critique du premier mécanisme de règles (<a class="xref" href="biblio.html#STON89">[ston89]</a>), celui-ci fut réécrit (<a class="xref" href="biblio.html#STON90B">[ston90b]</a>) pour
   la version 2, présentée en juin 1990. La version 3 apparut en 1991. Elle
   apporta le support de plusieurs gestionnaires de stockage, un exécuteur de
   requêtes amélioré et une réécriture du gestionnaire de règles. La plupart
   des versions qui suivirent, jusqu'à <span class="productname">Postgres95</span>
   (voir plus loin), portèrent sur la portabilité et la fiabilité.
  </p><p>
   <span class="productname">POSTGRES</span> fut utilisé dans plusieurs applications,
   en recherche et en production. On peut citer, par exemple : un système
   d'analyse de données financières, un programme de suivi des performances
   d'un moteur à réaction, une base de données de suivi d'astéroïdes, une base
   de données médicale et plusieurs systèmes d'informations géographiques.
   <span class="productname">POSTGRES</span> a aussi été utilisé comme support de
   formation dans plusieurs universités. Illustra Information Technologies
   (devenu
   <a class="ulink" href="https://www.ibm.com/analytics/informix" target="_top"><span class="productname">Informix</span></a>,
   maintenant détenu par <a class="ulink" href="https://www.ibm.com/" target="_top">IBM</a>) a repris
   le code et l'a commercialisé. Fin 1992, <span class="productname">POSTGRES</span>
   est devenu le gestionnaire de données principal du projet de calcul
   scientifique Sequoia 2000 décrit dans <a class="xref" href="biblio.html#STON92">[ston92]</a>.
  </p><p>
   La taille de la communauté d'utilisateurs doubla quasiment au cours de
   l'année 1993. De manière évidente, la maintenance du prototype et le support
   prenaient un temps considérable, temps qui aurait dû être employé à la
   recherche en bases de données. Dans un souci de réduction du travail de
   support, le projet <span class="productname">POSTGRES</span> de Berkeley se
   termina officiellement avec la version 4.2.
  </p></div><div class="sect2" id="HISTORY-POSTGRES95"><div class="titlepage"><div><div><h3 class="title">2.2. <span class="productname">Postgres95</span> <a href="#HISTORY-POSTGRES95" class="id_link">#</a></h3></div></div></div><p>
   En 1994, Andrew Yu et Jolly Chen ajoutèrent un interpréteur de langage SQL à
   <span class="productname">POSTGRES</span>. Sous le nouveau nom de
   <span class="productname">Postgres95</span>, le projet fut publié sur le Web comme
   descendant libre (Open Source) du code source initial de
   <span class="productname">POSTGRES</span>, version Berkeley.
  </p><p>
   Le code de <span class="productname">Postgres95</span> était écrit en pur C ANSI
   et réduit de 25%. De nombreux changements internes améliorèrent les
   performances et la maintenabilité. Les versions 1.0.x de
   <span class="productname">Postgres95</span> passèrent le Wisconsin Benchmark avec
   des performances meilleures de 30 à 50% par rapport à
   <span class="productname">POSTGRES</span>, version 4.2. À part les correctifs de
   bogues, les principales améliorations furent les suivantes :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      le langage PostQUEL est remplacé par <acronym class="acronym">SQL</acronym> (implémenté
      sur le serveur). (La bibliothèque d'interface <a class="link" href="libpq.html" title="Chapitre 34. libpq -- Bibliothèque C">libpq</a> a été nommée à partir du langage PostQUEL.)
      Les requêtes imbriquées n'ont pas été supportées avant
      <span class="productname">PostgreSQL</span> (voir plus loin), mais elles
      pouvaient être imitées dans <span class="productname">Postgres95</span> à
      l'aide de fonctions <acronym class="acronym">SQL</acronym> utilisateur ; les
      agrégats furent reprogrammés, la clause GROUP BY ajoutée ;
     </p></li><li class="listitem"><p>
      un nouveau programme, <span class="application">psql</span>, qui utilise
      <acronym class="acronym">GNU</acronym> <span class="application">Readline</span>, permet
      l'exécution interactive de requêtes SQL ; c'est la fin du programme
      <span class="application">monitor</span> ;
     </p></li><li class="listitem"><p>
      une nouvelle bibliothèque cliente, <code class="filename">libpgtcl</code>,
      supporte les programmes écrits en <acronym class="acronym">Tcl</acronym> ; un shell
      exemple, <code class="command">pgtclsh</code>, fournit de nouvelles commandes Tcl
      pour interfacer des programmes <span class="application">Tcl</span> avec
      <span class="productname">Postgres95</span> ;
     </p></li><li class="listitem"><p>
      l'interface de gestion des <span class="quote">« <span class="quote">Large Objects</span> »</span> est
      réécrite ; jusque-là, le seul mécanisme de stockage de ces objets
      passait par le système de fichiers Inversion («  Inversion file
      system  ») ; ce système est abandonné ;
     </p></li><li class="listitem"><p>
      le système de règles d'instance est supprimé ; les règles sont
      toujours disponibles en tant que règles de réécriture ;
     </p></li><li class="listitem"><p>
      un bref tutoriel présentant les possibilités du <acronym class="acronym">SQL</acronym>
      ainsi que celles spécifiques à <span class="productname">Postgres95</span>
      est distribué avec les sources ;
     </p></li><li class="listitem"><p>
      la version <acronym class="acronym">GNU</acronym> de make est utilisée pour la
      construction à la place de la version <acronym class="acronym">BSD</acronym> ;
      <span class="productname">Postgres95</span> peut également être compilé avec
      un <span class="productname">GCC</span> sans correctif (l'alignement des
      doubles est corrigé).
     </p></li></ul></div><p>
  </p></div><div class="sect2" id="HISTORY-POSTGRESQL"><div class="titlepage"><div><div><h3 class="title">2.3. <span class="productname">PostgreSQL</span> <a href="#HISTORY-POSTGRESQL" class="id_link">#</a></h3></div></div></div><p>
   En 1996, le nom <span class="quote">« <span class="quote">Postgres95</span> »</span> commence à mal vieillir. Le nom
   choisi, <span class="productname">PostgreSQL</span>, souligne le lien entre
   <span class="productname">POSTGRES</span> et les versions suivantes qui intègrent
   le <acronym class="acronym">SQL</acronym>. En parallèle, la version est numérotée 6.0 pour
   reprendre la numérotation du projet <span class="productname">POSTGRES</span> de
   Berkeley.
  </p><p>
   <span class="productname">Postgres</span> est toujours considéré comme le nom
   officiel du projet, à la fois à cause de la tradition et parce que les gens
   le trouvent plus simple à prononcer <span class="productname">Postgres</span> que
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Lors du développement de <span class="productname">Postgres95</span>, l'effort
   était axé sur l'identification et la compréhension des problèmes dans le
   code. Avec <span class="productname">PostgreSQL</span>, l'accent est mis sur les
   nouvelles fonctionnalités, sans pour autant abandonner les autres domaines.
  </p><p>
   L'historique de <span class="productname">PostgreSQL</span> à partir de ce moment
   est disponible dans l'<a class="xref" href="release.html" title="Annexe E. Notes de version">Annexe E</a>.
  </p></div></div></div></body></html>