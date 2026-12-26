<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>70.5. Conseils et astuces sur GIN</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="gin-implementation.html" title="70.4. Implantation" /><link rel="next" href="gin-limit.html" title="70.6. Limitations" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Conseils et astuces sur GIN</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gin-implementation.html" title="70.4. Implantation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gin.html" title="Chapitre 70. Index GIN">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gin-limit.html" title="70.6. Limitations">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">70.4. Implantation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 70.6. Limitations</td></tr></table></div><div class="sect1" id="GIN-TIPS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">70.5. Conseils et astuces sur GIN <a href="#GIN-TIPS" class="id_link">#</a></h2></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">Création vs insertion</span></dt><dd><p>
      L'insertion dans un index <acronym class="acronym">GIN</acronym> peut être lente du fait
      de la probabilité d'insertion de nombreuses clés pour chaque élément.
      C'est pourquoi, pour les chargements massifs dans une table, il est
      conseillé de supprimer l'index GIN et de le re-créer après le
      chargement.
     </p><p>
      Quand <code class="literal">fastupdate</code> est activé pour
      <acronym class="acronym">GIN</acronym>(voir <a class="xref" href="gin-implementation.html#GIN-FAST-UPDATE" title="70.4.1. Technique GIN de mise à jour rapide">Section 70.4.1</a> pour les
      détails), la pénalité est moindre que quand il n'est pas activé. Mais
      pour les très grosses mises à jour, il peut toujours être plus efficace
      de détruire et recréer l'index.
     </p></dd><dt><span class="term"><a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a></span></dt><dd><p>
      Le temps de construction d'un index <acronym class="acronym">GIN</acronym> dépend
      grandement du paramètre <code class="varname">maintenance_work_mem</code> ;
      il est contre-productif de limiter la mémoire de travail lors de la
      création d'un index.
     </p></dd><dt><span class="term"><a class="xref" href="runtime-config-client.html#GUC-GIN-PENDING-LIST-LIMIT">gin_pending_list_limit</a></span></dt><dd><p>
      Durant une série d'insertions dans un index <acronym class="acronym">GIN</acronym>
      existant pour lequel l'option <code class="literal">fastupdate</code> est activé,
      le système nettoiera la liste d'entrées en attente dès qu'elle
      deviendra plus grosse que la limite indiquée par
      <code class="varname">gin_pending_list_limit</code>. Afin d'éviter des
      fluctuations mesurables de temps de réponse, il est souhaitable d'avoir
      un nettoyage de la liste d'attente en arrière-plan (c'est-à-dire via
      autovacuum). Les opérations de nettoyage en avant-plan peuvent être
      évitées en augmentant <code class="varname">gin_pending_list_limit</code> ou en
      rendant le processus autovacuum plus aggressif. Toutefois, augmenter la
      limite de l'opération de nettoyage implique que si un nettoyage en
      avant-plan se produit, il prendra encore plus de temps.
     </p><p>
      <code class="varname">gin_pending_list_limit</code> peut être surchargé sur
      certains index en modifiant les paramètres de stockage, ce qui permet à
      chaque index d'avoir sa propre limite de nettoyage. Par exemple, il est
      possible d'augmenter la limite uniquement pour un index GIN fortement
      mis à jour ou de la diminuer dans le cas contraire.
     </p></dd><dt><span class="term"><a class="xref" href="runtime-config-client.html#GUC-GIN-FUZZY-SEARCH-LIMIT">gin_fuzzy_search_limit</a></span></dt><dd><p>
      La raison principale qui a poussé le développement des index
      <acronym class="acronym">GIN</acronym> a été la volonté d'ajouter les recherches plein
      texte dans <span class="productname">PostgreSQL</span> et il arrive
      fréquemment qu'une recherche de ce type renvoie un ensemble volumineux
      de résultats. Cela arrive d'autant plus fréquemment que la requête
      contient des mots très fréquents, auquel cas l'ensemble de résultats
      n'est même pas utile. Puisque la lecture des lignes sur disque et leur
      tri prend beaucoup de temps, cette situation est inacceptable en
      production. (La recherche dans l'index est, elle, très rapide.)
     </p><p>
      Pour faciliter l'exécution contrôlée de telles requêtes,
      <acronym class="acronym">GIN</acronym> dispose d'une limite supérieure souple
      configurable du nombre de lignes renvoyées, le paramètre de
      configuration <code class="varname">gin_fuzzy_search_limit</code>. Par défaut, il
      est positionné à 0 (c'est-à-dire sans limite). Si une limite différente
      de 0 est choisie, alors l'ensemble renvoyé est un sous-ensemble du
      résultat complet, choisi aléatoirement.
     </p><p>
      <span class="quote">« <span class="quote">Souple</span> »</span> signifie que le nombre réel de résultats renvoyés
      peut différer légèrement de la limite indiquée, en fonction de la
      requête et de la qualité du générateur de nombres aléatoires du
      système.
     </p><p>
      D'expérience, des valeurs de l'ordre de quelques milliers
      (5000  --  20000) fonctionnent bien.
     </p></dd></dl></div></div></div></body></html>