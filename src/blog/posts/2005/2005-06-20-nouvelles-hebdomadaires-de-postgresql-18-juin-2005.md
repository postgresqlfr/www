---
layout: post
title: "== Nouvelles Hebdomadaires de PostgreSQL  - 18 Juin  2005 =="
author: "jca"
categories: [PostgreSQL Weekly News]
redirect_from: "index.php?post/drupal/100"
date: 2005-06-20
---


<p><strong>== PostgreSQL Weekly News - 18 juin 2005 ==</strong></p>

<p><em>Le 18 juin 2005, David Fetter écrivait : </em></p>

<p>Tom Lane a fait des modifications dans 2PC : un patch touchant 62 fichiers. Prière donc de télécharger la version CVS et de tester, tester et retester....</p>

<p>SHOW ALL inclus maintenant la description des variables</p>

<p>Pavel Stehule a ajouté BETWEEN SYMMETRIC et a donné la possibilité à PL/PgSQL d'avoir des expressions en guise de paramètre de RAISE (suite à un grand nombre de demandes collégiales et de patch patchant les patches).</p>

<!--more-->


Le patch de John Hansen afin de prendre en charge les caractères de 3 et 4 octets pour UTF-8 a été appliqué.

<p>Teodor Sigaev a déposé des modifications introduisant le WAL pour les opérations GiST.(NdT: opérations pour les systèmes d'informations géographiques).</p>

<p>Cette semaine aura été la semaine de grandes discussions sur la liste -hackers au sujet de l'échappement E'', de l'intgration de l'autovacuum et des quotas.</p>

<p>L'échappement E'' se trouve sur <a href="http://candle.pha.pa.us/cgi-bin/pgescape">http://candle.pha.pa.us/cgi-bin/pgescape</a></p>

<p><strong>== Nouvelles des produits autour de PostgreSQL ==</strong></p>

<ul>

<li><strong>pgAdmin III v1.2.2 est sorti</strong> comrenant maintenant le port de Mac OS/X et des corrections de bugs.<a href="http://www.pgadmin.org/">http://www.pgadmin.org/</a></li>

<li><strong>La version 0.9 de NetEpi Case Manager</strong> est disponible via<a href="http://www.netepi.org">http://www.netepi.org</a></li>

<li><strong>libgda/libgnomedb 1.2.2</strong> a été livré : <a href="http://www.gnome-db.org/docs/announce-1.2.2.php">http://www.gnome-db.org/docs/announce-1.2.2.php</a></li>

<li><strong>SpikeSource</strong> sponsorise Christopher Kings-Lynne afin de rajouter des outils de gestion pour Slony-I à php.pgAdmin : <a href="http://www.phppgadmin.org/">http://www.phppgadmin.org/</a></li>

<li><strong>Dave Cramer</strong> travaille avec Sun Microsystems, RedHat, ObjectWeb,

Pervasive et d'autres à faire de PostgreSQL une pile compatible J2EE. Vous pourrez trouver plus d'information au sujet d ecette pile sur : <a href="http://java.sun.com/products/jdbc/jdbctestsuite-1_3_1.html">http://java.sun.com/products/jdbc/jdbctestsuite-1_3_1.html</a></li>

<li><strong>dataKiosk version 0.7</strong> est sorti : <a href="http://extragear.kde.org/apps/datakiosk/">http://extragear.kde.org/apps/datakiosk/</a></li>

<li><strong>Microolap Technologies Ltd</strong> annonce PostgresDAC 2.1.0 : <a href="http://www.microolap.com/products/connectivity/postgresdac/">http://www.microolap.com/products/connectivity/postgresdac/</a></li>

<li><strong>Certification PostgreSQL SRA</strong> : <a href="http://www.sra.co.jp/public/sra/topics/topics2004/050217e.shtml">http://www.sra.co.jp/public/sra/topics/topics2004/050217e.shtml</a></li>

</ul>

<p><strong>== PostgreSQL dans la presse ==</strong></p>

<ul>

<li>

SpikeSource dispose maintenant de PostgreSQL dans la pile de leur plate-forme de test et sponsorise Josh Berkus pour écrire un outil de migration et la documentation.

<a href="http://www.spikesource.com/info/summary.php?c=POSTGRESQL">http://www.spikesource.com/info/summary.php?c=POSTGRESQL</a>

</li>

<li>

IT Manager's Journal interviewe Andy Astor d'EnterpriseDB

<a href="http://management.itmanagersjournal.com/management/05/06/17/1659206.shtml?tid=115&amp;tid=107&amp;tid=28&amp;tid=85">http://management.itmanagersjournal.com/...</a>

</li>

<li>

General Bits: <a href="http://www.varlena.com/GeneralBits/">http://www.varlena.com/GeneralBits/</a>

Unicité qualifiée et visibilité sur la ligne précédente.

</li>

</ul>