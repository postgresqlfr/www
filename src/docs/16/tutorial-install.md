<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>1.1. Installation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-start.html" title="Chapitre 1. Démarrage" /><link rel="next" href="tutorial-arch.html" title="1.2. Concepts architecturaux de base" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-start.html">Démarrage</a></span> » <span class="breadcrumb-node">Installation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-start.html" title="Chapitre 1. Démarrage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-start.html" title="Chapitre 1. Démarrage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-arch.html" title="1.2. Concepts architecturaux de base">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 1. Démarrage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 1.2. Concepts architecturaux de base</td></tr></table></div><div class="sect1" id="TUTORIAL-INSTALL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">1.1. Installation <a href="#TUTORIAL-INSTALL" class="id_link">#</a></h2></div></div></div><p>
   Avant de pouvoir utiliser <span class="productname">PostgreSQL</span>,
   vous devez l'installer. Il est possible que
   <span class="productname">PostgreSQL</span> soit déjà installé dans votre
   environnement, soit parce qu'il est inclus dans votre distribution, soit
   parce que votre administrateur système s'en est chargé. Dans ce cas, vous
   devriez obtenir les informations nécessaires pour accéder à
   <span class="productname">PostgreSQL</span> dans la documentation de votre
   distribution ou de la part de votre administrateur.
  </p><p>
   Si vous n'êtes pas sûr que <span class="productname">PostgreSQL</span> soit déjà
   disponible ou que vous puissiez l'utiliser pour vos tests, vous avez la
   possibilité de l'installer vous-même. Le faire n'est pas difficile et peut
   être un bon exercice. <span class="productname">PostgreSQL</span> peut être
   installé par n'importe quel utilisateur sans droit particulier. Aucun accès
   administrateur (<span class="systemitem">root</span>) n'est requis.
  </p><p>
   Si vous installez <span class="productname">PostgreSQL</span> vous-même,
   référez-vous au <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>, pour les instructions sur
   l'installation, puis revenez à ce guide quand l'installation est terminée.
   Nous vous conseillons de suivre attentivement la section sur la
   configuration des variables d'environnement appropriées.
  </p><p>
   Si votre administrateur n'a pas fait une installation par défaut, vous
   pouvez avoir à effectuer un paramétrage supplémentaire. Par exemple, si le
   serveur de bases de données est une machine distante, vous aurez besoin de
   configurer la variable d'environnement <code class="envar">PGHOST</code> avec le nom du
   serveur de bases de données. Il sera aussi peut-être nécessaire de
   configurer la variable d'environnement <code class="envar">PGPORT</code>. La démarche
   est la suivante : si vous essayez de démarrer un programme et qu'il se
   plaint de ne pas pouvoir se connecter à la base de données, vous devez
   consulter votre administrateur ou, si c'est vous, la documentation pour
   être sûr que votre environnement est correctement paramétré. Si vous n'avez
   pas compris le paragraphe précédent, lisez donc la prochaine section.
  </p></div></div></body></html>