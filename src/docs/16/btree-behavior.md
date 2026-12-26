<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>67.2. Comportement des classes d'opérateur B-Tree</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="btree-intro.html" title="67.1. Introduction" /><link rel="next" href="btree-support-funcs.html" title="67.3. Fonctions de support B-Tree" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="btree.html">Index B-Tree</a></span> » <span class="breadcrumb-node">Comportement des classes d'opérateur B-Tree</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="btree-intro.html" title="67.1. Introduction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="btree.html" title="Chapitre 67. Index B-Tree">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="btree-support-funcs.html" title="67.3. Fonctions de support B-Tree">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">67.1. Introduction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 67.3. Fonctions de support B-Tree</td></tr></table></div><div class="sect1" id="BTREE-BEHAVIOR"><div class="titlepage"><div><div><h2 class="title" style="clear: both">67.2. Comportement des classes d'opérateur B-Tree <a href="#BTREE-BEHAVIOR" class="id_link">#</a></h2></div></div></div><p>
   Comme montré dans <a class="xref" href="xindex.html#XINDEX-BTREE-STRAT-TABLE" title="Tableau 38.3. Stratégies B-tree">Tableau 38.3</a>, une classe
   d'opérateur btree doit fournir cinq opérateurs de comparaison,
   <code class="literal">&lt;</code>,
   <code class="literal">&lt;=</code>,
   <code class="literal">=</code>,
   <code class="literal">&gt;=</code> et
   <code class="literal">&gt;</code>.
   On pourrait supposer que <code class="literal">&lt;&gt;</code> devraient également
   faire partie de la classe d'opérateur, mais ce n'est pas le cas car cela ne
   serait presque jamais utile d'utiliser une clause WHERE
   <code class="literal">&lt;&gt;</code> dans une recherche d'index. (Dans certains
   cas, le planificateur traite <code class="literal">&lt;&gt;</code> comme s'il était
   associé avec une classe d'opérateur btree ; mais il trouve cet
   opérateur via le lien du négateur de l'opérateur <code class="literal">=</code>,
   plutôt que depuis <code class="structname">pg_amop</code>.)
  </p><p>
   Quand plusieurs types de données partagent des sémantiques de tri presque
   identiques, leurs classes d'opérateurs peuvent être regroupées dans une
   famille d'opérateur. Il est avantageux de procéder ainsi car cela permet
   au planificateur de faire des déductions quant aux comparaisons entre
   plusieurs types. Chaque classe d'opérateur au sein d'une famille devrait
   contenir les opérateurs concernant un seul type (et les fonctions de
   support associées), tandis que les opérateurs de comparaison inter-types et
   les fonctions de support sont <span class="quote">« <span class="quote">libres</span> »</span> dans la famille. Il
   est recommandé qu'un ensemble complet d'opérateurs inter-types soit inclus
   dans la famille, afin d'assurer que le planificateur puisse représenter
   n'importe quelle condition de comparaison qu'il pourrait déduire depuis la
   transitivité.
  </p><p>
   Il y a des supposition basiques qu'une famille d'opérateur btree doit
   satisfaire :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Un opérateur <code class="literal">=</code> doit être une relation
     d'équivalence ; c'est-à-dire que pour toutes les valeurs non nulles
     <em class="replaceable"><code>A</code></em>, <em class="replaceable"><code>B</code></em>,
     <em class="replaceable"><code>C</code></em> du type de données :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
        <em class="replaceable"><code>A</code></em> <code class="literal">=</code>
        <em class="replaceable"><code>A</code></em> est vrai
        (<em class="firstterm">loi de réflexivité</em>)
       </p></li><li class="listitem"><p>
        si <em class="replaceable"><code>A</code></em> <code class="literal">=</code>
        <em class="replaceable"><code>B</code></em>,
        alors <em class="replaceable"><code>B</code></em> <code class="literal">=</code>
        <em class="replaceable"><code>A</code></em>
        (<em class="firstterm">loi de symétrie</em>)
       </p></li><li class="listitem"><p>
        si <em class="replaceable"><code>A</code></em> <code class="literal">=</code>
        <em class="replaceable"><code>B</code></em> et <em class="replaceable"><code>B</code></em>
        <code class="literal">=</code> <em class="replaceable"><code>C</code></em>,
        alors <em class="replaceable"><code>A</code></em> <code class="literal">=</code>
        <em class="replaceable"><code>C</code></em>
        (<em class="firstterm">loi de transitivité</em>)
       </p></li></ul></div><p>
    </p></li><li class="listitem"><p>
     Un opérateur <code class="literal">&lt;</code> doit être une relation de tri
     forte ; c'est-à-dire, pour toutes les valeurs non nulles
     <em class="replaceable"><code>A</code></em>, <em class="replaceable"><code>B</code></em>,
     <em class="replaceable"><code>C</code></em> :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
        <em class="replaceable"><code>A</code></em> <code class="literal">&lt;</code>
        <em class="replaceable"><code>A</code></em> est faux
        (<em class="firstterm">loi d'antiréflexivité</em>)
       </p></li><li class="listitem"><p>
        si <em class="replaceable"><code>A</code></em> <code class="literal">&lt;</code>
        <em class="replaceable"><code>B</code></em>
        et <em class="replaceable"><code>B</code></em> <code class="literal">&lt;</code>
        <em class="replaceable"><code>C</code></em>,
        alors <em class="replaceable"><code>A</code></em> <code class="literal">&lt;</code>
        <em class="replaceable"><code>C</code></em>
        (<em class="firstterm">loi de transitivité</em>)
       </p></li></ul></div><p>
    </p></li><li class="listitem"><p>
     De plus, le tri est total ; c'est-à-dire, pour toutes les valeurs
     non nulles <em class="replaceable"><code>A</code></em>,
     <em class="replaceable"><code>B</code></em> :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
        exactement une seule des expressions
        <em class="replaceable"><code>A</code></em> <code class="literal">&lt;</code>
        <em class="replaceable"><code>B</code></em>, <em class="replaceable"><code>A</code></em>
        <code class="literal">=</code> <em class="replaceable"><code>B</code></em>, et
        <em class="replaceable"><code>B</code></em> <code class="literal">&lt;</code>
        <em class="replaceable"><code>A</code></em> est vraie
        (<em class="firstterm">loi de trichotomie</em>)
       </p></li></ul></div><p>

     (Bien entendu, la loi de trichotomie justifie la définition de la
     fonction de support de comparaison).
    </p></li></ul></div><p>
   Les trois autres opérateurs sont définis avec <code class="literal">=</code> et
   <code class="literal">&lt;</code> de manière évidente, et doivent se comporter de
   manière cohérentes avec ceux-ci.
  </p><p>
   Pour une famille d'opérateurs supportant plusieurs types de données, les
   lois définies auparavant doivent continuer à s'appliquer quand
   <em class="replaceable"><code>A</code></em>, <em class="replaceable"><code>B</code></em>,
   <em class="replaceable"><code>C</code></em> sont pris de n'importe quel type de données de
   la famille. Les lois de transitivité sont les plus délicates à garantir,
   car, dans des situations inter-types, elles représentent des déclarations
   comme quoi les comportements de deux ou trois différents opérateurs sont
   cohérents. Comme exemple, mettre <code class="type">float8</code> et
   <code class="type">numeric</code> dans la même famille d'opérateurs ne fonctionnerait
   pas, du moins pas avec les sémantiques actuelles qui définissent que les
   valeurs de type <code class="type">numeric</code> sont converties en <code class="type">float8</code>
   pour la comparaison vers un <code class="type">float8</code>. Du fait de la précision
   limitée du type <code class="type">float8</code>, cela veut dire que des valeurs
   <code class="type">numeric</code> distinctes seraient considérées par la comparaison
   comme égales à la même valeur <code class="type">float8</code>, et par conséquent la loi
   de transitivé échouerait.
  </p><p>
   Une autre exigence pour les familles contenant plusieurs types est que les
   transtypages implicites ou de coercition binaire qui sont définis entre les
   types de données inclus dans la famille d'opérateurs ne doivent pas changer
   l'ordre de tri associé.
  </p><p>
   La raison pour laquelle les index B-tree nécessitent que ces lois soient
   vérifiées pour un même type de données devraient être tout à fait
   claires : sans celles-ci, il n'y a pas d'ordre avec lequel organiser
   les clés. En outre, les recherches d'index utilisant une clé de
   comparaison d'un type de données différent nécessitent que la comparaison
   se comporte sainement à travers deux types de données. Les extensions à
   trois types de données ou plus au sein d'une famille ne sont pas
   strictement requis par le mécanisme d'index B-tree lui-même, mais le
   planificateur se repose sur eux pour des besoins d'optimisation.
  </p></div></div></body></html>