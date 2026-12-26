<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>52.5. Planificateur/Optimiseur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="rule-system.html" title="52.4. Système de règles de PostgreSQL" /><link rel="next" href="executor.html" title="52.6. Exécuteur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Planificateur/Optimiseur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="rule-system.html" title="52.4. Système de règles de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="executor.html" title="52.6. Exécuteur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.4. Système de règles de <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.6. Exécuteur</td></tr></table></div><div class="sect1" id="PLANNER-OPTIMIZER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">52.5. Planificateur/Optimiseur <a href="#PLANNER-OPTIMIZER" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="planner-optimizer.html#PLANNER-OPTIMIZER-GENERATING-POSSIBLE-PLANS">52.5.1. Générer les plans possibles</a></span></dt></dl></div><p>
   La tâche du <em class="firstterm">planificateur/optimiseur</em> est de créer un
   plan d'exécution optimal. En fait, une requête SQL donnée (et donc, l'arbre
   d'une requête) peut être exécutée de plusieurs façons, chacune arrivant
   au même résultat. Si ce calcul est possible, l'optimiseur de la requête
   examinera chacun des plans d'exécution possibles pour
   sélectionner le plan d'exécution estimé comme le plus rapide.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Dans certaines situations, examiner toutes les façons d'exécuter une requête
    prend beaucoup de temps et de mémoire. En particulier, lors
    de l'exécution de requêtes impliquant un grand nombre de jointures. Pour
    déterminer un plan de requête raisonnable (mais pas forcément optimal) en
    un temps raisonnable, <span class="productname">PostgreSQL</span> utilise un
    <em class="firstterm">Genetic Query Optimizer</em> (voir <a class="xref" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes (Genetic Query Optimizer)">Chapitre 62</a>) dès lors que le nombre de jointures dépasse une
    certaine limite (voir <a class="xref" href="runtime-config-query.html#GUC-GEQO-THRESHOLD">geqo_threshold</a>).
   </p></div><p>
   La procédure de recherche du planificateur fonctionne avec des
   structures de données appelés <em class="firstterm">chemins</em>, simples
   représentations minimales de plans ne contenant que l'information
   nécessaire au planificateur pour prendre ses décisions. Une fois
   le chemin le moins coûteux déterminé, un <em class="firstterm">arbre plan</em> est
   construit pour être passé à l'exécuteur. Celui-ci représente le plan d'exécution
   désiré avec suffisamment de détails pour que l'exécuteur puisse le lancer.
   Dans le reste de cette section, la distinction entre chemins et plans
   est ignorée.
  </p><div class="sect2" id="PLANNER-OPTIMIZER-GENERATING-POSSIBLE-PLANS"><div class="titlepage"><div><div><h3 class="title">52.5.1. Générer les plans possibles <a href="#PLANNER-OPTIMIZER-GENERATING-POSSIBLE-PLANS" class="id_link">#</a></h3></div></div></div><p>
    Le planificateur/optimiseur commence par engendrer des plans de parcours de
    chaque relation (table) invididuelle utilisée dans la requête. Les plans
    possibles sont déterminés par les index disponibles pour chaque relation.
    Un parcours séquentiel de relation étant toujours possible, un plan
    de parcours séquentiel est systématiquement créé. Soit
    un index défini sur une relation (par exemple un index B-tree) et
    une requête qui contient le filtre <code class="literal">relation.attribut OPR
     constante</code>. Si <code class="literal">relation.attribut</code> correspond à
    la clé de l'index B-tree et <code class="literal">OPR</code> est un des opérateurs
    listés dans la <em class="firstterm">classe d'opérateurs</em> de l'index, un autre plan
    est créé en utilisant l'index B-tree pour parcourir la relation. S'il
    existe d'autres index et que les restrictions de la requête font
    correspondre une clé à un index, d'autres plans sont considérés.
    Des plans de parcours d'index sont également créés pour les index dont
    l'ordre de tri peut correspondre à la clause <code class="literal">ORDER BY</code>
    de la requête (s'il y en a une), ou dont l'ordre de tri peut être utilisé
    dans une jointure de fusion (cf. plus bas).
   </p><p>
    Si la requête nécessite de joindre deux relations ou plus, les plans de
    jointure de ces dernières sont considérés après la découverte de tous les
    plans possibles de parcours des relations uniques.
    Les trois stratégies possibles de jointure sont :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       <em class="firstterm">jointure de boucle imbriquée</em>
       (<span class="foreignphrase"><em class="foreignphrase">nested loop join</em></span>) : la relation
       de droite est parcourue une fois pour chaque ligne trouvée dans la
       relation de gauche. Cette stratégie est
       facile à implanter mais peut être très coûteuse en temps.
       (Toutefois, si la relation de droite peut être parcourue à l'aide d'un
       index, ceci peut être une bonne stratégie. Il est possible d'utiliser
       les valeurs issues de la ligne courante de la relation de gauche comme
       clés du parcours d'index à droite.) ;
      </p></li><li class="listitem"><p>
       <em class="firstterm">jointure de fusion</em>
       (<span class="foreignphrase"><em class="foreignphrase">merge join</em></span>) : chaque relation
       est triée selon les attributs de la
       jointure avant que la jointure ne commence. Puis, les deux relations
       sont parcourues en parallèle et les lignes correspondantes sont
       combinées pour former des lignes jointes. Ce type de jointure est
       intéressant parce que chaque relation n'est parcourue qu'une seule fois.
       Le tri requis peut être réalisé soit par une étape explicite de tri
       soit en parcourant la relation dans le bon ordre en utilisant un index
       sur la clé de la jointure ;
      </p></li><li class="listitem"><p>
       <em class="firstterm">jointure de hachage</em>
       (<span class="foreignphrase"><em class="foreignphrase">hash join</em></span>) : la
       relation de droite est tout d'abord parcourue et chargée dans une table
       de hachage en utilisant ses attributs de jointure comme clés de
       hachage. La relation de gauche est ensuite parcourue et les valeurs
       appropriées de chaque ligne trouvée sont utilisées comme clés de
       hachage pour localiser les lignes correspondantes dans la table.
      </p></li></ul></div><p>
   </p><p>
    Quand la requête implique plus de deux relations, le résultat final doit
    être construit à l'aide d'un arbre d'étapes de jointure, chacune à deux
    entrées. Le planificateur examine les séquences de jointure possibles pour
    trouver le moins cher.
   </p><p>
    Si la requête implique moins de <a class="xref" href="runtime-config-query.html#GUC-GEQO-THRESHOLD">geqo_threshold</a>
    relations, une recherche quasi-exhaustive est effectuée pour trouver la
    meilleure séquence de jointure. Le planificateur considère
    préférentiellement les jointures entre paires de relations pour lesquelles
    il existe une clause de jointure correspondante dans la qualification
    <code class="literal">WHERE</code> (i.e. pour lesquelles il existe une restriction de
    la forme <code class="literal">where rel1.attr1=rel2.attr2</code>). Les paires
    jointes pour lesquelles il n'existe pas de clause de jointure ne sont
    considérées que lorsqu'il n'y a plus d'autre choix, c'est-à-dire qu'une
    relation particulière n'a pas de clause de jointure avec une autre
    relation. Tous les plans possibles sont créés pour chaque paire jointe
    considérée par le planificateur. C'est alors celle qui est (estimée) la
    moins coûteuse qui est choisie.
   </p><p>
    Lorsque <code class="varname">geqo_threshold</code> est dépassé, les séquences de
    jointure sont déterminées par heuristique, comme cela est décrit dans
    <a class="xref" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes (Genetic Query Optimizer)">Chapitre 62</a>. Pour le reste, le processus est le même.
   </p><p>
    L'arbre de plan terminé est composé de parcours séquentiels ou d'index des
    relations de base, auxquels s'ajoutent les nœuds des jointures en boucle,
    des jointures de tri fusionné et des jointures de hachage si
    nécessaire, ainsi que toutes les étapes auxiliaires nécessaires, telles que
    les nœuds de tri ou les nœuds de calcul des fonctions d'agrégat.
    La plupart des types de nœud de plan ont la capacité supplémentaire de faire une
    <em class="firstterm">sélection</em> (rejet des lignes qui ne correspondent pas à une
    condition booléenne indiquée) et une <em class="firstterm">projection</em> (calcul d'un
    ensemble dérivé de colonnes fondé sur des valeurs de colonnes données,
    par l'évaluation d'expressions scalaires si nécessaire). Une des
    responsabilités du planificateur est d'attacher les conditions de
    sélection issues de la clause <code class="literal">WHERE</code> et le calcul des
    expressions de sortie requises aux nœuds les plus appropriés de
    l'arbre de plan.
   </p></div></div></div></body></html>