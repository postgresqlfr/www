---
title: "67.2. Comportement des classes d'opérateur B-Tree"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="btree.html">Index B-Tree</a></span> » <span class="breadcrumb-node">Comportement des classes d'opérateur B-Tree</span><div class="supported-versions">Supported Versions: <a href="../16/btree-behavior.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="btree-intro.html" title="67.1. Introduction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.1. Introduction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="btree.html" title="Chapitre 67. Index B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/btree-behavior.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="btree-support-funcs.html" title="67.3. Fonctions de support B-Tree">67.3. Fonctions de support B-Tree <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 67\.2\. Comportement des classes d'opérateur B\-Tree { id="BTREE-BEHAVIOR" }

<div class="pgContent"><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="btree-intro.html" title="67.1. Introduction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.1. Introduction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="btree.html" title="Chapitre 67. Index B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/btree-behavior.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="btree-support-funcs.html" title="67.3. Fonctions de support B-Tree">67.3. Fonctions de support B-Tree <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/btree-behavior.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/btree.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
