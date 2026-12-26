<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>62.3. Optimisation génétique des requêtes (GEQO) dans PostgreSQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="geqo-intro2.html" title="62.2. Algorithmes génétiques" /><link rel="next" href="geqo-biblio.html" title="62.4. Lectures supplémentaires" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="geqo.html">Optimiseur génétique de requêtes
  (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>)</a></span> » <span class="breadcrumb-node">Optimisation génétique des requêtes (<acronym class="acronym">GEQO</acronym>) dans
   PostgreSQL</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="geqo-intro2.html" title="62.2. Algorithmes génétiques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes&#10;  (Genetic Query Optimizer)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="geqo-biblio.html" title="62.4. Lectures supplémentaires">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">62.2. Algorithmes génétiques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 62.4. Lectures supplémentaires</td></tr></table></div><div class="sect1" id="GEQO-PG-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">62.3. Optimisation génétique des requêtes (<acronym class="acronym">GEQO</acronym>) dans
   PostgreSQL <a href="#GEQO-PG-INTRO" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="geqo-pg-intro.html#GEQO-PG-INTRO-GEN-POSSIBLE-PLANS">62.3.1. Génération par le <acronym class="acronym">GEQO</acronym> des plans envisageables</a></span></dt><dt><span class="sect2"><a href="geqo-pg-intro.html#GEQO-FUTURE">62.3.2. Tâches à réaliser pour la future implantation du <acronym class="acronym">GEQO</acronym>
   </a></span></dt></dl></div><p>
   Le module <acronym class="acronym">GEQO</acronym> utilise une approche du problème
   d'optimisation des requêtes similaire à celui du voyageur
   de commerce (<acronym class="acronym">TSP</acronym>). Les plans de requêtes possibles sont
   codés comme des chaînes d'entiers. Chaque chaîne représente l'ordre de
   jointure d'une relation de la requête à une autre. Par exemple, l'arbre de
   jointure
   </p><pre class="literallayout">
    /\
    /\ 2
    /\ 3
    4  1
   </pre><p>
   est codé avec la chaîne d'entiers '4-1-3-2', ce qui signifie :
   première jointure entre les relations '4' et '1', puis '3' et enfin
   '2', avec 1, 2, 3, 4 les identifiants des relations pour l'optimiseur de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Les caractéristiques spécifiques de l'implantation du
   <acronym class="acronym">GEQO</acronym> sont :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      
      l'utilisation d'un algorithme génétique monostable (ou à état stable)
      (remplacement des individus les moins ciblés au lieu d'un remplacement
      global de génération) permet une convergence rapide vers des plans de
      requêtes améliorés ; c'est indispensable au traitement des requêtes dans un
      temps raisonnable ;
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      
      
      l'utilisation de croisements (recombinaisons) aux limites est particulièrement
      adapté pour la restriction des pertes aux limites lors de la résolution
      du problème du voyageur de commerce par un algorithme génétique ;
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      la mutation en tant qu'opérateur génétique est rendue obsolète afin
      d'éviter la nécessité de mécanismes de réparation lors de la génération
      de tournées valides du problème du voyageur de commerce.
     </p></li></ul></div><p>
  </p><p>
   Diverses parties du module <acronym class="acronym">GEQO</acronym> sont adaptées de l'algorithme
   Genitor de D. Whitley.
  </p><p>
   Le module <acronym class="acronym">GEQO</acronym> permet à l'optimiseur de requêtes de
   <span class="productname">PostgreSQL</span> de supporter les requêtes disposant
   de jointures importantes de manière efficace via une recherche non
   exhaustive.
  </p><div class="sect2" id="GEQO-PG-INTRO-GEN-POSSIBLE-PLANS"><div class="titlepage"><div><div><h3 class="title">62.3.1. Génération par le <acronym class="acronym">GEQO</acronym> des plans envisageables <a href="#GEQO-PG-INTRO-GEN-POSSIBLE-PLANS" class="id_link">#</a></h3></div></div></div><p>
    Le processus de planification du <acronym class="acronym">GEQO</acronym> utilise le code
    standard du planificateur pour créer les plans de parcours des relations
    individuelles. Les plans de jointure sont alors développés à l'aide de
    l'approche génétique. Comme décrit plus bas, chaque plan de jointure
    candidat est représenté par une séquence à laquelle joindre les relations
    de base. Lors de l'étape initiale, l'algorithme produit simplement quelques
    séquences de jointure aléatoirement. Pour chaque séquence considérée, le
    code du planificateur standard est invoqué pour estimer le coût de la
    requête à l'aide de cette séquence. (Pour chaque étape de la séquence, les
    trois stratégies de jointure sont considérées ; et tous les plans de
    parcours initiaux sont disponibles. Le coût estimé est le moins coûteux.)
    Les séquences dont le coût est moindre sont considérées <span class="quote">« <span class="quote">plus
     adaptées</span> »</span> que celle de coût plus élevé. L'algorithme génétique
    élimine les candidats les moins adaptés. De nouveaux candidats sont alors
    engendrés par combinaison de gènes de candidats à forte valeur
    d'adaptation  --  par l'utilisation de portions aléatoires de plans
    peu coûteux pour créer de nouvelles séquences. Ce processus est répété
    jusqu'à ce qu'un nombre prédéterminé de séquences aient été considérées ;
    la meilleure séquence rencontrée pendant la recherche est utilisée pour
    produire le plan final.
   </p><p>
    Ce processus est intrinsèquement non-déterministe, du fait des choix
    aléatoires effectués lors de la sélection initiale de la population et lors des
    <span class="quote">« <span class="quote">mutations</span> »</span> des meilleurs candidats qui s'en suivent. Pour
    éviter des modifications surprenantes du plan sélectionné, chaque exécution
    de l'algorithme relance son générateur aléatoire de numéros avec le
    paramètre <a class="xref" href="runtime-config-query.html#GUC-GEQO-SEED">geqo_seed</a>. Tant que
    <code class="varname">geqo_seed</code> et les autres paramètres GEQO sont fixes, le
    même plan sera généré pour une même requête (ainsi que pour certaines
    informations du planificateur comme les statistiques). Pour expérimenter
    différents chemins de recherche, modifiez <code class="varname">geqo_seed</code>.
   </p></div><div class="sect2" id="GEQO-FUTURE"><div class="titlepage"><div><div><h3 class="title">62.3.2. Tâches à réaliser pour la future implantation du <acronym class="acronym">GEQO</acronym>
    <a href="#GEQO-FUTURE" class="id_link">#</a></h3></div></div></div><p>
    Un gros travail est toujours nécessaire pour améliorer les paramètres de
    l'algorithme génétique.
    Dans le fichier
    <code class="filename">src/backend/optimizer/geqo/geqo_main.c</code>,
    pour les routines <code class="function">gimme_pool_size</code> et
    <code class="function">gimme_number_generations</code>, il faut trouver un
    compromis pour que les paramètres satisfassent deux besoins
    concurrents :
    </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
       l'optimisation du plan de requête ;
      </p></li><li class="listitem"><p>
       le temps de calcul.
      </p></li></ul></div><p>
   </p><p>
    Dans l'implantation courante, l'adaptation de chaque séquence de jointure
    candidate est estimée par l'exécution ab-initio du code standard de
    sélection de jointure et d'estimation de coût utilisé par le planificateur.
    Avec l'hypothèse que différents candidats utilisent des sous-séquences de
    jointure similaires, une grande partie du travail est répétée. Ce
    processus peut être grandement accéléré en retenant les estimations de
    coût des sous-jointures. Le problème consiste à éviter d'étendre
    inutilement la mémoire en mémorisant ces états.
   </p><p>
    À un niveau plus basique, il n'est pas certain qu'optimiser
    une requête avec un algorithme génétique conçu pour le problème du
    voyageur de commerce soit approprié. Dans le cas du voyageur de commerce, le
    coût associé à une sous-chaîne quelconque (tour partiel) est
    indépendant du reste du tour, mais cela n'est certainement plus vrai dans
    le cas de l'optimisation de requêtes. Du coup, la question reste posée quant au fait
    que la recombinaison soit la procédure de mutation la plus efficace.
   </p></div></div></div></body></html>