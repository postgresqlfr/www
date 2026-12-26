<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>52.4. Système de règles de PostgreSQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="parser-stage.html" title="52.3. Étape d'analyse" /><link rel="next" href="planner-optimizer.html" title="52.5. Planificateur/Optimiseur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Système de règles de <span class="productname">PostgreSQL</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="parser-stage.html" title="52.3. Étape d'analyse">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="planner-optimizer.html" title="52.5. Planificateur/Optimiseur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.3. Étape d'analyse </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.5. Planificateur/Optimiseur</td></tr></table></div><div class="sect1" id="RULE-SYSTEM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">52.4. Système de règles de <span class="productname">PostgreSQL</span> <a href="#RULE-SYSTEM" class="id_link">#</a></h2></div></div></div><p>
   <span class="productname">PostgreSQL</span> supporte un puissant
   <em class="firstterm">système de règles</em> pour la spécification des
   <em class="firstterm">vues</em> et des <em class="firstterm">mises à jour de
    vues</em> ambiguës. À l'origine, le système de règles de
   <span class="productname">PostgreSQL</span> était constitué de deux
   implantations :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      la première, qui fonctionnait au <em class="firstterm">niveau des
       lignes</em>, était implémentée profondément dans
      l'<em class="firstterm">exécuteur</em>. Le système de règles était appelé
      à chaque fois qu'il fallait accéder une ligne individuelle. Cette
      implantation a été supprimée en 1995 quand la dernière version
      officielle du projet <span class="productname">Berkeley Postgres</span> a été
      transformée en <span class="productname">Postgres95</span> ;
     </p></li><li class="listitem"><p>
      la deuxième implantation du système de règles est une technique appelée
      <em class="firstterm">réécriture de requêtes</em>. Le <em class="firstterm">système
       de réécriture</em> est un module qui existe entre
      l'<em class="firstterm">étape d'analyse</em> et le
      <em class="firstterm">planificateur/optimiseur</em>. Cette technique est
      toujours implémentée.
     </p></li></ul></div><p>
  </p><p>
   Le système de réécriture de requêtes est vu plus en détails dans le
   <a class="xref" href="rules.html" title="Chapitre 41. Système de règles">Chapitre 41</a>. Il n'est donc pas nécessaire d'en parler ici.
   Il convient simplement d'indiquer qu'à la fois l'entrée et la sortie du système
   sont des arbres de requêtes. C'est-à-dire qu'il n'y a pas de changement
   dans la représentation ou le niveau de détail sémantique des arbres. La
   réécriture peut être imaginée comme une forme d'expansion de macro.
  </p></div></div></body></html>