<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>1.2. Concepts architecturaux de base</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-install.html" title="1.1. Installation" /><link rel="next" href="tutorial-createdb.html" title="1.3. Création d'une base de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-start.html">Démarrage</a></span> » <span class="breadcrumb-node">Concepts architecturaux de base</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-install.html" title="1.1. Installation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-start.html" title="Chapitre 1. Démarrage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-createdb.html" title="1.3. Création d'une base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">1.1. Installation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 1.3. Création d'une base de données</td></tr></table></div><div class="sect1" id="TUTORIAL-ARCH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">1.2. Concepts architecturaux de base <a href="#TUTORIAL-ARCH" class="id_link">#</a></h2></div></div></div><p>
   Avant de continuer, vous devez connaître les bases de l'architecture
   système de <span class="productname">PostgreSQL</span>. Comprendre comment les
   parties de <span class="productname">PostgreSQL</span> interagissent entre elles
   rendra ce chapitre un peu plus clair.
  </p><p>
   Dans le jargon des bases de données, <span class="productname">PostgreSQL</span>
   utilise un modèle client/serveur. Une session
   <span class="productname">PostgreSQL</span> est le résultat de la coopération des
   processus (programmes) suivants :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Un processus serveur, qui gère les fichiers de la base de données,
      accepte les connexions à la base de la part des applications clientes et
      effectue sur la base les actions des clients.  Le programme serveur est
      appelé <code class="filename">postgres</code>.
      <a id="id-1.4.3.3.3.3.1.1.2" class="indexterm"></a>
     </p></li><li class="listitem"><p>
      L'application cliente (l'application de l'utilisateur), qui veut
      effectuer des opérations sur la base de données. Les applications
      clientes peuvent être de natures très différentes : un client peut
      être un outil texte, une application graphique, un serveur web qui
      accède à la base de données pour afficher des pages web ou un outil
      spécialisé dans la maintenance de bases de données. Certaines
      applications clientes sont fournies avec
      <span class="productname">PostgreSQL</span> ; la plupart sont développées
      par les utilisateurs.
     </p></li></ul></div><p>
  </p><p>
   Comme souvent avec les applications client/serveur, le client et le serveur
   peuvent être sur des hôtes différents.  Dans ce cas, ils communiquent à
   travers une connexion réseau TCP/IP. Vous devez garder cela à l'esprit, car
   les fichiers qui sont accessibles sur la machine cliente peuvent ne pas
   l'être (ou l'être seulement en utilisant des noms de fichiers différents)
   sur la machine exécutant le serveur de bases de données.
  </p><p>
   Le serveur <span class="productname">PostgreSQL</span> peut traiter de multiples
   connexions simultanées depuis les clients. Dans ce but, il démarre un
   nouveau processus pour chaque connexion. À ce moment, le client et le
   nouveau processus serveur communiquent sans intervention de la part du
   processus <code class="filename">postgres</code> original. Ainsi, le processus
   serveur principal s'exécute toujours, attendant de nouvelles connexions
   clientes, tandis que le client et les processus serveur associés vont et
   viennent (bien sûr, tout ceci est invisible pour l'utilisateur ; nous
   le mentionnons ici seulement par exhaustivité).
  </p></div></div></body></html>