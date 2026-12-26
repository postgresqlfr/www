<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 63. Définition de l'interface des méthodes d'accès aux tables</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="geqo-biblio.html" title="62.4. Lectures supplémentaires" /><link rel="next" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Définition de l'interface des méthodes d'accès aux tables</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="geqo-biblio.html" title="62.4. Lectures supplémentaires">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">62.4. Lectures supplémentaires </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 64. Définition de l'interface des méthodes d'accès aux index</td></tr></table></div><div class="chapter" id="TABLEAM"><div class="titlepage"><div><div><h2 class="title">Chapitre 63. Définition de l'interface des méthodes d'accès aux tables</h2></div></div></div><a id="id-1.10.14.2" class="indexterm"></a><a id="id-1.10.14.3" class="indexterm"></a><p>
  Ce chapitre explique l'interface entre le système
  <span class="productname">PostgreSQL</span> et les <em class="firstterm">méthodes d'accès aux
   tables</em>, qui gèrent le stockage des tables. Le cœur du système
  connaît très peu de choses sur ces méthodes d'accès en dehors de ce qui est
  spécifié ici, donc il est possible de développer de nouvelles méthodes
  d'accès en écrivant un code supplémentaire.
 </p><p>
  Chaque méthode d'accès aux tables est décrite par une ligne dans le
  catalogue système <a class="link" href="catalog-pg-am.html" title="53.3. pg_am"><code class="structname">pg_am</code></a>.
  L'enregistrement dans <code class="structname">pg_am</code> précise un nom et une
  <em class="firstterm">fonction de gestion</em> pour la méthode d'accès à la
  table. Ces enregistrements peuvent être créés et supprimés en utilisant les
  commandes SQL <a class="xref" href="sql-create-access-method.html" title="CREATE ACCESS METHOD"><span class="refentrytitle">CREATE ACCESS METHOD</span></a> et <a class="xref" href="sql-drop-access-method.html" title="DROP ACCESS METHOD"><span class="refentrytitle">DROP ACCESS METHOD</span></a>.
 </p><p>
  Une fonction de gestion de la méthode d'accès aux tables doit être déclarée
  comme acceptant un seul argument de type <code class="type">internal</code> et doit
  renvoyer le pseudo-type <code class="type">table_am_handler</code>. L'argument est une
  valeur bateau qui sert simplement à empêcher l'appel de fonctions de gestion
  à partir de simples commandes SQL.

  Le résultat de la fonction doit être un pointeur vers une structure de type
  <code class="structname">TableAmRoutine</code>, qui contient tout ce que le cœur du
  moteur a besoin de savoir pour utiliser la méthode d'accès aux tables. La
  valeur de retour doit avoir une durée de vie valable pour toute la durée
  d'exécution du serveur, ce qui se fait habituellement en la définissant
  comme une variable de type <code class="literal">static const</code> de façon globale.
  La structure <code class="structname">TableAmRoutine</code>, aussi appelée
  <em class="firstterm">structure API</em> de la méthode d'accès, définit le
  comportement de la méthode d'accès en utilisant des callbacks. Ces callbacks
  sont des pointeurs vers des fonctions C et ne sont pas visibles ou
  appelables au niveau du langage SQL. Tous les callbacks et leurs
  comportements sont définis dans la structure
  <code class="structname">TableAmRoutine</code> (avec des commentaires dans le
  structure définissant les prérequis des callbacks). La plupart des callbacks
  ont des fonctions wrapper, documentées du point de vue de l'utilisateur
  (plutôt que de l'implémenteur) de la méthode d'accès aux tables. Pour les
  détails, voir le fichier <a class="ulink" href="https://git.postgresql.org/gitweb/?p=postgresql.git;a=blob;f=src/include/access/tableam.h;hb=head" target="_top">
   <code class="filename">src/include/access/tableam.h</code></a>.
 </p><p>
  Pour implémenter une méthode d'accès, un implémenteur aura habituellement
  besoin d'implémenter un type spécifique AM de ligne (voir <a class="ulink" href="https://git.postgresql.org/gitweb/?p=postgresql.git;a=blob;f=src/include/executor/tuptable.h;hb=head" target="_top">
   <code class="filename">src/include/executor/tuptable.h</code></a>), qui permet à
  du code en dehors de la méthode d'accès de détenir des références sur les
  lignes de l'AM, et d'accéder aux colonnes de la ligne.
 </p><p>
  Actuellement, la façon dont un AM enregisrre les données est très peu
  contrainte. Par exemple, il est possible, mais non requis, d'utiliser le
  cache disque de PostgreSQL. Au cas où il est utilisé, il est sensé
  d'utiliser la disposition standard d'une page de
  <span class="productname">PostgreSQL</span> comme décrit dans <a class="xref" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Section 73.6</a>.
 </p><p>
  Une importante contrainte de l'API de méthode d'accès aux tables est
  qu'actuellement, si l'AM veut accepter les modifications et/ou les index, il
  est nécessaire que chaque ligne ait un identifiant de ligne
  (<acronym class="acronym">TID</acronym>) consistant en un numéro de bloc et un numéro
  d'enregistrement (voir aussi <a class="xref" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Section 73.6</a>). IL
  n'est pas strictement nécessaire que les sous-parties des
  <acronym class="acronym">TIDs</acronym> aient cette même signification, avoir un
  <code class="literal">heap</code>, mais si le support de parcours de bitmap est
  souhaité (c'est optionnel), le numéro de bloc doit fournir une localisation.
 </p><p>
  Pour la sécurité des données, un AM doit utiliser les <a class="link" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><acronym class="acronym">WAL</acronym></a> de PostgreSQL ou une
  implémentation personnalisée. Si les <acronym class="acronym">WAL</acronym> sont choisis, des
  <a class="link" href="generic-wal.html" title="Chapitre 65. Enregistrements génériques des journaux de transactions">enregistrements génériques des WAL</a> peuvent
  être utilisés. Vous pouvez aussi implémenter un nouveau type d'enregistrements
  <acronym class="acronym">WAL</acronym> (voir <a class="link" href="custom-rmgr.html" title="Chapitre 66. Gestionnaires de ressources WAL personnalisées">Gestionnaire
  personnalisé de ressources WAL</a>).
 </p><p>
  Pour implémenter le support transactionnel d'une façon qui permet à
  différentes méthodes d'accès aux tables d'être accédées dans une seule
  transaction, il est généralement nécessaire d'intégrer ce qui se trouve dans
  <code class="filename">src/backend/access/transam/xlog.c</code>.
 </p><p>
  Tout développeur d'une nouvelle <code class="literal">méthode d'accès aux
   tables</code> peut se référer à l'implémentation existante de
  <code class="literal">heap</code> dans
  <code class="filename">src/backend/access/heap/heapam_handler.c</code> pour les
  détails de son implémentation.
 </p></div></div></body></html>