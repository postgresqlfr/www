<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>67.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="btree.html" title="Chapitre 67. Index B-Tree" /><link rel="next" href="btree-behavior.html" title="67.2. Comportement des classes d'opérateur B-Tree" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="btree.html">Index B-Tree</a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="btree.html" title="Chapitre 67. Index B-Tree">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="btree.html" title="Chapitre 67. Index B-Tree">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="btree-behavior.html" title="67.2. Comportement des classes d'opérateur B-Tree">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 67. Index B-Tree </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 67.2. Comportement des classes d'opérateur B-Tree</td></tr></table></div><div class="sect1" id="BTREE-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">67.1. Introduction <a href="#BTREE-INTRO" class="id_link">#</a></h2></div></div></div><p>
   <span class="productname">PostgreSQL</span> inclut une implémentation de la
   structure standard d'index <acronym class="acronym">btree</acronym>
   (<span class="foreignphrase"><em class="foreignphrase">multi-way balanced tree</em></span>) N'importe quel
   type de données pouvant être trié dans un ordre linéaire clairement défini
   peut être indexé par un index btree. La seule limitation est qu'une entrée
   d'index ne peut dépasser approximativement un tiers de page (après la
   compression TOAST si cela est possible).
  </p><p>
   Puisque chaque classe d'opérateur btree impose un ordre de tri sur son type
   de données, les classes d'opérateur btree (ou, en réalité, les familles
   d'opérateur) ont finies par être utilisées par
   <span class="productname">PostgreSQL</span> comme représentation et connaissance
   générale des sémantiques de tri. En conséquence, elles ont acquis certaines
   fonctionnalités qui vont au delà de ce qui serait nécessaire pour
   simplement supporter les index btree, et des parties du systèmes qui sont
   éloignées des méthodes d'accès btree les utilisant.
  </p></div></div></body></html>