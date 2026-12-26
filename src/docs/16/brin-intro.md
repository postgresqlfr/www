<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>71.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="brin.html" title="Chapitre 71. Index BRIN" /><link rel="next" href="brin-builtin-opclasses.html" title="71.2. Classes d'opérateur intégrées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="brin.html">Index BRIN</a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="brin.html" title="Chapitre 71. Index BRIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="brin.html" title="Chapitre 71. Index BRIN">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="brin-builtin-opclasses.html" title="71.2. Classes d'opérateur intégrées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 71. Index BRIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 71.2. Classes d'opérateur intégrées</td></tr></table></div><div class="sect1" id="BRIN-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">71.1. Introduction <a href="#BRIN-INTRO" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="brin-intro.html#BRIN-OPERATION">71.1.1. Maintenance de l'index</a></span></dt></dl></div><p>
   <acronym class="acronym">BRIN</acronym> signifie Block Range Index, soit index par
   intervalles de bloc. <acronym class="acronym">BRIN</acronym> est conçu pour gérer de grosses
   tables dont certaines ont des colonnes ayant une corrélation naturelle avec
   leur stockage physique.
  </p><p>
   <acronym class="acronym">BRIN</acronym> fonctionne en terme d'<em class="firstterm">intervalle de blocs</em>
   (ou <span class="quote">« <span class="quote">intervalle de pages</span> »</span>).
   Un <em class="firstterm">intervalle de bloc</em> est un
   groupe de blocs physiquement adjacents dans la table ; Pour chaque
   gamme de bloc, un résumé des informations est stocké par l'index. Un exemple
   courant est une table avec une colonne date, contenant les références des
   ventes d'un magasin. Chaque commande y serait enregistrée chronologiquement.
   Dans la plupart des cas, les données seront donc insérées dans le même ordre
   où elles apparaîtront par la suite. De la même manière, une table, avec une
   colonne code postal, pourrait avoir tous les codes d'une même ville
   rassemblés naturellement au même endroit.
  </p><p>
   Les index <acronym class="acronym">BRIN</acronym> peuvent répondre à des requêtes via un
   parcours d'index bitmap classique, et retourneront toutes les lignes de
   toutes les pages dans chaque intervalle si le résumé des informations
   contenues dans l'index est cohérent avec les conditions de la requête.
   L'exécuteur de la requête doit revérifier ces lignes et annuler celles qui
   ne répondent pas aux conditions initiales de la requête. En d'autres termes,
   on parle d'index à perte (<span class="foreignphrase"><em class="foreignphrase">lossy</em></span>). Comme
   l'index <acronym class="acronym">BRIN</acronym> est un petit index, parcourir cet index
   ajoute une légère surcharge par rapport à un parcours séquentiel mais permet
   d'éviter de parcourir des grandes parties de la table où on sait qu'on ne
   trouvera pas de lignes à remonter.
  </p><p>
   Les données spécifiques qu'un index <acronym class="acronym">BRIN</acronym> va stocker, de
   même que les requêtes spécifiques auquel l'index va pouvoir répondre
   dépendent de la classe d'opérateurs choisie pour chaque colonne de l'index.
   Les types de données possédant un ordre de tri linéaire peuvent utiliser une
   classe d'opérateurs qui ne conserve que la valeur minimale et la valeur
   maximale dans chaque intervalle de bloc. Par exemple, un type géométrique
   peut stocker une <span class="foreignphrase"><em class="foreignphrase">bounding box</em></span> pour tous les
   objets de l'intervalle de bloc.
  </p><p>
   La taille de l'intervalle de bloc est déterminée à la création de l'index
   par le paramètre <code class="literal">pages_per_range</code> Le nombre des entrées de
   l'index sera égal à la taille de la relation en page, divisée par la valeur
   sélectionnée dans <code class="literal">pages_per_range</code>. De ce fait, plus ce
   nombre est bas, plus l'index sera volumineux (il y a plus d'entrées d'index
   à stocker) mais, en même temps, le résumé des informations stockées pourra
   être plus précis, et un nombre plus important de blocs de données pourront
   être ignorés pendant le parcours d'index.
  </p><div class="sect2" id="BRIN-OPERATION"><div class="titlepage"><div><div><h3 class="title">71.1.1. Maintenance de l'index <a href="#BRIN-OPERATION" class="id_link">#</a></h3></div></div></div><p>
    Lors de la création de l'index, toutes les pages de la table sont
    parcourues et un résumé des lignes de l'index est créé pour chaque
    intervalle, incluant certainement aussi un intervalle incomplet à la fin.
    Lors de l'ajout de nouvelles données dans des pages déjà incluses dans des
    résumés, cela va entraîner la mise à jour du résumé, avec les informations
    sur les nouvelles lignes insérées.
    Lorsqu'une nouvelle page est créée et qu'elle ne correspond à aucun des
    derniers intervalles résumés, l'intervalle auquel appartient la nouvelle
    page n'acquiert pas automatiquement un résumé ; ces lignes restent sans
    résumé jusqu'à ce qu'une exécution de résumé soit demandée plus tard, créant
    ainsi le résumé initial pour cet intervalle.
   </p><p>
    Il existe plusieurs façons de déclencher le résumé initial d'un intervalle
    de blocs. Si la table est traitée par VACUUM, soit manuellement soit par
    l'<a class="link" href="routine-vacuuming.html#AUTOVACUUM" title="25.1.6. Le démon auto-vacuum">autovacuum</a>, tous les intervalles de
    blocs existants non résumés sont résumés. De plus, si le paramètre <a class="xref" href="sql-createindex.html#INDEX-RELOPTION-AUTOSUMMARIZE">autosummarize</a> de l'index est activé, ce qui
    n'est pas le cas par défaut, à chaque fois que l'autovacuum est exécuté dans
    cette base, le résumé surviendra pour tous les intervalles de blocs non
    résumés qui ont été remplis, que la table elle-même soit traitée par
    l'autovacuum ou pas ; voir ci-dessous.
   </p><p>
    Dernièrement, les fonctions suivantes peuvent être utilisées :
    </p><table border="0" summary="Simple list" class="simplelist"><tr><td>
      <code class="function">brin_summarize_new_values(regclass)</code>
      qui résume tous les blocs sans résumé ;
     </td></tr><tr><td>
      <code class="function">brin_summarize_range(regclass, bigint)</code>
      qui résume seulement l'intervalle contenant le bloc donné
      s'il n'est pas résumé.
     </td></tr></table><p>
   </p><p>
    Quand le résumé automatique est activé, une requête est envoyée à
    l'<code class="literal">autovacuum</code> pour exécuter un résumé cible pour un
    intervalle de bloc quand une insertion est détecté pour le premier élément
    du premier bloc du prochain intervalle de bloc, opération à réaliser la
    prochaine fois qu'un autovacuum worker finit son exécution dans la même
    base. Si la queue des demandes est remplie, la demande n'est pas
    enregistrée et un message est enregistré dans les traces du serveur :
    </p><pre class="screen">
 LOG:  request for BRIN range summarization for index "brin_wi_idx" page 128 was not recorded
    </pre><p>
    Quand cela arrive, l'intervalle restera non résumé jusqu'à la prochaine
    exécution d'un vacuum standard sur la table ou jusqu'à ce qu'une des
    fonctions mentionnées ci-dessus soit appelée.
   </p><p>
    Inversement, un intervalle peut se voir supprimer son résumé avec la
    fonction <code class="function">brin_desummarize_range(regclass, bigint)</code>, qui
    est utile quand l'enregistrement de l'index n'est plus une très bonne
    représentation car les valeurs existantes ont changées. Voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-INDEX" title="9.27.8. Fonctions de maintenance des index">Section 9.27.8</a> pour les détails.
   </p></div></div></div></body></html>