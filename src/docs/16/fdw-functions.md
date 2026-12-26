<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>59.1. Fonctions d'un wrapper de données distantes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes" /><link rel="next" href="fdw-callbacks.html" title="59.2. Routines callback des wrappers de données distantes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="fdwhandler.html">Écrire un wrapper de données distantes</a></span> » <span class="breadcrumb-node">Fonctions d'un wrapper de données distantes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="fdw-callbacks.html" title="59.2. Routines callback des wrappers de données distantes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 59. Écrire un wrapper de données distantes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 59.2. Routines callback des wrappers de données distantes</td></tr></table></div><div class="sect1" id="FDW-FUNCTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">59.1. Fonctions d'un wrapper de données distantes <a href="#FDW-FUNCTIONS" class="id_link">#</a></h2></div></div></div><p>
   Le développeur d'un FDW doit écrire une fonction de gestion (handler)
   et, en option, une fonction de validation. Les deux fonctions doivent
   être écrites dans un langage compilé comme le C en utilisant
   l'interface version-1. Pour les détails sur les conventions d'appel
   et le chargement dynamique en langage C, voir <a class="xref" href="xfunc-c.html" title="38.10. Fonctions en langage C">Section 38.10</a>.
  </p><p>
   La fonction de gestion renvoie simplement une structure de pointeurs
   de fonctions callback qui seront appelées par le planificateur,
   l'exécuteur et différentes commandes de maintenance. La plupart du
   travail dans l'écriture d'une FDW se
   trouve dans l'implémentation de ces fonctions callback. La fonction
   de gestion doit être enregistrée dans
   <span class="productname">PostgreSQL</span> comme ne prenant aucun argument
   et renvoyant le pseudo-type <code class="type">fdw_handler</code>. Les fonctions
   callback sont des fonctions en C et ne sont pas visibles ou
   appelables avec du SQL. Les fonctions callback sont décrites dans
   <a class="xref" href="fdw-callbacks.html" title="59.2. Routines callback des wrappers de données distantes">Section 59.2</a>.
  </p><p>
   La fonction de validation est responsable de la validation des options
   données dans les commandes <code class="command">CREATE</code> et
   <code class="command">ALTER</code> pour son wrapper de données distantes,
   ainsi que pour les serveurs distants, les correspondances
   d'utilisateurs et les tables distants utilisant le wrapper. La
   fonction de validation doit être enregistrée comme prenant deux
   arguments : un tableau de texte contenant les options à
   valider et un OID représentant le type d'objet avec lequel les
   options sont associées. Ce dernier correspond à l'OID du catalogue système
   où sera stocké l'objet, donc
   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p><code class="literal">AttributeRelationId</code></p></li><li class="listitem"><p><code class="literal">ForeignDataWrapperRelationId</code></p></li><li class="listitem"><p><code class="literal">ForeignServerRelationId</code></p></li><li class="listitem"><p><code class="literal">ForeignTableRelationId</code></p></li><li class="listitem"><p><code class="literal">UserMappingRelationId</code></p></li></ul></div><p>
   Si aucune fonction de validation n'est fournie, les options ne sont
   pas vérifiées au moment de la création ou de la modification de
   l'objet.
  </p></div></div></body></html>