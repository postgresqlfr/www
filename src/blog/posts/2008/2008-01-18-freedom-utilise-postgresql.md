---
layout: post
title: "Freedom utilise PostgreSQL"
author: "SAS"
categories: [Dans les bacs]
redirect_from: "index.php?post/drupal/270"
date: 2008-01-18
---


<p><a href="http://www.freedom-ecm.org">Freedom</a> (pour <em>free document management</em>) est un <strong>ECM</strong> sous licence GPL, développé en <strong>PHP</strong> et s'appuyant sur une base de donnée <a href="http://www.postgresql.org">PostgreSQL</a>.</p>

<p>

Il autorise la structuration de tout type d'information et la création rapide d'applications collaboratives par simple définition du modèle de données, du modèle de droit et du modèle de circulation de l'information.

</p>

<!--more-->


<p>L'avantage de <strong>freedom</strong> est de permettre cette structuration simplement et rapidement par paramétrage, sans nécessiter la moindre ligne de code. Il reste tout de même possible de créer ses propres interfaces et de coupler <strong>freedom</strong> avec d'autres applications, par l'utilisation des <strong>API SOAP</strong>, <strong>PHP</strong> et <strong>AJAX</strong>.

</p>

<p>

Pour <strong>freedom</strong>, un document est constitué de <strong>métadonnées</strong> (attributs) sans qu'il y ait nécessairement de fichier numérisé associé. Les documents présentant les mêmes attributs sont regroupés au sein de classes de documents (appelées Familles de documents).</p>

<p> Outre les fonctions de <strong>GED</strong> (<em>Gestion Electronique de Documents</em>) (acquisition, taxonomie, versionnement, recherche...) et de <strong>BPM</strong>, <strong>freedom</strong> intègre un espace partagé pour l'échange de fichiers (un partage de fichier amélioré), un agenda partagé, une base contact interne ou à coupler avec un LDAP/AD externe. Ces trois applications ont été développées avec l'environnement de développement freedom.

</p>

<p>

Freedom a choisit la base de données <a href="http://www.postgresql.org">PostgreSQL</a> dès sa conception (en 2004) car <a href="http://www.postgresql.org">PostgreSQL</a> était le SGBD promettant la meilleure absorption de charge et le plus respectueux des normes SQL. Les optimisations apportées alors à <a href="http://www.postgresql.org">PostgreSQL</a> ont permis de palier la lenteur des accès. Aujourd'hui la puissance de la v8.2 de <a href="http://www.postgresql.org">PostgreSQL</a> conforte encore freedom dans son choix.</p>

<p> C'est pourquoi un travail est aujourd'hui mené pour optimiser encore plus la sécurité. Anakeen (éditeur de freedom) est bien entendu ouverte aux contributions de tout type.

</p>

<strong><p>Vous pourrez discuter avec des experts freedom sur le site PostgreSQLFr lors du salon <a hrep="http://www.freedom-ecm.org/doku.php">SolutionsLinux</a>, les 29 et 30 janvier de 15h à 16h.</p>

</strong>