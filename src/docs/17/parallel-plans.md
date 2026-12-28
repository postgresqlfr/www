---
title: "15.3. Plans parallélisés"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="parallel-query.html">Requêtes parallélisées</a></span> » <span class="breadcrumb-node">Plans parallélisés</span><div class="supported-versions">Supported Versions: <a href="../18/parallel-plans.html">18</a> / <strong>17</strong> / <a href="../16/parallel-plans.html">16</a> / <a href="../15/parallel-plans.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/parallel-plans.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="parallel-safety.html" title="15.4. Sécurité de la parallélisation">15.4. Sécurité de la parallélisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 15\.3\. Plans parallélisés { id="PARALLEL-PLANS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-SCANS">15.3.1. Parcours parallélisés</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-JOINS">15.3.2. Jointures parallélisées</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-AGGREGATION">15.3.3. Agrégations parallélisées</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-APPEND">15.3.4. Parallel Append</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-PLAN-TIPS">15.3.5. Conseils pour les plans parallélisés</a></span></dt></dl></div><p>
   Comme chaque <span class="foreignphrase"><em class="foreignphrase">worker</em></span> exécute la portion
   parallélisée du plan jusqu'à la fin, il n'est pas possible de prendre un
   plan de requête ordinaire et de l'exécuter en utilisant plusieurs
   <span class="foreignphrase"><em class="foreignphrase">workers</em></span>. Chaque
   <span class="foreignphrase"><em class="foreignphrase">worker</em></span> produirait une copie complète du
   jeu de résultats, donc la requête ne s'exécuterait pas
   plus rapidement qu'à la normale, et produirait des résultats incorrects.
   À la place, en interne, l'optimiseur considère la portion parallélisée du
   plan comme un <em class="firstterm">plan partiel</em> ; c'est-à-dire
   construit pour que chaque processus exécutant le plan ne génère qu'un
   sous-ensemble des lignes en sortie, et que chacune ait la garantie d'être
   générée par exactement un des processus participants. Habituellement, cela
   signifie que le parcours de la table directrice de la requête sera un
   parcours parallélisable (<span class="foreignphrase"><em class="foreignphrase">parallel-aware</em></span>).
  </p></div>

### 15\.3\.1\. Parcours parallélisés { id="PARALLEL-SCANS" }

<div class="pgContent"><p>
    Les types suivants de parcours de table sont actuellement
    parallélisables :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Lors d'un <span class="emphasis"><em>parcours séquentiel parallèle</em></span>, les blocs
       de la table seront divisés en groupe et partagés entre les processus
       participant au parcours. Chaque processus terminera le parcours de son
       groupe de blocs avant de demander un groupe supplémentaire.
      </p></li><li class="listitem"><p>
       Lors d'un <span class="emphasis"><em>parcours de bitmap parallèle</em></span>, un
       processus est choisi pour être le dirigeant
       (<span class="foreignphrase"><em class="foreignphrase">leader</em></span>). Ce processus effectue le
       parcours d'un ou plusieurs index et construit un bitmap indiquant quels
       blocs de la table doivent être visités. Ces blocs sont alors divisés entre
       les processus participants comme lors d'un parcours d'accès séquentiel.
       En d'autres termes, le parcours de la table est effectué
       en parallèle, mais le parcours d'index associé ne l'est pas.
      </p></li><li class="listitem"><p>
       Lors d'un <span class="emphasis"><em>parcours d'index parallèle</em></span> ou d'un
       <span class="emphasis"><em>parcours d'index seul parallèle</em></span>, les processus
       participants lisent les données depuis l'index chacun à leur tour.
       Actuellement, les parcours d'index parallèles ne sont
       supportés que pour les index B-tree. Chaque processus réclamera un seul
       bloc de l'index, et scannera et retournera toutes les lignes référencées
       par ce bloc ; les autres processus peuvent être en train de retourner
       des lignes d'un bloc différent de l'index au même moment. Les
       résultats d'un parcours d'index parallèle sont retournés triés au sein
       de chaque worker parallèle.
      </p></li></ul></div><p>

    Dans le futur, d'autres types de parcours pourraient supporter la
    parallélisation, comme les parcours d'index autres que B-tree.
   </p></div>

### 15\.3\.2\. Jointures parallélisées { id="PARALLEL-JOINS" }

<div class="pgContent"><p>
    Tout comme dans les plans non parallélisés, la table conductrice peut être
    jointe à une ou plusieurs autres tables en utilisant une boucle imbriquée,
    une jointure par hachage ou une jointure par tri-fusion. Le côté interne de
    la jointure peut être n'importe quel type de plan non parallélisé par
    ailleurs supporté par l'optimiseur, pourvu qu'il soit sans danger de le
    lancer au sein d'un worker parallèle. Suivant le type de jointure,
    la relation interne peut aussi être un plan parallélisé.
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Dans une <span class="emphasis"><em>boucle imbriquée</em></span>, le côté
      interne n'est jamais parallèle. Bien qu'il soit exécuté intégralement,
      c'est efficace si le côté interne est un parcours d'index, car les
      enregistrements extérieurs sont partagés entre les processus d'aide,
      et donc aussi les boucles qui recherchent les valeurs dans l'index.
     </p></li><li class="listitem"><p>
      Dans une <span class="emphasis"><em>jointure par tri-fusion</em></span>, le côté intérieur
      n'est jamais parallélisé et donc toujours exécuté intégralement. Ce peut
      être inefficace, surtout s'il faut faire un tri, car le travail et les
      résultats sont dupliqués dans tous les processus participants.
     </p></li><li class="listitem"><p>
      Dans une <span class="emphasis"><em>jointure par hachage</em></span> (sans l'adjectif
      « parallélisée »), le côté intérieur est exécuté intégralement
      par chaque processus participant pour fabriquer des copies identiques
      de la table de hachage. Cela peut être inefficace si cette table est
      grande ou le plan coûteux. Dans une <span class="emphasis"><em>jointure par hachage
       parallélisée</em></span>, le côté interne est un <span class="emphasis"><em>hachage
       parallèle</em></span> qui divise le travail sur une table de hachage
      partagée entre les processus participants.
     </p></li></ul></div></div>

### 15\.3\.3\. Agrégations parallélisées { id="PARALLEL-AGGREGATION" }

<div class="pgContent"><p>
    <span class="productname">PostgreSQL</span> procède à l'agrégation parallélisée
    en deux étapes. Tout d'abord, chaque processus de la
    partie parallélisée de la requête réalise une étape d'agrégation,
    produisant un résultat partiel pour chaque regroupement qu'il
    connaît. Ceci se reflète dans le plan par le nœud
    <code class="literal">PartialAggregate</code>. Puis les résultats partiels sont
    transférés au <span class="foreignphrase"><em class="foreignphrase">leader</em></span> via le nœud
    <code class="literal">Gather</code> ou <code class="literal">Gather Merge</code>. Enfin, le
    <span class="foreignphrase"><em class="foreignphrase">leader</em></span> réagrège les résultats partiels de
    tous les
    <span class="foreignphrase"><em class="foreignphrase">workers</em></span> pour produire le résultat final.
    Ceci apparaît dans le plan sous la forme d'un nœud
    <code class="literal">Finalize Aggregate</code>.
   </p><p>
    Comme le nœud <code class="literal">Finalize Aggregate</code> s'exécute sur le
    processus leader, les requêtes produisant un nombre relativement important
    de groupes en comparaison du nombre de lignes en entrée apparaîtront comme
    moins favorables au planificateur de requêtes. Par exemple, dans le pire
    scénario, le nombre de groupes vus par le nœud <code class="literal">Finalize
     Aggregate</code> pourrait être aussi grand que le nombre de lignes en
    entrée traitées par les processus workers à l'étape
    <code class="literal">Partial Aggregate</code>. Dans de tels cas, au niveau des
    performances il n'y a clairement aucun intérêt à utiliser
    l'agrégation parallélisée. Le planificateur de requêtes prend cela en
    compte lors du processus de planification et a peu de chances de choisir un
    agrégat parallélisé sur ce scénario.
   </p><p>
    L'agrégation parallélisée n'est pas supportée dans toutes les situations.
    Chaque agrégat doit être <a class="link" href="parallel-safety.html" title="15.4. Sécurité de la parallélisation">à parallélisation
     sûre</a> et doit avoir une fonction de combinaison. Si
    l'agrégat a un état de transition de type <code class="literal">internal</code>, il
    doit avoir des fonctions de sérialisation et de désérialisation. Voir
    <a class="xref" href="sql-createaggregate.html" title="CREATE AGGREGATE"><span class="refentrytitle">CREATE AGGREGATE</span></a> pour plus de détails. L'agrégation
    parallélisée n'est pas supportée si un appel à la fonction d'agrégat
    contient une clause <code class="literal">DISTINCT</code> ou <code class="literal">ORDER
     BY</code> ainsi que pour les agrégats d'ensembles triés ou quand la
    requête contient une clause <code class="literal">GROUPING SETS</code>. Elle ne peut
    être utilisée que si toutes les jointures impliquées dans la requête sont
    dans la partie parallélisée du plan.
   </p></div>

### 15\.3\.4\. Parallel Append { id="PARALLEL-APPEND" }

<div class="pgContent"><p>
    Quand <span class="productname">PostgreSQL</span> a besoin de combiner des
    lignes de plusieurs sources dans un seul ensemble de résultats, il
    utilise un nœud <code class="literal">Append</code> ou <code class="literal">MergeAppend</code>.
    Cela arrive souvent en implémentant un <code class="literal">UNION ALL</code> ou en
    parcourant une table partitionnée. Ces nœuds peuvent être utilisés dans des
    plans parallélisés aussi bien que dans n'importe quel autre plan.
    Cependant, dans un plan parallélisé, le planificateur peut utiliser un
    nœud <code class="literal">Parallel Append</code> à la place.
   </p><p>
    Quand un nœud <code class="literal">Append</code> est utilisé au sein d'un plan
    parallélisé, chaque processus exécutera les plans enfants dans l'ordre où
    ils apparaissent, de manière à ce que tous les processus participants
    coopèrent pour exécuter le premier plan enfant jusqu'à la fin, et passent
    au plan suivant à peu près au même moment. Quand un
    <code class="literal">Parallel Append</code> est utilisé à la place, l'exécuteur va
    par contre répartir les processus participants aussi uniformément que
    possible entre ses plans enfants, pour que les multiples plans enfants
    soient exécutés simultanément. Cela évite la contention, et évite aussi de
    payer le coût de démarrage d'un plan enfant dans les processus qui ne
    l'exécutent jamais.
   </p><p>
    À l'inverse d'un nœud <code class="literal">Append</code> habituel, qui ne peut
    avoir des enfants partiels que s'il est utilisé dans un plan parallélisé,
    un nœud <code class="literal">Parallel Append</code> peut avoir à la fois des plans
    enfants partiels et non partiels. Les enfants non partiels seront parcourus
    par un seul processus, puisque les parcourir plus d'une fois provoquerait
    une duplication des résultats. Les plans qui impliquent l'ajout de
    plusieurs ensembles de résultat peuvent alors parvenir à un
    parallélisme « à gros grains » même si des plans partiels
    efficaces ne sont pas possibles. Par exemple, soit une requête sur une
    table partitionnée, qui ne peut être implémentée efficacement qu'en
    utilisant un index qui ne supporte pas les parcours parallélisés. Le
    planificateur peut choisir un <code class="literal">Parallel Append</code> de
    l'<code class="literal">Index Scan</code> habituel  chaque parcours séparé
    de l'index devra être exécuté jusqu'à la fin par un seul processus, mais
    des parcours différents peuvent être exécutés au même moment par des
    processus différents.
   </p><p>
    <a class="xref" href="runtime-config-query.html#GUC-ENABLE-PARALLEL-APPEND">enable_parallel_append</a> peut être utilisé pour
    désactiver cette fonctionnalité.
   </p></div>

### 15\.3\.5\. Conseils pour les plans parallélisés { id="PARALLEL-PLAN-TIPS" }

<div class="pgContent"><p>
    Si une requête ne produit pas un plan parallélisé comme attendu,
    vous pouvez tenter de réduire <a class="xref" href="runtime-config-query.html#GUC-PARALLEL-SETUP-COST">parallel_setup_cost</a>
    ou <a class="xref" href="runtime-config-query.html#GUC-PARALLEL-TUPLE-COST">parallel_tuple_cost</a>.
    Bien sûr, ce plan pourrait bien se révéler plus lent que le plan sériel
    préféré par le planificateur, mais ce ne sera pas toujours le cas. Si
    vous n'obtenez pas un plan parallélisé même pour de très petites valeurs
    de ces paramètres (par exemple après les avoir définis tous les deux
    à zéro), le planificateur a peut-être une bonne raison pour ne pas le faire
    pour votre requête. Voir <a class="xref" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?">Section 15.2</a>
    et <a class="xref" href="parallel-safety.html" title="15.4. Sécurité de la parallélisation">Section 15.4</a> pour
    des explications sur les causes possibles.
   </p><p>
    Lors de l'exécution d'un plan parallélisé, vous pouvez utiliser
    <code class="literal">EXPLAIN (ANALYZE, VERBOSE)</code> qui affichera des
    statistiques par <span class="foreignphrase"><em class="foreignphrase">worker</em></span> pour chaque
    nœud du plan. Ce peut être utile pour déterminer si le travail
    est correctement distribué entre les nœuds du plan et plus
    généralement pour comprendre les caractéristiques de performance du plan.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/parallel-plans.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="parallel-safety.html" title="15.4. Sécurité de la parallélisation">15.4. Sécurité de la parallélisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/parallel-plans.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/parallel.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
