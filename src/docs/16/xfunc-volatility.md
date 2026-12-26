<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.7. Catégories de volatilité des fonctions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xfunc-overload.html" title="38.6. Surcharge des fonctions" /><link rel="next" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Catégories de volatilité des fonctions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc-overload.html" title="38.6. Surcharge des fonctions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.6. Surcharge des fonctions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.8. Fonctions en langage de procédures</td></tr></table></div><div class="sect1" id="XFUNC-VOLATILITY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.7. Catégories de volatilité des fonctions <a href="#XFUNC-VOLATILITY" class="id_link">#</a></h2></div></div></div><a id="id-1.8.3.10.2" class="indexterm"></a><a id="id-1.8.3.10.3" class="indexterm"></a><a id="id-1.8.3.10.4" class="indexterm"></a><a id="id-1.8.3.10.5" class="indexterm"></a><p>
     Chaque fonction a une classification de volatilité
     (<em class="firstterm">volatility</em>) comprenant
     <code class="literal">VOLATILE</code>, <code class="literal">STABLE</code> ou <code class="literal">IMMUTABLE</code>.
     <code class="literal">VOLATILE</code> est la valeur par défaut si la commande
     <a class="link" href="sql-createfunction.html" title="CREATE FUNCTION"><code class="command">CREATE FUNCTION</code></a> ne
     spécifie pas de catégorie. La catégorie de volatilité est une promesse
     à l'optimiseur sur le comportement de la fonction :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
        Une fonction <code class="literal">VOLATILE</code> peut tout faire, y compris modifier
        la base de données. Elle peut renvoyer différents
        résultats sur des appels successifs avec les mêmes arguments.
        L'optimiseur ne fait aucune supposition sur le comportement de telles
        fonctions. Une requête utilisant une fonction volatile réévaluera la
        fonction à chaque ligne où sa valeur est nécessaire.
       </p></li><li class="listitem"><p>
        Une fonction <code class="literal">STABLE</code> ne peut pas modifier la base de
        données et est garantie de renvoyer les mêmes résultats si elle est
        appelée avec les mêmes arguments pour toutes les lignes à l'intérieur
        d'une même instruction. Cette catégorie permet à l'optimiseur d'optimiser
        plusieurs appels de la fonction dans une seule requête. En particulier,
        vous pouvez utiliser en toute sécurité une expression contenant une
        telle fonction dans une condition de parcours d'index (car un parcours
        d'index évaluera la valeur de la comparaison une seule fois, pas une
        fois pour chaque ligne, utiliser une fonction <code class="literal">VOLATILE</code> dans
        une condition de parcours d'index n'est pas valide).
       </p></li><li class="listitem"><p>
        Une fonction <code class="literal">IMMUTABLE</code> ne peut pas modifier la base de
        données et est garantie de toujours renvoyer les mêmes résultats si
        elle est appelée avec les mêmes arguments. Cette catégorie permet à
        l'optimiseur de pré-évaluer la fonction quand une requête l'appelle
        avec des arguments constants. Par exemple, une requête comme
        <code class="literal">SELECT ... WHERE x = 2 + 2</code> peut être simplifiée pour
        obtenir <code class="literal">SELECT ... WHERE x = 4</code> car la fonction sous-jacente
        de l'opérateur d'addition est indiquée <code class="literal">IMMUTABLE</code>.
       </p></li></ul></div><p>

    </p><p>
     Pour une meilleure optimisation des résultats, vous devez mettre un label
     sur les fonctions avec la catégorie la plus volatile valide pour elles.
    </p><p>
     Toute fonction avec des effets de bord <span class="emphasis"><em>doit</em></span> être indiquée
     comme <code class="literal">VOLATILE</code>, de façon à ce que les appels ne puissent pas
     être optimisés. Même une fonction sans effets de bord doit être indiquée
     comme <code class="literal">VOLATILE</code> si sa valeur peut changer à l'intérieur
     d'une seule requête ; quelques exemples sont <code class="literal">random()</code>,
     <code class="literal">currval()</code>, <code class="literal">timeofday()</code>.
    </p><p>
     Un autre exemple important est que la famille de fonctions
     <code class="function">current_timestamp</code> est qualifiée comme
     <code class="literal">STABLE</code> car leurs valeurs ne changent pas à l'intérieur
     d'une transaction.
    </p><p>
     Il y a relativement peu de différences entre les catégories
     <code class="literal">STABLE</code> et <code class="literal">IMMUTABLE</code> en considérant les requêtes
     interactives qui sont planifiées et immédiatement exécutées : il
     importe peu que la fonction soit exécutée une fois lors de la
     planification ou une fois au lancement de l'exécution de la requête mais
     cela fait une grosse différence si le plan est sauvegardé et utilisé plus
     tard. Placer un label <code class="literal">IMMUTABLE</code> sur une fonction quand elle
     ne l'est pas vraiment pourrait avoir comme conséquence de la considérer
     prématurément comme une constante lors de la planification et résulterait en une valeur
     erronée lors d'une utilisation ultérieure de ce plan d'exécution.
     C'est un danger qui arrive lors de l'utilisation d'instructions préparées
     ou avec l'utilisation de langages de fonctions mettant les plans d'exécutions
     en cache (comme
     <span class="application">PL/pgSQL</span>).
    </p><p>
     Pour les fonctions écrites en SQL ou dans tout autre langage de procédure
     standard, la catégorie de volatibilité détermine une deuxième propriété
     importante, à savoir la visibilité de toute modification de données
     effectuées par la commande SQL qui a appelé la fonction. Une fonction
     <code class="literal">VOLATILE</code> verra les changements, une fonction
     <code class="literal">STABLE</code> ou <code class="literal">IMMUTABLE</code> ne les verra pas.
     Ce comportement est implémenté en utilisant le comportement par images de
     MVCC (voir <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a>) : les fonctions
     <code class="literal">STABLE</code> et <code class="literal">IMMUTABLE</code> utilisent une
     image établie au lancement de la requête appelante alors que les fonctions
     <code class="literal">VOLATILE</code> obtiennent une image fraiche au début de chaque
     requête qu'elles exécutent.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Les fonctions écrites en C peuvent gérer les images de la façon qu'elles
      le souhaitent, mais il est préférable de coder les fonctions C de la même
      façon.
     </p></div><p>
     À cause du comportement à base d'images, une fonction contenant seulement des commandes
     <code class="command">SELECT</code> peut être indiquée <code class="literal">STABLE</code> en toute sécurité
     même s'il sélectionne des données à partir de tables qui pourraient
     avoir subi des modifications entre temps par des requêtes concurrentes.
     <span class="productname">PostgreSQL</span> exécutera toutes les commandes d'une fonction
     <code class="literal">STABLE</code> en utilisant l'image établie par la requête appelante et
     n'aura qu'une vision figée de la base de données au cours de la requête.
    </p><p>
     Ce même comportement d'images est utilisé pour les commandes
     <code class="command">SELECT</code> à l'intérieur de fonctions <code class="literal">IMMUTABLE</code>. Il
     est généralement déconseillé de sélectionner des tables de la base de
     données à l'intérieur de fonctions <code class="literal">IMMUTABLE</code> car
     l'immutabilité sera rompue si le contenu de la table change. Néanmoins,
     <span class="productname">PostgreSQL</span> ne vous force pas à ne pas le faire.
    </p><p>
     Une erreur commune est de placer un label sur une fonction
     <code class="literal">IMMUTABLE</code> quand son résultat dépend d'un paramètre de
     configuration. Par exemple, une fonction qui manipule des types date/heure
     pourrait bien avoir des résultats dépendant du paramètre
     <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE">TimeZone</a>. Pour être sécurisées, de telles
     fonctions devraient avoir le label <code class="literal">STABLE</code> à la place.
    </p><div class="note"><h3 class="title">Note</h3><p>
      <span class="productname">PostgreSQL</span> requiert que les fonctions
      <code class="literal">STABLE</code> et <code class="literal">IMMUTABLE</code> ne contiennent
      aucune commande SQL autre que <code class="command">SELECT</code> pour éviter les
      modifications de données (ceci n'a pas été complètement testé car de
      telles fonctions pourraient toujours appeler des fonctions
      <code class="literal">VOLATILE</code> qui modifient la base de données. Si vous le
      faites, vous trouverez que la fonction <code class="literal">STABLE</code> ou
      <code class="literal">IMMUTABLE</code> n'est pas au courant des modifications
      effectuées sur la base de données par la fonction appelée, car elles
      sont cachées depuis son image).
     </p></div></div></div></body></html>