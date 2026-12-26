<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.12. Examiner l'utilisation des index</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-collations.html" title="11.11. Index et collationnements" /><link rel="next" href="textsearch.html" title="Chapitre 12. Recherche plein texte" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Examiner l'utilisation des index</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-collations.html" title="11.11. Index et collationnements">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.11. Index et collationnements </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 12. Recherche plein texte</td></tr></table></div><div class="sect1" id="INDEXES-EXAMINE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.12. Examiner l'utilisation des index <a href="#INDEXES-EXAMINE" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.15.2" class="indexterm"></a><p>
  Bien que les index de <span class="productname">PostgreSQL</span> n'aient pas besoin
  de maintenance ou d'optimisation, il est important de s'assurer que les
  index sont effectivement utilisés sur un système en production.
  On vérifie l'utilisation d'un index pour une requête particulière avec
  la commande <a class="xref" href="sql-explain.html" title="EXPLAIN"><span class="refentrytitle">EXPLAIN</span></a>.
  Son utilisation dans notre cas est expliquée dans la
  <a class="xref" href="using-explain.html" title="14.1. Utiliser EXPLAIN">Section 14.1</a>.
  Il est aussi possible de rassembler des statistiques globales
  sur l'utilisation des index sur un serveur en cours de fonctionnement,
  comme décrit dans la <a class="xref" href="monitoring-stats.html" title="28.2. Le système de statistiques cumulatives">Section 28.2</a>.
 </p><p>
  Il est difficile de donner une procédure générale pour déterminer
  les index à créer. Plusieurs cas typiques ont été
  cités dans les exemples précédents.
  Une bonne dose d'expérimentation est souvent nécessaire dans de nombreux cas.
  Le reste de cette section donne quelques pistes.
 </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
    La première chose à faire est de lancer
    <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle" id="SQL-ANALYZE-TITLE">ANALYZE</span></a>.
    Cette commande collecte les informations sur la distribution des
    valeurs dans la table. Cette information est nécessaire pour estimer
    le nombre de lignes retournées par une requête. L'optimiseur
    de requêtes en a besoin pour donner des coûts réalistes aux différents
    plans de requêtes possibles. En l'absence de statistiques réelles,
    le système utilise quelques valeurs par défaut, qui ont toutes les chances
    d'être inadaptées. Examiner l'utilisation des index par une application
    sans avoir lancé <code class="command">ANALYZE</code> au préalable est, de ce fait,
    peine perdue. Voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="25.1.3. Maintenir les statistiques de l'optimiseur">Section 25.1.3</a> et <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="25.1.6. Le démon auto-vacuum">Section 25.1.6</a> pour plus d'informations.
   </p></li><li class="listitem"><p>
    Utiliser des données réelles pour l'expérimentation. Utiliser des
    données de test pour mettre en place des index permet
    de trouver les index utiles pour les données de test,
    mais c'est tout.
   </p><p>
    Il est particulièrement néfaste d'utiliser des jeux de données
    très réduits.
    Alors qu'une requête sélectionnant 1000 lignes parmi 100000 peut
    utiliser un index, il est peu probable qu'une requête sélectionnant 1 ligne
    dans une table de 100 le fasse, parce que les 100 lignes
    tiennent probablement dans une seule page sur le disque, et qu'il n'y a
    aucun plan d'exécution qui puisse aller plus vite que la lecture
    d'une seule page.
   </p><p>
    Être vigilant en créant des données de test. C'est souvent
    inévitable quand l'application n'est pas encore en production.
    Des valeurs très similaires, complètement aléatoires, ou
    insérées déjà triées peuvent modifier la distribution des données et
    fausser les statistiques.
   </p></li><li class="listitem"><p>
    Quand les index ne sont pas utilisés, il peut être utile pour
    les tests de forcer leur utilisation. Certains paramètres d'exécution
    du serveur peuvent interdire certains types de plans (voir
    la <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-ENABLE" title="20.7.1. Configuration de la méthode du planificateur">Section 20.7.1</a>).
    Par exemple, en interdisant les lectures séquentielles de tables
    <code class="varname">enable_seqscan</code>) et les jointures à boucles imbriquées
    (<code class="varname">enable_nestloop</code>), qui sont les deux plans les plus
    basiques, on force le système à utiliser un plan différent.
    Si le système continue néanmoins à choisir une lecture séquentielle
    ou une jointure à boucles imbriquées, alors il y a probablement
    une raison plus fondamentale qui empêche l'utilisation de l'index ;
    la condition peut, par exemple, ne pas correspondre à l'index.
    (Les sections précédentes expliquent quelles sortes de requêtes peuvent
    utiliser quelles sortes d'index.)
   </p></li><li class="listitem"><p>
    Si l'index est effectivement utilisé en forçant son utilisation,
    alors il y a deux possibilités : soit le système a raison et
    l'utilisation de l'index est effectivement inappropriée, soit les
    coûts estimés des plans de requêtes ne reflètent pas la réalité.
    Il faut alors comparer la durée de la requête avec et sans
    index. La commande <code class="command">EXPLAIN ANALYZE</code> peut être
    utile pour cela.
   </p></li><li class="listitem"><p>
    S'il apparaît que les estimations de coûts sont fausses, il y a
    de nouveau deux possibilités. Le coût total est calculé à partir du
    coût par ligne de chaque nœud du plan, multiplié par l'estimation de
    sélectivité du nœud de plan.
    Le coût estimé des nœuds de plan peut être ajusté avec
    des paramètres d'exécution (décrits dans la <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-CONSTANTS" title="20.7.2. Constantes de coût du planificateur">Section 20.7.2</a>).
    Une estimation de sélectivité inadaptée est due à des statistiques
    insuffisantes. Il peut être possible de les améliorer en
    optimisant les paramètres de collecte de statistiques.
    Voir <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a>.
   </p><p>
    Si les coûts ne peuvent pas être ajustés à une meilleure représentation de la
    réalité, alors il faut peut-être forcer l'utilisation de l'index
    explicitement.
    Il peut aussi s'avérer utile de contacter les développeurs de
    <span class="productname">PostgreSQL</span> afin qu'ils examinent le problème.
   </p></li></ul></div></div></div></body></html>