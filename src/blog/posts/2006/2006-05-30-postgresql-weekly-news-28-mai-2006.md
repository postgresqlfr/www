---
layout: post
title: "== PostgreSQL Weekly News - 28 mai 2006 =="
author: "Jean-Paul Argudo"
categories: [PostgreSQL Weekly News]
redirect_from: "index.php?post/drupal/185"
date: 2006-05-30
---


<p>

Les étudiants du «&nbsp;PostgreSQL's Summer of Code&nbsp;» ont été choisis&nbsp;!

<a href="http://www.postgresql.org/about/news.565" target="_blank">http://www.postgresql.org/about/news.565</a>

</p>

<p>

Tom Lane a corrigé un problème d'échappement de <em>quotes</em> dans <em>initdb</em>.</p>

<p>

Andrew Dunstan a adapté <em>table_schema</em> aux <em>triggers</em> dans PL/Perl et corrigé le <em>path</em> pour changer $TD-&gt;{relname} en $TD-&gt;{table_name}, du coup l'ancienne écriture est désuette. Il a ajouté des fonctionalités similaires à PL/PythonU et PL/Tcl.

</p>

<p>

Andreas Pflug et Tom Lane ont ajouté le support des COPY binaires via

psql. Le patch améliore aussi la détection d'erreurs d'écriture lors

des COPY OUT.

</p>

<!--more-->


<h3>== Produits autour de PostgreSQL ==</h3>

<p>

Sortie de PostgreSqlClient 2.0 Beta 3, avec le support de ADO.NET 2.0 et Microsoft .NET 2.0:

<a href="http://sourceforge.net/projects/pgsqlclient/" target="_blank">http://sourceforge.net/projects/pgsqlclient/</a>

</p>

<p>

Sortie de DbWrench 1.3.3:

<a href="http://www.dbwrench.com/" target="_blank">http://www.dbwrench.com/</a>

</p>

<p>

Sortie du driver natif PostgreSQL sdbc 0.7.2 pour OpenOffice.org:

<a href="http://dba.openoffice.org/drivers/postgresql/index.html" target="_blank">http://dba.openoffice.org/drivers/postgresql/index.html</a>

</p>

<p>

Sortie de EMS Data Pump 2.1 pour PostgreSQL:

<a href="http://www.sqlmanager.net/products/postgresql/datapump/" target="_blank">http://www.sqlmanager.net/products/postgresql/datapump/</a>

</p>

<p>

Sortie de MicroOLAP Database Designer pour PostgreSQL version 1.1.0:

<a href="http://microolap.com/my/beta/" target="_blank">http://microolap.com/my/beta/</a>

</p>

<h3>== Les boulots PostgreSQL de Mai ==</h3>

<p>

<a href="http://archives.postgresql.org/pgsql-jobs/2006-05/threads.php" target="_blank">http://archives.postgresql.org/pgsql-jobs/2006-05/threads.php</a>

</p>

<h3>== PostgreSQL dans l'actualité ==</h3>

<p>

Planet PostgreSQL: <a href="http://www.planetpostgresql.org/" target="_blank">http://www.planetpostgresql.org/</a>

</p>

<p>

General Bits, Archives et nouveaux articles occasionnels:

<a href="http://www.varlena.com/GeneralBits/" target="_blank">http://www.varlena.com/GeneralBits/</a>

</p>

<p>

PostgreSQL Weekly News a été écrit cette semaine par David Fetter

</p>