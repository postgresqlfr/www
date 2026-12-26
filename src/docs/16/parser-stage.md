<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>52.3. Étape d'analyse</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="connect-estab.html" title="52.2. Établissement des connexions" /><link rel="next" href="rule-system.html" title="52.4. Système de règles de PostgreSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Étape d'analyse</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="connect-estab.html" title="52.2. Établissement des connexions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="rule-system.html" title="52.4. Système de règles de PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.2. Établissement des connexions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.4. Système de règles de <span class="productname">PostgreSQL</span></td></tr></table></div><div class="sect1" id="PARSER-STAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">52.3. Étape d'analyse <a href="#PARSER-STAGE" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="parser-stage.html#PARSER-STAGE-PARSER">52.3.1. Analyseur</a></span></dt><dt><span class="sect2"><a href="parser-stage.html#PARSER-STAGE-TRANSFORMATION-PROCESS">52.3.2. Processus de transformation</a></span></dt></dl></div><p>
   L'<em class="firstterm">étape d'analyse</em> est constituée de deux parties :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      l'<em class="firstterm">analyseur</em>, défini dans
      <code class="filename">gram.y</code> et <code class="filename">scan.l</code>, est construit
      en utilisant les outils Unix <span class="application">bison</span> et
      <span class="application">flex</span> ;
     </p></li><li class="listitem"><p>
      le <em class="firstterm">processus de transformation</em> fait des
      modifications et des ajouts aux structures de données renvoyées par
      l'analyseur.
     </p></li></ul></div><p>
  </p><div class="sect2" id="PARSER-STAGE-PARSER"><div class="titlepage"><div><div><h3 class="title">52.3.1. Analyseur <a href="#PARSER-STAGE-PARSER" class="id_link">#</a></h3></div></div></div><p>
    L'analyseur doit vérifier que la syntaxe de la chaîne de la requête
    (arrivant comme un texte) est valide. Si la syntaxe est correcte, un
    <em class="firstterm">arbre d'analyse</em> est construit et renvoyé, sinon
    une erreur est retournée. Les analyseur et vérificateur syntaxiques sont
    développés à l'aide des outils Unix bien connus
    <span class="application">bison</span> et <span class="application">flex</span>.
   </p><p>
    L'<em class="firstterm">analyseur lexical</em>, défini dans le fichier
    <code class="filename">scan.l</code>, est responsable de la reconnaissance des
    <em class="firstterm">identificateurs</em>, des <em class="firstterm">mots clés
     SQL</em>, etc. Pour chaque mot clé ou identificateur trouvé, un
    <em class="firstterm">jeton</em> est engendré et renvoyé à l'analyseur.
   </p><p>
    L'analyseur est défini dans le fichier <code class="filename">gram.y</code> et
    consiste en un ensemble de <em class="firstterm">règles de grammaire</em> et
    en des <em class="firstterm">actions</em> à exécuter lorsqu'une règle est
    découverte. Le code des actions (qui est en langage C) est utilisé pour
    construire l'arbre d'analyse.
   </p><p>
    Le fichier <code class="filename">scan.l</code> est transformé en fichier source C
    <code class="filename">scan.c</code> en utilisant le programme
    <span class="application">flex</span> et <code class="filename">gram.y</code> est
    transformé en <code class="filename">gram.c</code> en utilisant
    <span class="application">bison</span>. Après avoir réalisé ces transformations,
    un compilateur C normal peut être utilisé pour créer l'analyseur. Il
    est inutile de modifier les fichiers C engendrés car ils sont écrasés
    à l'appel suivant de <span class="application">flex</span> ou
    <span class="application">bison</span>.

    </p><div class="note"><h3 class="title">Note</h3><p>
      Les transformations et compilations mentionnées sont normalement
      réalisées automatiquement en utilisant les
      <em class="firstterm">makefile</em> distribués avec les sources de
      <span class="productname">PostgreSQL</span>.
     </p></div><p>
   </p><p>
    La description détaillée de <span class="application">bison</span> ou des règles
    de grammaire données dans <code class="filename">gram.y</code> dépasse le cadre
    de ce manuel. Il existe de nombreux livres et documentations en
    relation avec <span class="application">flex</span> et
    <span class="application">bison</span>. Il est préférable d'être familier avec
    <span class="application">bison</span> avant de commencer à étudier la grammaire
    donnée dans <code class="filename">gram.y</code>, au risque de ne rien y
    comprendre.
   </p></div><div class="sect2" id="PARSER-STAGE-TRANSFORMATION-PROCESS"><div class="titlepage"><div><div><h3 class="title">52.3.2. Processus de transformation <a href="#PARSER-STAGE-TRANSFORMATION-PROCESS" class="id_link">#</a></h3></div></div></div><p>
    L'étape d'analyse crée un arbre d'analyse qui n'utilise que les règles
    fixes de la structure syntaxique de SQL. Il ne fait aucune recherche dans
    les catalogues système. Il n'y a donc aucune possibilité de comprendre
    la sémantique détaillée des opérations demandées. Lorsque l'analyseur
    a fini, le <em class="firstterm">processus de transformation</em> prend
    en entrée l'arbre résultant de l'analyseur et réalise l'interprétation
    sémantique nécessaire pour connaître les tables, fonctions et opérateurs
    référencés par la requête. La structure de données construite pour
    représenter cette information est appelée l'<em class="firstterm">arbre de
     requête</em>.
   </p><p>
    La séparation de l'analyse brute et de l'analyse sémantique
    résulte du fait que les recherches des catalogues système ne peuvent
    se dérouler qu'à l'intérieur d'une transaction. Or, il n'est pas
    nécessaire de commencer une transaction dès la réception d'une requête.
    L'analyse brute est suffisante pour identifier les commandes de contrôle
    des transactions (<code class="command">BEGIN</code>, <code class="command">ROLLBACK</code>,
    etc.). Elles peuvent de plus être correctement exécutées sans
    analyse complémentaire. Lorsqu'il est établi qu'une vraie requête doit
    être gérée (telle que <code class="command">SELECT</code> ou
    <code class="command">UPDATE</code>), une nouvelle transaction est démarrée si
    aucune n'est déjà en cours. Ce n'est qu'à ce moment-là que le processus
    de transformation peut être invoqué.
   </p><p>
    La plupart du temps, l'arbre d'une requête créé par le processus de
    transformation a une structure similaire à l'arbre d'analyse brute
    mais, dans le détail, de nombreuses différences existent.
    Par exemple, un nœud
    <code class="structname">FuncCall</code> dans l'arbre d'analyse représente quelque chose qui
    ressemble syntaxiquement à l'appel d'une fonction. Il peut être transformé
    soit en nœud <code class="structname">FuncExpr</code>, soit en nœud
    <code class="structname">Aggref</code>, selon que le nom référencé est une fonction
    ordinaire ou une fonction d'agrégat. De même, des informations sur les
    types de données réels des colonnes et des résultats sont ajoutées à
    l'arbre de la requête.
   </p></div></div></div></body></html>