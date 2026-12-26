<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>72.2. Implémentation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="hash-intro.html" title="72.1. Aperçu" /><link rel="next" href="storage.html" title="Chapitre 73. Stockage physique de la base de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="hash-index.html">Index Hash</a></span> » <span class="breadcrumb-node">Implémentation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="hash-intro.html" title="72.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="hash-index.html" title="Chapitre 72. Index Hash">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="storage.html" title="Chapitre 73. Stockage physique de la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">72.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 73. Stockage physique de la base de données</td></tr></table></div><div class="sect1" id="HASH-IMPLEMENTATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">72.2. Implémentation <a href="#HASH-IMPLEMENTATION" class="id_link">#</a></h2></div></div></div><p>
  Il existe quatre types de blocs dans un index hash : le bloc de
  méta-données (bloc zéro), qui contient des informations de contrôle
  allouées statiquement ; les blocs des buckets principaux  les
  blocs overflow ; et les blocs bitmap qui conservent la trace des blocs
  overflow libérés et disponibles pour réutilisation. Dans un but
  d'adressage, les blocs bitmap sont vus comme un sous-ensemble des blocs
  overflow.
 </p><p>
  À la fois le parcours de l'index et l'insertion de lignes nécessitent de
  localiser le bucket où une ligne donnée doit être située. Pour faire cela,
  nous avons besoin du nombre de buckets, de la valeur haute
  (<span class="foreignphrase"><em class="foreignphrase">highmask</em></span>) et de la valeur basse
  (<span class="foreignphrase"><em class="foreignphrase">lowmask</em></span>) partir de le bloc de
  méta-données ; néanmoins, il n'est pas souhaitable pour des raisons de
  performance d'avoir à verrouiller le bloc de méta-données à chaque fois
  qu'il est nécessaire de réaliser cette opération.
 </p><p>
  Les blocs buckets primaires et les blocs overflow sont alloués
  indépendamment car n'importe quel index pourrait avoir plus ou moins de
  blocs overflow suivant son nombre de buckets. Le code des index hash
  utilise un ensemble intéressant de règles d'adressage pour accepter un
  nombre variable de blocs overflow sans avoir à déplacer des blocs buckets
  primaires après leur création.
 </p><p>
  Chaque ligne dans la table indexée est représentée par un seul enregistrement
  dans l'index hash. Les enregistrements de l'index hash sont stockés dans
  des blocs buckets et, s'ils existent, dans des blocs overflow. Nous
  accélérons les recherches en conservant les entrées d'index de tout bloc
  d'index triées par son code de hachage, permettant ainsi l'utilisation de
  recherche binaire dans un bloc d'index. Notez néanmoins qu'il n'y a pas de
  garantie d'un ordre des codes de hachage sur plusieurs blocs d'index d'un
  bucket.
 </p><p>
  Les algorithmes de division de bucket pour étendre un index hash sont trop
  complexes pour être mentionnés ici, mais ils sont décrits dans le fichier
  <code class="filename">src/backend/access/hash/README</code>. L'algorithme de
  division est garanti contre les crashs et peut être relancé s'il ne s'est
  pas terminé correctement.
 </p></div></div></body></html>