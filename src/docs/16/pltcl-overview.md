<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.1. Aperçu</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl.html" title="Chapitre 44. PL/Tcl -- Langage de procédures Tcl" /><link rel="next" href="pltcl-functions.html" title="44.2. Fonctions et arguments PL/Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Aperçu</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-functions.html" title="44.2. Fonctions et arguments PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 44. PL/Tcl  --  Langage de procédures Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.2. Fonctions et arguments PL/Tcl</td></tr></table></div><div class="sect1" id="PLTCL-OVERVIEW"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.1. Aperçu <a href="#PLTCL-OVERVIEW" class="id_link">#</a></h2></div></div></div><p>
   PL/Tcl offre un grand nombre de fonctionnalités qu'un codeur de
   fonctions dispose avec le langage C, avec quelques restrictions
   et couplé à de puissantes bibliothèques de traitement de chaînes de caractères
   disponibles pour Tcl.
  </p><p>
   Une <span class="emphasis"><em>bonne</em></span> restriction est que tout est exécuté dans
   le contexte de l'interpréteur Tcl.
   En plus de l'ensemble sûr de commandes limitées de Tcl, seules quelques
   commandes sont disponibles pour accéder à la base via SPI et pour envoyer
   des messages via <code class="function">elog()</code>. PL/Tcl ne fournit aucun
   moyen pour accéder aux internes du serveur de bases ou pour gagner un accès
   au niveau système d'exploitation avec les droits du processus serveur
   <span class="productname">PostgreSQL</span> comme le fait une fonction C. Du coup,
   les utilisateurs de la base, sans droits, peuvent utiliser ce langage en
   toute confiance ; il ne leur donne pas une autorité illimitée.
  </p><p>
   L'autre restriction d'implémentation est que les fonctions Tcl ne peuvent
   pas être utilisées pour créer des fonctions d'entrées/sorties pour les
   nouveaux types de données.
  </p><p>
   Quelques fois, il est préférable d'écrire des fonctions Tcl non
   restreintes par le Tcl sûr. Par exemple, vous pourriez vouloir une fonction
   Tcl pour envoyer un courrier électronique. Pour gérer ces cas, il existe une
   variante de <span class="application">PL/Tcl</span> appelée <code class="literal">PL/TclU</code> (Tcl non
   accrédité). C'est exactement le même langage sauf qu'un interpréteur Tcl
   complet est utilisé. <span class="emphasis"><em>Si <span class="application">PL/TclU</span> est utilisé, il
    doit être installé comme langage de procédures non accrédité</em></span> de
   façon à ce que seuls les superutilisateurs de la base de données puissent
   créer des fonctions avec lui. Le codeur d'une fonction
   <span class="application">PL/TclU</span> doit faire attention au fait que la fonction ne
   pourra pas être utilisé pour faire autre chose que son but initial, car il
   sera possible de faire tout ce qu'un administrateur de la base de données
   peut faire.
  </p><p>
   Le code de l'objet partagé pour les gestionnaires d'appel <span class="application">PL/Tcl</span> et
   <span class="application">PL/TclU</span> est automatiquement construit et installé dans le
   répertoire des bibliothèques de <span class="productname">PostgreSQL</span> si le
   support de Tcl est spécifié dans l'étape de configuration de la procédure
   d'installation. Pour installer <span class="application">PL/Tcl</span> et/ou
   <span class="application">PL/TclU</span> dans une base de données particulière,
   utilisez la commande <code class="command">CREATE EXTENSION</code>, par exemple
   <code class="literal">CREATE EXTENSION pltcl</code> ou
   <code class="literal">CREATE EXTENSION pltclu</code>.
  </p></div></div></body></html>