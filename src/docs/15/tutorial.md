---
title: "Partie I. Tutoriel"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-node">Tutoriel</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial.html">18</a> / <a href="../17/tutorial.html">17</a> / <a href="../16/tutorial.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bogue-reporting.html" title="5. Lignes de conduite pour les rapports de bogues">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="index.html" title="Documentation PostgreSQL 15.19">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-start.html" title="Chapitre 1. Démarrage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5. Lignes de conduite pour les rapports de bogues </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 1. Démarrage</td></tr></table></div></div>

# Partie I\. Tutoriel { id="TUTORIAL" }

<div class="pgContent"><div class="partintro" id="id-1.4.2"><div></div><p>
     Bienvenue dans le tutoriel de <span class="productname">PostgreSQL</span>. Les
     chapitres suivants présentent une courte introduction à
     <span class="productname">PostgreSQL</span>, aux concepts des bases de données
     relationnelles et au langage SQL à ceux qui débutent dans l'un de ces
     domaines. Seules sont nécessaires des connaissances générales sur
     l'utilisation des ordinateurs. Aucune expérience particulière d'Unix ou
     en programmation n'est requise. Ce tutoriel a surtout pour but de vous faire
     acquérir une expérience pratique des aspects importants du système
     <span class="productname">PostgreSQL</span>. Il n'est ni exhaustif ni complet.
    </p><p>
     À la suite de ce tutoriel, la lecture de la <a class="xref" href="sql.html" title="Partie II. Langage SQL">Partie II</a>
     permettra d'acquérir une connaissance plus complète du langage SQL,
     celle de la <a class="xref" href="client-interfaces.html" title="Partie IV. Interfaces client">Partie IV</a> des informations sur le
     développement d'applications pour <span class="productname">PostgreSQL</span>.
     Ceux qui montent et gèrent leur propre serveur devraient aussi lire
     la <a class="xref" href="admin.html" title="Partie III. Administration du serveur">Partie III</a>.
    </p><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="chapter"><a href="tutorial-start.html">1. Démarrage</a></span></dt><dd><dl><dt><span class="sect1"><a href="tutorial-install.html">1.1. Installation</a></span></dt><dt><span class="sect1"><a href="tutorial-arch.html">1.2. Concepts architecturaux de base</a></span></dt><dt><span class="sect1"><a href="tutorial-createdb.html">1.3. Création d'une base de données</a></span></dt><dt><span class="sect1"><a href="tutorial-accessdb.html">1.4. Accéder à une base</a></span></dt></dl></dd><dt><span class="chapter"><a href="tutorial-sql.html">2. Le langage <acronym class="acronym">SQL</acronym></a></span></dt><dd><dl><dt><span class="sect1"><a href="tutorial-sql-intro.html">2.1. Introduction</a></span></dt><dt><span class="sect1"><a href="tutorial-concepts.html">2.2. Concepts</a></span></dt><dt><span class="sect1"><a href="tutorial-table.html">2.3. Créer une nouvelle table</a></span></dt><dt><span class="sect1"><a href="tutorial-populate.html">2.4. Remplir une table avec des lignes</a></span></dt><dt><span class="sect1"><a href="tutorial-select.html">2.5. Interroger une table</a></span></dt><dt><span class="sect1"><a href="tutorial-join.html">2.6. Jointures entre les tables</a></span></dt><dt><span class="sect1"><a href="tutorial-agg.html">2.7. Fonctions d'agrégat</a></span></dt><dt><span class="sect1"><a href="tutorial-update.html">2.8. Mises à jour</a></span></dt><dt><span class="sect1"><a href="tutorial-delete.html">2.9. Suppressions</a></span></dt></dl></dd><dt><span class="chapter"><a href="tutorial-advanced.html">3. Fonctionnalités avancées</a></span></dt><dd><dl><dt><span class="sect1"><a href="tutorial-advanced-intro.html">3.1. Introduction</a></span></dt><dt><span class="sect1"><a href="tutorial-views.html">3.2. Vues</a></span></dt><dt><span class="sect1"><a href="tutorial-fk.html">3.3. Clés étrangères</a></span></dt><dt><span class="sect1"><a href="tutorial-transactions.html">3.4. Transactions</a></span></dt><dt><span class="sect1"><a href="tutorial-window.html">3.5. Fonctions de fenêtrage</a></span></dt><dt><span class="sect1"><a href="tutorial-inheritance.html">3.6. Héritage</a></span></dt><dt><span class="sect1"><a href="tutorial-conclusion.html">3.7. Conclusion</a></span></dt></dl></dd></dl></div></div></div>
