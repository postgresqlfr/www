<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>73.4. Carte de visibilité</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="storage-fsm.html" title="73.3. Carte des espaces libres" /><link rel="next" href="storage-init.html" title="73.5. Fichier d'initialisation" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Carte de visibilité</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="storage-fsm.html" title="73.3. Carte des espaces libres">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="storage.html" title="Chapitre 73. Stockage physique de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="storage-init.html" title="73.5. Fichier d'initialisation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">73.3. Carte des espaces libres </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 73.5. Fichier d'initialisation</td></tr></table></div><div class="sect1" id="STORAGE-VM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">73.4. Carte de visibilité <a href="#STORAGE-VM" class="id_link">#</a></h2></div></div></div><a id="id-1.10.24.6.2" class="indexterm"></a><a id="id-1.10.24.6.3" class="indexterm"></a><p>
   Chaque relation a une carte de visibilité (<acronym class="acronym">VM</acronym> acronyme de
   <span class="foreignphrase"><em class="foreignphrase">Visibility Map</em></span>) pour garder trace des pages
   contenant seulement des lignes connues pour être visibles par toutes les
   transactions actives ; elle conserve aussi la liste des blocs contenant
   uniquement des lignes gelées. Elle est stockée en dehors du fichier de données dans
   un fichier séparé nommé suivant le numéro relfilenode de la relation, auquel
   est ajouté le suffixe <code class="literal">_vm</code>. Par exemple, si le relfilenode
   de la relation est 12345, la VM est stockée dans un fichier appelé
   <code class="filename">12345_vm</code>, dans le même répertoire que celui du fichier
   de données. Notez que les index n'ont pas de VM.
  </p><p>
   La carte de visibilité enregistre deux bits pour chaque bloc de la table.
   Le premier bit, s'il vaut 1, indique si le bloc associé ne contient
   que des enregistrements visibles ou, pour le dire autrement, si le bloc ne
   contient aucune ligne devait être nettoyée par un VACUUM. Cette information
   peut aussi être utilisée par les <a class="link" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants"><em class="firstterm">parcours d'index
     seul</em></a> pour répondre à des requêtes n'utilisant que les
   informations stockées dans les entrées de l'index. Le deuxième bit, s'il vaut 1,
     signifie que toutes les lignes du bloc associé ont été gelées.
   Cela signifie que même un vacuum anti-wraparound n'a pas besoin de traiter ce bloc.
  </p><p>
   Chaque fois qu'un bit est à 1, la condition est vraie à coup sûr. Par contre,
   dans le cas contraire, la condition peut être vraie comme fausse. Les bits de la
   carte de visibilité ne sont initialisés que par le VACUUM, mais sont
   désinitialisés par toutes opérations de modification des données sur une page.
  </p><p>
   Le module <a class="xref" href="pgvisibility.html" title="F.36. pg_visibility -- informations et outils sur la carte de visibilité">pg_visibility</a> peut être utilisé pour examiner les
   informations enregistrées dans la carte de visibilité.
  </p></div></div></body></html>