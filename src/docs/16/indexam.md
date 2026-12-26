<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 64. Définition de l'interface des méthodes d'accès aux index</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tableam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux tables" /><link rel="next" href="index-api.html" title="64.1. Structure basique de l'API pour les index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Définition de l'interface des méthodes d'accès aux index</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tableam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux tables">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="index-api.html" title="64.1. Structure basique de l'API pour les index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 63. Définition de l'interface des méthodes d'accès aux tables </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 64.1. Structure basique de l'API pour les index</td></tr></table></div><div class="chapter" id="INDEXAM"><div class="titlepage"><div><div><h2 class="title">Chapitre 64. Définition de l'interface des méthodes d'accès aux index</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="index-api.html">64.1. Structure basique de l'API pour les index</a></span></dt><dt><span class="sect1"><a href="index-functions.html">64.2. Fonctions des méthodes d'accès aux index</a></span></dt><dt><span class="sect1"><a href="index-scanning.html">64.3. Parcours d'index</a></span></dt><dt><span class="sect1"><a href="index-locking.html">64.4. Considérations sur le verrouillage d'index</a></span></dt><dt><span class="sect1"><a href="index-unique-checks.html">64.5. Vérification de l'unicité par les index</a></span></dt><dt><span class="sect1"><a href="index-cost-estimation.html">64.6. Fonctions d'estimation des coûts d'index</a></span></dt></dl></div><a id="id-1.10.15.2" class="indexterm"></a><a id="id-1.10.15.3" class="indexterm"></a><p>
  Ce chapitre définit l'interface entre le cœur du système de
  <span class="productname">PostgreSQL</span> et les <em class="firstterm">méthodes d'accès
  aux index</em>, qui gèrent chaque type d'index. Le système principal
  ne sait rien des index en dehors de ce qui est spécifié ici. Il est donc
  possible de développer des types d'index entièrement nouveaux en écrivant du code
  supplémentaire.
 </p><p>
  Tous les index de <span class="productname">PostgreSQL</span> sont
  techniquement des <em class="firstterm">index secondaires</em> ; c'est-à-dire
  que l'index est séparé physiquement du fichier de la table qu'il décrit. Chaque index
  est stocké dans sa propre <em class="firstterm">relation</em> physique et est donc décrit
  par une entrée dans le catalogue <code class="structname">pg_class</code>. Le contenu d'un
  index est entièrement contrôlé par la méthode d'accès à l'index. En
  pratique, toutes les méthodes d'accès aux index les divisent en pages de
  taille standard de façon à utiliser le gestionnaire de stockage
  et le gestionnaire de tampon pour accéder au contenu de l'index. (De plus,
  toutes les méthodes existantes d'accès aux index utilisent la disposition
  de page standard décrite dans <a class="xref" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Section 73.6</a> et la plupart
  ont le même format pour les en-têtes de ligne de
  l'index ; mais ce ne sont pas des obligations pour toutes les méthodes d'accès.)
 </p><p>
  Dans les faits, un index est une correspondance entre certaines valeurs de données clés
  et les identifiants des lignes (<em class="firstterm">tuple identifiers</em>, ou <acronym class="acronym">TIDs</acronym>),
  dans leurs différentes versions, dans la table parente de l'index. Un TID consiste en un
  numéro de bloc et un numéro d'élément dans ce bloc (voir <a class="xref" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Section 73.6</a>). L'information est suffisante pour
  récupérer une version d'une ligne particulière à partir de la table. Les index
  n'ont pas directement connaissance de l'existence éventuelle, à cause du MVCC,
  de plusieurs versions de la même ligne logique ; pour un index, chaque ligne
  est un objet indépendant qui a besoin de sa propre entrée. En conséquence,
  la mise à jour d'une ligne crée toujours de nouvelles entrées
  dans l'index pour cette ligne, même si les valeurs de la clé ne changent pas.
  (Les <a class="link" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">lignes HOT</a>
  sont une exception ; mais les index ne s'en occupent pas).
  Les entrées d'index pour les lignes mortes sont nettoyées (par
  le VACUUM) lorsque les lignes mortes elles-même sont nettoyées.
 </p></div></div></body></html>