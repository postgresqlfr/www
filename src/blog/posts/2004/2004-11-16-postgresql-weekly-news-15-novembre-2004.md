---
layout: post
title: "== PostgreSQL Weekly News - 15 novembre 2004 =="
author: "Jean-Paul Argudo"
categories: [PostgreSQL Weekly News]
redirect_from: "index.php?post/drupal/50"
date: 2004-11-16
---


<p>

Le 15 novembre 2004, Robert Treat, nous annonçait sur la liste

pgsql-announce:</p>

<p>

Cette semaine a été relativement calme avec la préparation de la béta 5, que

vous pouvez attendre pour ce début de semaine. À moins d'une surprise de

dernière minute, la béta 5 sera probablement la dernière des bétas, avant la

sortie officielle d'une "release candidate". Aussi, gardez les yeux grands

ouverts et testez tout ce que vous n'avez pas encore pu tester!

</p>

<p>

Dû à cette semaine relativement calme, nous avons seulement une poignée de

nouveautés cette semaine. Le plus grand changement est probablement la

disparition du la catégorie de variables de type "GUC userlimit", les variables

affectées ont été changées en SUSET basique à la place. Le plannificateur a

évolué pour classer les fonctions "stables" en constantes lors des estimations

de sélectivité. Le processus de démarrage du postmaster a été amélioré afin de

mieux détecter lorsqu'il est sûr de redemarrer après un boot ou pas. Un premier

support de la localisation a été ajouté à l'installateur Windows, avec une

traduction partielle vers l'Allemand. Enfin, la documentation de l'organisation

du filesystem sous-jacent à PostgreSQL a été faite.

</p>

<!--more-->


<h3>== Nouveaux produits autour de PostgreSQL ==</h3>

<p>

La version 1.1.0 de pfm est disponible au téléchargement.<br />

<a href="http://gborg.postgresql.org/project/pfm/news/newsfull.php?news_id=199">

http://gborg.postgresql.org/project/pfm/news/newsfull.php?news_id=199

</a>

</p>

<p>EMS PostgreSQL Manager version 1.4<br />

<a href="http://freshmeat.net/projects/emspgmanager/?branch_id=39341&amp;release_id=178604">

http://freshmeat.net/projects/emspgmanager/?branch_id=39341&amp;release_id=178604

</a>

</p>

<p>

Nexonia annonce 100 entreprises sur leur report de dépenses et leur système de

plannification.<br />

<a href="http://www.emediawire.com/releases/2004/11/emw176711.htm">

http://www.emediawire.com/releases/2004/11/emw176711.htm

</a>

</p>

<h3>== PostgreSQL dans les News ==</h3>

<p>

Migrer d'Oracle/tcl vers PostgreSQL/Perl<br />

<a href="http://techdocs.postgresql.org/techdocs/interview-stosberg.php">

http://techdocs.postgresql.org/techdocs/interview-stosberg.php

</a>

</p>

<p>

Melbourne uni works to close grid 'loop'<br />

<a href="http://www.computerworld.com.au/index.php/id;294629988;fp;16;fpid;0">

http://www.computerworld.com.au/index.php/id;294629988;fp;16;fpid;0

</a>

</p>

<p>

PostgreSQL Bootcamp<br />

<a href="http://www.ccnmag.com/?nav=headlines&amp;id=3459">

http://www.ccnmag.com/?nav=headlines&amp;id=3459

</a>

</p>

<p>

Squirrelmail avec PostgreSQL (blog)<br />

<a href="http://www.dailystuff.nl/archives/2004/11/squirrelmail-using-postgresql/">

http://www.dailystuff.nl/archives/2004/11/squirrelmail-using-postgresql/

</a>

</p>

<p>

Développement de X-VR2 (blog)<br />

<a href="http://johnwarrior.blogspot.com/2004/11/x-vr2-development.html">

http://johnwarrior.blogspot.com/2004/11/x-vr2-development.html

</a>

</p>

<h3>== Évènements autour de PostgreSQL ==</h3>

<p>

Vanmtagem + Developers 2004: Lisbane, Portugal: 15-19 novembre<br />

Plusieurs sessions sur PostgreSQL, modélisation entité-relation, SQL, etc.<br />

<a href="http://www.v-developers.com">

http://www.v-developers.com

</a>

</p>

<p>

Séminaire PostgreSQL : Ankura, Turquie: 1er décembre<br />

Devrim Gunduz présentera un séminaire sur les nouveautés apportées par

PostgreSQL 8.0<br />

<a href="http://seminer.linux.org.tr">

http://seminer.linux.org.tr

</a>

</p>