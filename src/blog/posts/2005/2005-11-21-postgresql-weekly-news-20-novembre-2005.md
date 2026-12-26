---
layout: post
title: "== PostgreSQL Weekly News - 20 novembre 2005 =="
author: "Jean-Paul Argudo"
categories: [PostgreSQL Weekly News]
redirect_from: "index.php?post/drupal/135"
date: 2005-11-21
---


<p>

Alvaro Herrera a soumis un patch qui ajoute deux nouvelles commandes: DROP OWNED et REASSIGN OWNED BY dans la version CVS.

</p>

<p>

Pour sa part, Andrew Dunstan a ajouté un patch DROP IF EXISTS dans le CVS. Cela devrait aider le travail avec les rôles et adoucir les migrations depuis les autres SGBDR ainsi que le travail avec les scripts DDL (NDT: Data Definition

Language).

</p>

<p>

Tom Lane et AL. ont ajouté le support des NULL dans les tableaux, dans la version CVS. Andrew Dunstan a ajouté l'équivalent dans PL/Perl. </p>

<p>

Il y a eu de grandes discussions en vue de l'amélioration du COUNT(*) pour les grosses tables.

</p>

<p>

PostgreSQL 8.1.0 pour Solaris est disponible sur:<br />

<a href="http://www.blastwave.org/" target="_blank">http://www.blastwave.org/</a>

</p>

<!--more-->


<h3>== Nouveaux produits autour de PostgreSQL ==</h3>

<p>

Sortie de phpPgAdmin v.4.0<br />

<a href="http://phppgadmin.sf.net/" target="_blank">http://phppgadmin.sf.net/</a>

</p>

<p>

James Pye a travaillé dur pour ajouter le support des paramètres INOUT de la version 8.1 dans la version 0.3 à venir de PL/Py.

</p>

<p>

Thomas Hallgren a sorti la version 1.2.0 de PL/Java 1.2.0 avec le support de PostgreSQL 8.1:<br />

<a href="http://gborg.postgresql.org/project/pljava/projdisplay.php" target="_blank">http://gborg.postgresql.org/project/pljava/projdisplay.php</a>

</p>

<p>

Sortie de la v.2.1 de EMS SQL Query 2005 pour PostgreSQL version 2.1:<br />

<a href="http://www.sqlmanager.net/products/postgresql/query/download" target="_blank">http://www.sqlmanager.net/products/postgresql/query/download</a>

</p>

<p>

Sortie d'EMS Data Comparer 2005 pour PostgreSQL:<br />

<a href="http://www.sqlmanager.net/products/postgresql/datacomparer/download" target="_blank">http://www.sqlmanager.net/products/postgresql/datacomparer/download</a>

</p>

<p>

Guillaume Smet a travaillé sur pgFouine, un analyseur de logs en PHP:<br />

<a href="http://pgfoundry.org/projects/pgfouine/" target="_blank">http://pgfoundry.org/projects/pgfouine/</a>

</p>

<p>

Greenplum a sorti la v.0.8 de Bizgres 0.8 (licence BSD) et Bizgres MPP (propriétaire):<br />

<a href="http://www.greenplum.com/" target="_blank">http://www.greenplum.com/</a>

</p>

<p>

Andrew (horar) Smith a sorti mod_libpq, un module apache pour PostgreSQL.<br />

<a href="http://asmith.id.au/mod_libpq.html" target="_blank">http://asmith.id.au/mod_libpq.html</a>

</p>

<p>

EnterpriseDB 2005 version 2 est à présent disponible:<br />

<a href="http://www.enterprisedb.com/pressrelease12.do" target="_blank">http://www.enterprisedb.com/pressrelease12.do</a>

</p>

<h3>== PostgreSQL Local ==</h3>

<p>

Toutes les nouvelles autour de PostgreSQL étaient globales cette semaine.

</p>

<h3>== L'actualité de PostgreSQL ==</h3>

<p>

<strong>

Sun va supporter et livrer PostgreSQL dans sa distribution de Solaris&nbsp;!<br />

<a href="http://www.sun.com/smi/Press/sunflash/web_sunflash.html" target="_blank">http://www.sun.com/smi/Press/sunflash/web_sunflash.html</a>

</strong>

</p>

<p>

EnterpriseDB a été nominé dans la section "Projets à suivre de près" à l'OSBC<br />

<a href="http://www.enterprisedb.com/pressrelease13.do" target="_blank">http://www.enterprisedb.com/pressrelease13.do</a>

</p>

<p>

Planet PostgreSQL:<a href="http://www.planetpostgresql.org/" target="_blank">http://www.planetpostgresql.org</a>

</p>

<p>

General Bits, publié les lundi:<a href="http://www.varlena.com/GeneralBits/" target="_blank">http://www.varlena.com/GeneralBits/</a>

</p>

<p>

PostgreSQL Weekly News vous est amené cette semaine par David Fetter. Traduit de l'anglais par Jean-Paul Argudo.

</p>