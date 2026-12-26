<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>52.1. Chemin d'une requête</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL" /><link rel="next" href="connect-estab.html" title="52.2. Établissement des connexions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Chemin d'une requête</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="connect-estab.html" title="52.2. Établissement des connexions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 52. Présentation des mécanismes internes de PostgreSQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.2. Établissement des connexions</td></tr></table></div><div class="sect1" id="QUERY-PATH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">52.1. Chemin d'une requête <a href="#QUERY-PATH" class="id_link">#</a></h2></div></div></div><p>
   Ceci est un rapide aperçu des étapes franchies par une requête pour obtenir un résultat.
  </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
     Une connexion au serveur est établie par une application. Elle transmet
     une requête et attend le retour des résultats.
    </p></li><li class="step"><p>
     L'<em class="firstterm">étape d'analyse</em>
     (<span class="foreignphrase"><em class="foreignphrase">parser stage</em></span>)
     vérifie la syntaxe de la requête et crée un <em class="firstterm">arbre de
      requête</em> (<span class="foreignphrase"><em class="foreignphrase">query tree</em></span>).
    </p></li><li class="step"><p>
     Le <em class="firstterm">système de réécriture</em> (<span class="foreignphrase"><em class="foreignphrase">rewrite
      system</em></span>) recherche les <em class="firstterm">règles</em>
     (stockées dans les <em class="firstterm">catalogues système</em>) à appliquer
     à l'arbre de requête. Il exécute les transformations indiquées dans le
     <em class="firstterm">corps des règles</em> (<span class="foreignphrase"><em class="foreignphrase">rule
      bodies</em></span>).
    </p><p>
     La réalisation des <em class="firstterm">vues</em> est une application du
     système de réécriture. Toute requête utilisateur impliquant une vue
     (c'est-à-dire une <em class="firstterm">table virtuelle</em>), est réécrite
     en une requête qui accède aux <em class="firstterm">tables de base</em>, en
     fonction de la <em class="firstterm">définition de la vue</em>.
    </p></li><li class="step"><p>
     Le <em class="firstterm">planificateur/optimiseur</em>
     (<span class="foreignphrase"><em class="foreignphrase">planner/optimizer</em></span>)
     transforme l'arbre de requête (réécrit) en un <em class="firstterm">plan de
      requête</em> (<span class="foreignphrase"><em class="foreignphrase">query plan</em></span>) passé
     en entrée de l'<em class="firstterm">exécuteur</em>.
    </p><p>
     Il crée tout d'abord tous les <em class="firstterm">chemins</em>
     possibles conduisant aux résultats. Ainsi, s'il existe un index sur
     une relation à parcourir, il existe deux chemins pour le parcours.
     Le premier consiste en un simple parcours séquentiel, le second
     utilise l'index. Le coût d'exécution de chaque chemin est estimé ;
     le chemin le moins coûteux est alors choisi. Ce dernier est étendu en
     un plan complet que l'exécuteur peut utiliser.
    </p></li><li class="step"><p>
     L'exécuteur traverse récursivement les étapes de l'<em class="firstterm">arbre de
      planification</em> (<span class="foreignphrase"><em class="foreignphrase">plan tree</em></span>) et
     retrouve les lignes en fonction de ce plan. L'exécuteur utilise le
     <em class="firstterm">système de stockage</em> lors du parcours des relations,
     exécute les <em class="firstterm">tris</em> et <em class="firstterm">jointures</em>,
     évalue les <em class="firstterm">qualifications</em> et retourne finalement
     les lignes concernées.
    </p></li></ol></div><p>
   Les sections suivantes présentent en détail les éléments
   brièvement décrits ci-dessus.
  </p></div></div></body></html>