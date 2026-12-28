---
title: "67.4. Implémentation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="btree.html">Index B-Tree</a></span> » <span class="breadcrumb-node">Implémentation</span><div class="supported-versions">Supported Versions: <a href="../16/btree-implementation.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="btree-support-funcs.html" title="67.3. Fonctions de support B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.3. Fonctions de support B-Tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="btree.html" title="Chapitre 67. Index B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/btree-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gist.html" title="Chapitre 68. Index GiST">Chapitre 68. Index GiST <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 67\.4\. Implémentation { id="BTREE-IMPLEMENTATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="btree-implementation.html#BTREE-STRUCTURE">67.4.1. Structure B-Tree</a></span></dt><dt><span class="sect2"><a href="btree-implementation.html#BTREE-DELETION">67.4.2. Suppression ascendante d'index</a></span></dt><dt><span class="sect2"><a href="btree-implementation.html#BTREE-DEDUPLICATION">67.4.3. Dédoublement</a></span></dt></dl></div><p>
   Cette section couvre les détails de l'implémentation des index B-Tree qui
   peuvent être utiles pour les utilisateurs avancés. Voir
   <code class="filename">src/backend/access/nbtree/README</code> dans les sources de
   la distribution pour une description plus en détails de l'implémentation du
   B-Tree.
  </p></div>

### 67\.4\.1\. Structure B\-Tree { id="BTREE-STRUCTURE" }

<div class="pgContent"><p>
    Les index B-Tree de <span class="productname">PostgreSQL</span> sont des
    structures arborescentes multi-niveaux, où chaque niveau de l'arbre peut
    être utilisé comme une liste doublement chaînée de pages. Une seule
    métapage est stockée à une position fixe au début du premier segment de
    fichier de l'index. Toutes les autres pages sont soit des pages feuilles,
    soit des pages internes. Les pages feuilles sont les pages de plus bas
    niveau de l'arbre. Tous les autres niveaux consistent en des pages
    internes. Chaque page feuille contient des tuples qui pointent sur les
    enregistrements en table. Chaque page interne contient des tuples qui
    pointent vers le niveau inférieur suivant dans l'arbre. En général, 99%
    des pages sont des pages feuilles. Aussi bien les pages internes que les
    pages feuilles emploient le format standard de page décrit dans <a class="xref" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Section 73.6</a>.
   </p><p>
    Des nouvelles pages feuilles sont ajoutées à un index B-Tree quand un
    tuple entrant ne peut pas tenir dans une page feuille existante. Une
    opération de <em class="firstterm">fractionnement de page</em> a alors lieu et
    libère de la place pour les éléments qui appartiennent à la page
    surchargée en déplaçant une portion de ces éléments dans une nouvelle
    page. Le fractionnement de page doit aussi insérer un <em class="firstterm">lien
     descendant</em> vers la nouvelle page dans la page parente, ce qui
    peut causer à son tour le fractionnement du parent. Le fractionnement de
    page se produit en <span class="quote">« <span class="quote">cascade vers les niveaux supérieurs</span> »</span> de
    façon récursive. Si la page racine ne peut finalement pas porter le lien
    descendant, une opération de <em class="firstterm">fractionnement de page
     racine</em> se produit. Elle ajoute un nouveau niveau dans la
    structure arborescente en créant une nouvelle page racine un niveau au
    dessus de la page racine d'origine.
   </p></div>

### 67\.4\.2\. Suppression ascendante d'index { id="BTREE-DELETION" }

<div class="pgContent"><p>
    Les index B-Tree n'ont pas directement connaissance que sous MVCC, il peut
    y avoir plusieurs versions existantes de la même ligne logique d'une
    table ; pour un index, chaque ligne est un objet indépendant qui a
    besoin de sa propre entrée d'index. Le <span class="quote">« <span class="quote">renouvellement des
    versions</span> »</span> (<span class="foreignphrase"><em class="foreignphrase">version churn</em></span> dans la
    version originale) des lignes peut parfois s'accumuler et nuire à la
    latence et au débit des requêtes. Ceci se produit typiquement avec des
    charges élevées en <code class="command">UPDATE</code> où la plupart des mises à
    jour individuelles ne peuvent appliquer
    l'<a class="link" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">optimisation <acronym class="acronym">HOT</acronym>.</a>
    Changer la valeur de seulement une colonne
    couverte par un index durant un <code class="command">UPDATE</code> nécessite
    <span class="emphasis"><em>toujours</em></span> un nouveau ensemble d'entrées
    d'index  --  un pour <span class="emphasis"><em>chaque et tous les</em></span> index sur
    la table. Notons en particulier que cela inclut les index qui ne sont pas
    <span class="quote">« <span class="quote">modifiés logiquement</span> »</span> par la commande
    <code class="command">UPDATE</code>. Tous les index nécessiteront une entrée
    d'index physique successeur qui pointe vers la dernière version en table.
    Chaque nouvelle entrée à l'intérieur de chaque index aura besoin, en
    général, de coexister avec l'entrée <span class="quote">« <span class="quote">modifiée</span> »</span> originale
    pour une courte période de temps (typiquement jusque peu après que la
    transaction de l'<code class="command">UPDATE</code> soit validée).
   </p><p>
    Les index B-Tree suppriment de manière incrémentielle les entrées d'index
    de renouvellement de version en effectuant des passes de
    <em class="firstterm">suppression ascendante de l'index</em>. Chaque passe de
    suppression est déclenchée en réaction à un <span class="quote">« <span class="quote">fractionnement de page
    de renouvellement de version</span> »</span> anticipée. Ceci se produit avec les
    index qui ne sont pas modifiés logiquement par les déclarations
    <code class="command">UPDATE</code>, dans lesquels des accumulations concentrées de
    versions obsolètes dans des blocs particuliers auraient lieu autrement.
    Un fractionnement de bloc sera normalement évité, bien qu'il est possible
    que certains niveaux d'implémentation d'heuristique échoueront même à
    identifier et à supprimer une ligne à renouveller
    (<span class="foreignphrase"><em class="foreignphrase">garbage tuple</em></span> dans la version originale)
    d'index (dans ce cas, un fractionnement de bloc ou une passe de
    dédoublement résout le problème de l'entrée d'une nouvelle ligne qui ne
    rentre pas dans le bloc feuille). Le pire nombre de versions que
    n'importe quel parcours d'index doit traverser (pour n'importe quel
    enregistrement unique logique) est un contributeur important pour la
    réactivité et le débit globaux du système. Une passe de suppression
    ascendante d'index cible les lignes à renouveller supposées dans un bloc
    feuille unique par des distinctions <span class="emphasis"><em>qualitatives</em></span>
    impliquant enregistrements logiques et versions. Ceci diffère des
    nettoyages d'index <span class="quote">« <span class="quote">descendants</span> »</span> effectués par les processus
    de l'autovacuum, qui sont déclenchés quand certains seuils
    <span class="emphasis"><em>quantitatifs</em></span> au niveau table sont dépassés
    (voir <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="25.1.6. Le démon auto-vacuum">Section 25.1.6</a>).
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les opérations de suppression effectuées à l'intérieur des index B-Tree
     ne sont pas toutes des opérations de suppression ascendantes. Il y a une
     catégorie de suppression d'entrées d'index : <em class="firstterm">la
     suppression d'entrée d'index simple</em>
     (<span class="foreignphrase"><em class="foreignphrase">simple index tuple deletion</em></span> en version
     originale). C'est une opération de maintenance différée qui supprime les
     entrées d'index en toute sécurité (ceux dont le bit
     <code class="literal">LP_DEAD</code> de son élément identifiant est déjà affecté).
     Comme les suppressions ascendantes d'index, la suppression d'index
     simple a lieu au moment où un fractionnement de bloc est attendu comme
     moyen d'éviter ce fractionnement.
    </p><p>
     La suppression simple est opportuniste dans le sens où elle peut
     seulement s'effectuer quand les parcours récents d'index mettent à jour
     les bits <code class="literal">LP_DEAD</code> des éléments affectés lors d'une
     passe. Avant <span class="productname">PostgreSQL</span> 14, la seule
     catégorie de suppression B-Tree était la suppression simple. Les
     principales différences entre elle et les suppressions ascendantes sont
     que seule la première est dirigée de manière opportuniste par l'activité
     des passes de parcours d'index, tandis que la nouvelle ne cible
     spécifiquement que le renouvellement de version des
     <code class="command">UPDATE</code> qui ne modifient pas logiquement les colonnes
     indexées.
    </p></div><p>
    Les suppressions ascendantes d'index effectuent la grande majorité des
    nettoyages des entrées à renouveller d'index pour certains index et
    certaines charges de travail. C'est le cas pour les index B-Tree sujets à
    un renouvellement de version significatif par les
    <code class="command">UPDATE</code> qui ne modifient logiquement que rarement ou
    jamais les colonnes couvertes par l'index. La valeur moyenne et la pire
    valeur possible de versions par enregistrement logique peuvent être
    maintenues basses grâce aux passes incrémentales de suppression ciblée.
    Il est possible que la taille sur disque de certains index n'augmentera
    jamais même d'un simple bloc malgré un renouvellement de version
    <span class="emphasis"><em>continu</em></span> par les <code class="command">UPDATE</code>. Même si
    cela était le cas, un <span class="quote">« <span class="quote">nettoyage</span> »</span> exhaustif par une
    opération <code class="command">VACUUM</code> (typiquement exécutée par un
    processus autovacuum), sera éventuellement requis comme une partie de
    nettoyage <span class="emphasis"><em>collectif</em></span> de la table et chacun de ses
    index.
   </p><p>
    À la différence du <code class="command">VACUUM</code>, la suppression ascendante
    d'index ne fournit pas de solides garanties pour déterminer quel peut
    être la plus ancienne entrée à renouveller dans l'index. Aucun index ne
    peut permettre de conserver des entrées d'index <span class="quote">« <span class="quote">à renouvellement
    flottant</span> »</span> qui seront morts avant le moment de conservation limite
    partagé collectivement par la table et tous ses index. Cette constante
    fondamentale au niveau table implique qu'il est sans danger de recycler
    les <acronym class="acronym">TID</acronym> d'une table. C'est ainsi qu'il est possible
    pour les enregistrements logiques distincts de réutiliser les mêmes
    <acronym class="acronym">TID</acronym> dans une table au cours du temps (bien que cela ne
    peut jamais se produire avec deux enregistrements logiques dont
    l'espérance de vie couvre le même cycle <code class="command">VACUUM</code>).
   </p></div>

### 67\.4\.3\. Dédoublement { id="BTREE-DEDUPLICATION" }

<div class="pgContent"><p>
    Un doublon est un tuple de page feuille (un tuple qui pointe sur un
    enregistrement en table) où <span class="emphasis"><em>toutes</em></span> les valeurs des
    colonnes clés de l'index correspondent aux valeurs de colonnes respectives
    d'au moins un autre tuple de page feuille dans le même index. Les tuples
    doublons sont assez communs en pratique. Les index B-Tree peuvent utiliser
    une représentation spéciale gérant efficacement l'espace pour les doublons
    lorsqu'une fonctionnalité est activée : le
    <em class="firstterm">dédoublement</em>.
   </p><p>
    Le dédoublement fonctionne en fusionnant périodiquement les groupes d'enregistrements
    doublons ensemble, formant une <em class="firstterm">liste d'affectation</em> unique pour
    chaque groupe. Le ou les valeurs de colonnes clés n'apparaissent qu'une
    fois dans cette représentation. Elles sont suivies par un tableau trié des
    <acronym class="acronym">TID</acronym> pointant sur les lignes en table. Ceci réduit
    significativement la taille de stockage des index où chaque valeur (ou
    chaque combinaison distincte de valeur de colonne) apparait plusieurs fois
    en moyenne. La latence des requêtes peut sensiblement diminuer. Le débit
    général des requêtes peut augmenter sensiblement. Le coût supplémentaire
    de la routine de vacuum d'index peut aussi être notablement réduite.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Le dédoublement B-Tree est tout aussi efficace avec des
     <span class="quote">« <span class="quote">duplicats</span> »</span> contenant une valeur NULL, même si les valeurs
     NULL ne sont jamais égales d'après l'opérateur <code class="literal">=</code> de
     toute classe d'opérateurs B-Tree. Pour toute implémentation comprenant la
     structure disque B-Tree, NULL est simplement une autre valeur du domaine
     des valeurs indexées.
    </p></div><p>
    Le processus de dédoublement se déroule avec le moins d'effort possible,
    quand un nouveau élément est inséré et ne peut rentrer dans une page
    feuille existante, mais seulement quand la suppression d'entrée d'index
    ne peut pas libérer suffisamment d'espace pour le nouvel élément
    (typiquement la suppression est brièvement considérée puis ignorée).
    Contrairement à la liste chainée d'enregistrements GIN, la liste chainée
    d'enregistrements B-Tree n'a pas besoin de s'étendre à chaque fois qu'un
    nouveau doublon est inséré ; ils sont simplement une représentation
    physique différente du contenu logique de la page feuille. Ce concept
    priorise l'uniformité des performances sur des charges de travail mixte
    en lecture-écriture. La plupart des applications clientes verront un
    bénéfice modéré sur les performances en utilisant le dédoublement. Le
    dédoublement est activé par défaut.
   </p><p>
    <code class="command">CREATE INDEX</code> et <code class="command">REINDEX</code> appliquent
    la déduplication pour créer les listes de lignes, bien que la stratégie
    utilisée soit un peu différente. Chaque groupe de lignes ordinaires
    dupliquées rencontré dans l'entrée triée prise à partir de la table est
    assemblé en une liste <span class="emphasis"><em>avant</em></span> d'être ajouté à la page
    feuille en cours. Les listes individuelles sont assemblées avec autant de
    <acronym class="acronym">TID</acronym> que possible. Les pages feuilles sont écrites de la
    façon habituelle, sans passe de déduplication séparée. Cette stratégie
    convient bien à <code class="command">CREATE INDEX</code> et
    <code class="command">REINDEX</code> car ce sont des opérations de groupe en lot
    unique.
   </p><p>
    Les charges de travail majoritaires en écriture et qui ne bénéficient pas
    du dédoublement du fait qu'il y a peu ou pas de doublons dans les index,
    encoureront une pénalité stable et légère de performance (sauf si le
    dédoublement est explicitement désactivé). Le paramètre de stockage
    <code class="literal">deduplicate_items</code> peut être utilisé pour désactiver le
    dédoublement au niveau de chaque index. Il n'y a jamais de pénalité de
    performance avec des charges de travail en lecture seule, puisque la
    lecture de liste chainée des tuples est au moins aussi efficace que la
    lecture de la représentation standard des tuples. Désactiver le
    dédoublement n'est en général pas utile.
   </p><p>
    Il est parfois possible pour des index uniques (autant que pour des
    contraintes uniques) d'utiliser le dédoublement. Cela permet aux blocs
    feuilles d'<span class="quote">« <span class="quote">absorber</span> »</span> temporairement les doublons
    supplémentaires des renouvellement de version. Le dédoublement des index
    uniques augmente les suppressions ascendantes d'index, spécialement dans
    les cas où une longue transaction garde un instantané qui bloque la
    collecte des éléments à nettoyer. Le but est de gagner du temps pour que
    la stratégie de suppression ascendante d'index devienne encore efficace.
    Retarder les fractionnements de blocs jusqu'à ce qu'une transaction
    longue finisse naturellement peut permettre à une passe de suppression
    ascendante de réussir là où une passe de suppression précédente a
    échoué.
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Une heuristique particulière est utilisée pour déterminer si une passe de
     dédoublement peut prendre place dans un index unique. Elle peut souvent
     directement passer au fractionnement de page feuille, évitant ainsi une
     pénalité de performance par gaspillage de cycles de dédoublement
     inutiles. Si vous êtes préoccupés par le coût additionnel du
     dédoublement, veuillez considérer le paramètre <code class="literal">deduplicate_items
      = off</code> de manière sélective. Conserver le dédoublement activé
     par index distinct n'a guère d'impacts uniques.
    </p></div><p>
    Le dédoublement ne peut pas être utilisé dans tous les cas à cause des
    restrictions au niveau de l'implémentation. L'innocuité du dédoublement
    est déterminé quand <code class="command">CREATE INDEX</code> ou
    <code class="command">REINDEX</code> est exécutée.
   </p><p>
    Notez que le dédoublement est considéré comme non sécurisé et ne peut être
    utilisé dans les cas suivants qui impliquent des différences
    significatives au niveau sémantique parmi des données identiques :
   </p><p>
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       <code class="type">text</code>, <code class="type">varchar</code>, et <code class="type">char</code> ne
       peuvent être dédoublonnés quand une collation <span class="emphasis"><em>non
        déterministique</em></span> est utilisée. La différence de casse et des
       accents doit être préservée parmi les données égales.
      </p></li><li class="listitem"><p>
       <code class="type">numeric</code> ne peut pas utilisé le dédoublonnement. La
       précision des nombres doit être préservée parmi les données identiques.
      </p></li><li class="listitem"><p>
       <code class="type">jsonb</code> ne peut être dédoublonné, depuis que la classe
       d'opérateur B-Tree pour le type <code class="type">jsonb</code> utilise en interne
       un type <code class="type">numeric</code>.
      </p></li><li class="listitem"><p>
       <code class="type">float4</code> et <code class="type">float8</code> ne peuvent être
       dédoublonnés. Ces types ont une représentation distincte pour
       <code class="literal">-0</code> et <code class="literal">0</code>, qui sont cependant
       considérés égaux. Cette différence doit être préservée.
      </p></li></ul></div><p>
   </p><p>
    Une autre restriction au niveau de l'implémentation existe et pourra être
    levée dans une version future de <span class="productname">PostgreSQL</span>:
   </p><p>
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Les types conteneur (tel que les types compostes, tableaux ou
       intervalle) ne peuvent être dédoublonnés.
      </p></li></ul></div><p>
   </p><p>
    Une autre restriction au niveau de l'implémentation s'applique quel que
    soient les classes d'opérateurs ou collations employées :
   </p><p>
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Les index <code class="literal">INCLUDE</code> ne peuvent pas être dédoublonnés.
      </p></li></ul></div><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="btree-support-funcs.html" title="67.3. Fonctions de support B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.3. Fonctions de support B-Tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="btree.html" title="Chapitre 67. Index B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/btree-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gist.html" title="Chapitre 68. Index GiST">Chapitre 68. Index GiST <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/btree-implementation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/btree.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
