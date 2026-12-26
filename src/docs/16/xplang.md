<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 42. Langages de procédures</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="rules-triggers.html" title="41.7. Règles contre triggers" /><link rel="next" href="xplang-install.html" title="42.1. Installation des langages de procédures" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Langages de procédures</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="rules-triggers.html" title="41.7. Règles contre triggers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xplang-install.html" title="42.1. Installation des langages de procédures">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">41.7. Règles contre triggers </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 42.1. Installation des langages de procédures</td></tr></table></div><div class="chapter" id="XPLANG"><div class="titlepage"><div><div><h2 class="title">Chapitre 42. Langages de procédures</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="xplang-install.html">42.1. Installation des langages de procédures</a></span></dt></dl></div><a id="id-1.8.7.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> permet l'écriture de
  fonctions et de procédures dans des langages différents du SQL et du C. Ces
  autres langages sont appelés génériquement des
  <em class="firstterm">langages de procédures</em> (<acronym class="acronym">LP</acronym>,
  <acronym class="acronym">PL</acronym> en anglais).
  Le serveur ne possède pas d'interpréteur interne des fonctions écrites dans
  un langage de procédures. La tâche est donc dévolue à un gestionnaire
  particulier qui, lui, connait les détails du langage. Le gestionnaire peut
  prendre en charge le travail de découpage, d'analyse syntaxique, d'exécution,
  etc., ou simplement servir de <span class="quote">« <span class="quote">colle</span> »</span> entre
  <span class="productname">PostgreSQL</span> et une implémentation existante d'un
  langage de programmation. Le gestionnaire est lui-même une fonction en
  langage C compilée dans une bibliothèque partagée et chargée à la demande,
  comme toute autre fonction C.
 </p><p>
  Il existe à ce jour quatre langages de procédures dans la
  distribution standard de <span class="productname">PostgreSQL</span> :
  <span class="application">PL/pgSQL</span> (<a class="xref" href="plpgsql.html" title="Chapitre 43. PL/pgSQL -- Langage de procédures SQL">Chapitre 43</a>),
  <span class="application">PL/Tcl</span> (<a class="xref" href="pltcl.html" title="Chapitre 44. PL/Tcl -- Langage de procédures Tcl">Chapitre 44</a>),
  <span class="application">PL/Perl</span> (<a class="xref" href="plperl.html" title="Chapitre 45. PL/Perl -- Langage de procédures Perl">Chapitre 45</a>) et
  <span class="application">PL/Python</span> (<a class="xref" href="plpython.html" title="Chapitre 46. PL/Python -- Langage de procédures Python">Chapitre 46</a>).
 </p><p>
  Il existe d'autres langages de procédures qui ne sont pas inclus dans la
  distribution principale. L'<a class="xref" href="external-projects.html" title="Annexe H. Projets externes">Annexe H</a> propose des
  pistes pour les trouver. De plus, d'autres langages peuvent être définis
  par les utilisateurs. Les bases de développement d'un nouveau langage de
  procédures sont couvertes dans le <a class="xref" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Chapitre 58</a>.
 </p></div></div></body></html>