---
title: "52.5. Planificateur/Optimiseur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Planificateur/Optimiseur</span><div class="supported-versions">Supported Versions: <a href="../18/planner-optimizer.html">18</a> / <a href="../17/planner-optimizer.html">17</a> / <strong>16</strong> / <a href="../15/planner-optimizer.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="rule-system.html" title="52.4. Système de règles de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.4. Système de règles de PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/planner-optimizer.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="executor.html" title="52.6. Exécuteur">52.6. Exécuteur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.5\. Planificateur/Optimiseur { id="PLANNER-OPTIMIZER" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="planner-optimizer.html#PLANNER-OPTIMIZER-GENERATING-POSSIBLE-PLANS">52.5.1. Générer les plans possibles</a></span></dt></dl></div><p>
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
  </p></div>

### 52\.5\.1\. Générer les plans possibles { id="PLANNER-OPTIMIZER-GENERATING-POSSIBLE-PLANS" }

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="rule-system.html" title="52.4. Système de règles de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.4. Système de règles de PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/planner-optimizer.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="executor.html" title="52.6. Exécuteur">52.6. Exécuteur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/planner-optimizer.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/arch-dev.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
