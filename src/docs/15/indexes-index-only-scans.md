---
title: "11.9. Parcours d'index seul et index couvrants"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Parcours d'index seul et index couvrants</span><div class="supported-versions">Supported Versions: <a href="../18/indexes-index-only-scans.html">18</a> / <a href="../17/indexes-index-only-scans.html">17</a> / <a href="../16/indexes-index-only-scans.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexes-partial.html" title="11.8. Index partiels"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.8. Index partiels</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/indexes-index-only-scans.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-opclass.html" title="11.10. Classes et familles d&#x27;opérateurs">11.10. Classes et familles d&#x27;opérateurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.9\. Parcours d'index seul et index couvrants { id="INDEXES-INDEX-ONLY-SCANS" }

<div class="pgContent"><a id="id-1.5.10.12.2" class="indexterm"></a><a id="id-1.5.10.12.3" class="indexterm"></a><a id="id-1.5.10.12.4" class="indexterm"></a><a id="id-1.5.10.12.5" class="indexterm"></a><p>
  Tous les index dans <span class="productname">PostgreSQL</span> sont des index
  <em class="firstterm">secondaires</em>, ceci signifiant que chaque index
  est stocké séparément des données de la table (ce qui est appelé le
  <em class="firstterm">heap</em> dans la terminologie
  <span class="productname">PostgreSQL</span>). Ceci signifie que, dans un parcours
  d'index habituel, chaque récupération de ligne nécessite de récupérer les
  données de l'index et du heap. De plus, bien que les entrées d'un index
  correspondant à une condition <code class="literal">WHERE</code> indexable soient
  habituellement proches dans l'index, les lignes de la table qu'elles
  référencent peuvent se trouver n'importe où dans le heap. La portion
  accédée du heap pendant un parcours d'index implique donc beaucoup d'accès
  aléatoires au heap, ce qui peut être lent, tout particulièrement sur les
  disques magnétiques traditionnels. (Comme décrit dans <a class="xref" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples">Section 11.5</a>, les parcours de bitmap essaient de
  diminuer ce coût en réalisant les accès au heap de façon ordonnée, mais
  cette méthode a ses limites.)
 </p><p>
  Pour résoudre ce problème de performances, <span class="productname">PostgreSQL</span>
  supporte les <em class="firstterm">parcours d'index seul</em>, qui peuvent
  répondre aux requêtes à partir d'un index seul sans aucun accès au heap.
  L'idée de base est de renvoyer les valeurs directement à partir de chaque
  entrée dans l'index au lieu de consulter l'entrée associée dans le heap.
  Il existe deux restrictions fondamentales pour l'utilisation de cette
  méthode :

  </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
     Le type d'index doit supporter les parcours d'index seul. Les index
     B-tree peuvent toujours le faire. Les index GiST et SP-GiST supportent
     les parcours d'index seuls uniquement pour certaines classes d'opérateurs,
     mais pas pour les autres. D'autres types d'index n'ont aucun support.
     Le prérequis sous-jacent est que l'index doit enregistrer physiquement,
     ou être capable de reconstruire, les données originales pour chaque
     entrée d'index. En contre-exemple, les index GIN ne supportent pas les
     parcours d'index seul, car chaque entrée d'index contient typiquement
     seulement une partie de la valeur originale.
    </p></li><li class="listitem"><p>
     La requête doit référencer seulement les colonnes enregistrées dans
     l'index. Par exemple, avec un index sur les colonnes
     <code class="literal">x</code> et <code class="literal">y</code> d'une table qui a aussi une
     colonne <code class="literal">z</code>, ces requêtes peuvent utiliser des parcours
     d'index seul :
     </p><pre class="programlisting">
SELECT x, y FROM tab WHERE x = 'key';
SELECT x FROM tab WHERE x = 'key' AND y &lt; 42;
     </pre><p>
     alors que ces requêtes ne le peuvent pas :
     </p><pre class="programlisting">
SELECT x, z FROM tab WHERE x = 'key';
SELECT x FROM tab WHERE x = 'key' AND z &lt; 42;
     </pre><p>
     (Les index fonctionnels et les index partiels compliquent cette règle,
     comme expliquée ci-dessous.)
    </p></li></ol></div><p>
 </p><p>
  Si ces deux prérequis fondamentaux sont rencontrés, alors toutes les valeurs
  requises par la requête sont disponibles dans l'index, donc un parcours
  d'index seul est physiquement possible. Mais il existe un prérequis
  supplémentaire pour tout parcours de table dans
  <span class="productname">PostgreSQL</span> : il doit vérifier que chaque
  ligne récupérée est <span class="quote">« <span class="quote">visible</span> »</span> dans le cadre du snapshot
  MVCC de la requête, comme indiqué dans <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a>. Les
  informations de visibilité ne sont pas enregistrées dans les entrées de
  l'index, uniquement dans les entrées de la table. Donc a priori, cela
  voudrait dire que chaque récupération de ligne nécessite un accès au heap
  de la table. Et c'est bien le cas si la ligne de la table a été modifiée
  récemment. Néanmoins, pour les données changeant peu, il y a toujours un
  moyen de contourner ce problème. <span class="productname">PostgreSQL</span> trace
  pour chaque page dans le heap de la table, si toutes les lignes enregistrées
  dans cette page sont suffisamment anciennes pour être visibles par toutes
  les transactions en cours et futures. Cette information est enregistrée dans
  un bit de la <em class="firstterm">carte de visibilité</em> de la table. Un
  parcours d'index seul, pour trouver une entrée d'index candidate, vérifie
  le bit de la carte de visibilité pour la page correspondante du heap. Si
  ce bit est vrai, la ligne est connue comme étant visible et donc la donnée
  peut être renvoyée sans plus de tests. Dans le cas contraire, l'entrée heap
  doit être visitée pour trouver si elle est visible, donc aucune amélioration
  des performances n'est obtenue par rapport à un parcours d'index standard.
  Même dans le cas d'une réussite, cette approche remplace des accès au heap
  par des accès à la carte de visibilité. Comme la carte de visibilité est
  quatre fois plus petite que le heap qu'elle décrit, moins d'accès IO sont
  nécessaires pour accéder à l'information. Dans la plupart des cas, la carte
  de visibilité reste en mémoire tout le temps.
 </p><p>
  En bref, quand un parcours d'index seul est possible d'après les deux
  prérequis fondamentaux, son utilisation ne sera réellement intéressante
  que si une faction significative des blocs du heap de la table ont leur
  bit all-visible configuré. Mais les tables dont une large fraction des
  lignes ne changent pas sont habituellement suffisantes pour que ce type
  de parcours se révèle très utile en pratique.
 </p><p>
  <a id="id-1.5.10.12.10.1" class="indexterm"></a>
  Pour une utilisation efficace de la fonctionnalité du parcours d'index seul,
  vous pourriez choisir de créer un <em class="firstterm">index couvrant</em>, qui
  est un index conçu spécifiquement pour inclure les colonnes nécessaires pour
  un type particulier de requêtes que vous exécutez fréquemment. Comme les
  requêtes ont typiquement besoin de récupérer plus de colonnes que de colonnes
  incluses dans la recherche, <span class="productname">PostgreSQL</span> vous permet
  de créer un index pour lequel certaines colonnes ne sont qu'une
  <span class="quote">« <span class="quote">charge</span> »</span> et ne peuvent pas faire partie de la recherche. Ceci se
  fait en ajoutant la clause <code class="literal">INCLUDE</code> avec la liste des
  colonnes supplémentaires. Par exemple, si vous exécutez fréquemment des requêtes
  comme :
  </p></div>

```sql
SELECT y FROM tab WHERE x = 'key';
  
```

<div class="pgContent"><p>
  l'approche habituelle pour accélérer de telles requêtes est de créer un index
  uniquement sur <code class="literal">x</code>. Néanmoins, un index défini comme
  </p></div>

```sql
CREATE INDEX tab_x_y ON tab(x) INCLUDE (y);
  
```

<div class="pgContent"><p>
  peut gérer ces requêtes sous la forme de parcours d'index seul, car les
  valeurs de <code class="literal">y</code> peuvent être obtenues de l'index sans
  visiter la table.
 </p><p>
  Comme la colonne <code class="literal">y</code> ne fait pas partie des clés
  de recherche de l'index, elle n'a pas besoin d'être d'un type de donnée
  que l'index peut gérer ; la valeur est simplement enregistrée dans
  l'index et n'est pas interprétée par la machinerie de l'index. De plus,
  si l'index est un index unique, autrement dit
  </p></div>

```sql
CREATE UNIQUE INDEX tab_x_y ON tab(x) INCLUDE (y);
  
```

<div class="pgContent"><p>
  la condition d'unicité s'applique uniquement à la colonne
  <code class="literal">x</code>, et non pas à la combinaison
  <code class="literal">x</code> et <code class="literal">y</code>. (Une clause
  <code class="literal">INCLUDE</code> peut aussi être écrite dans les contraintes
  <code class="literal">UNIQUE</code> et <code class="literal">PRIMARY KEY</code>, fournissant
  une syntaxe alternative pour configurer ce type d'index.)
 </p><p>
  Il est conseillé d'être conservateur sur l'ajout de colonnes non-clés dans
  un index, tout spécialement les colonnes volumineuses. Si un enregistrement
  d'index dépasse la taille maximale autorisée pour ce type d'index,
  l'insertion de données échouera. Dans tous les cas, les colonnes non-clés
  dupliquent les données de la table et augmentent la taille de l'index, ce
  qui peut ralentir les recherches. Et rappelez-vous qu'il y a peu d'intérêt
  d'inclure des colonnes non-clés dans un index, sauf si la table change très
  doucement pour qu'un parcours d'index seul n'ait pas besoin d'accéder à la
  table. Si la ligne de la table doit être visitée, cela ne coûte rien de
  récupérer la valeur de la colonne dans la table. Les autres restrictions
  sont que les expressions ne sont actuellement pas supportées dans les
  colonnes incluses, et que seuls les index B-tree, GiST et SP-GiST supportent
  actuellement les colonnes incluses.
 </p><p>
  Avant que <span class="productname">PostgreSQL</span> ne dispose de la
  fonctionnalité <code class="literal">INCLUDE</code>, les utilisateurs créaient
  parfois des index couvrants en ajoutant les colonnes non-clés comme des
  colonnes d'index habituels, par exemple
  </p></div>

```sql
CREATE INDEX tab_x_y ON tab(x, y);
  
```

<div class="pgContent"><p>
  même s'ils n'avaient jamais l'intention d'utiliser <code class="literal">y</code>
  comme partie de la clause <code class="literal">WHERE</code>. Ceci fonctionne bien
  tant que les colonnes supplémentaires sont les dernières colonnes ; il
  est déconseillé de les ajouter comme premières colonnes pour les raisons
  expliquées dans <a class="xref" href="indexes-multicolumn.html" title="11.3. Index multicolonnes">Section 11.3</a>. Néanmoins, cette
  méthode ne supporte pas le cas où vous voulez que l'index assure l'unicité
  des colonnes clés.
 </p><p>
  La <em class="firstterm">troncature de suffixe</em> supprime toujours les
  colonnes non-clé des niveaux supérieurs du B-Tree. En tant que colonnes de
  charge utile, elles ne sont jamais utilisées pour guider des parcours
  d'index. Le processus de troncature supprime également une ou plusieurs
  colonne(s) clé quand le reste du préfixe de colonnes(s) se montre suffisant
  pour décrire les tuples du plus bas niveau de B-Tree. Dans la pratique, les
  index couvrants sans clause <code class="literal">INCLUDE</code> évitent souvent de
  stocker les colonnes qui sont de la charge utile effective dans les niveaux
  supérieurs. Cependant, définir explicitement les colonnes de charge utile
  comme colonnes non-clé permet de conserver des tuples de petite taille dans
  les niveaux supérieurs <span class="emphasis"><em>de manière fiable</em></span>.
 </p><p>
  En principe, les parcours d'index seul peuvent être utilisés avec des index
  fonctionnels. Par exemple, avec un index sur <code class="literal">f(x)</code> où
  <code class="literal">x</code> est une colonne de table, il est possible de
  l'utiliser avec la requête suivante :
  </p></div>

```sql
SELECT f(x) FROM tab WHERE f(x) < 1;
  
```

<div class="pgContent"><p>
  pour un parcours d'index seul ; et c'est très intéressant si
  <code class="literal">f()</code> est une fonction coûteuse à l'exécution. Néanmoins,
  l'optimiseur de <span class="productname">PostgreSQL</span> n'est pas très
  intelligent actuellement avec de tels cas. Il considère qu'une requête
  est réalisable avec un parcours d'index seul uniquement quand toutes les
  <span class="emphasis"><em>colonnes</em></span> nécessaires pour la requête sont disponibles
  à partir de l'index. Dans cet exemple, <code class="literal">x</code> n'est pas
  nécessaire, sauf dans le contexte <code class="literal">f(x)</code>, mais le
  planificateur ne le remarque pas et conclut qu'un parcours d'index seul
  n'est pas possible. Si un parcours d'index seul semble suffisamment
  intéressant, ceci peut être contourné en ajoutant <code class="literal">x</code>
  comme colonne incluse, par exemple
  </p></div>

```sql
CREATE INDEX tab_f_x ON tab (f(x)) INCLUDE (x);
  
```

<div class="pgContent"><p>
  Si le but
  est d'éviter de recalculer <code class="literal">f(x)</code>, une autre astuce est que
  l'optimiseur ne fera pas forcément une correspondance entre les
  utilisations de <code class="literal">f(x)</code> qui ne sont pas dans les clauses
  <code class="literal">WHERE</code> indexables et la colonne de l'index. Généralement,
  le test sera efficace pour les requêtes simples comme indiquées ci-dessus,
  mais pas pour les requêtes qui impliquent des jointures. Ces déficiences
  pourraient être corrigées dans les versions futures de
  <span class="productname">PostgreSQL</span>.
 </p><p>
  Les index partiels ont aussi des interactions intéressantes avec les parcours
  d'index seul. Considérez l'index partiel indiqué dans <a class="xref" href="indexes-partial.html#INDEXES-PARTIAL-EX3" title="Exemple 11.3. Mettre en place un index d'unicité partielle">Exemple 11.3</a> :
  </p></div>

```sql
CREATE UNIQUE INDEX tests_success_constraint ON tests (subject, target)
    WHERE success;
  
```

<div class="pgContent"><p>
  En principe, nous pouvons faire un parcours d'index seul sur cet index pour
  satisfaire une requête du type :
  </p></div>

```sql
SELECT target FROM tests WHERE subject = 'some-subject' AND success;
  
```

<div class="pgContent"><p>
  Mais il reste un problème : la clause <code class="literal">WHERE</code> fait
  référence à <code class="literal">success</code> qui n'est pas disponible comme colonne
  de résultat de l'index. Néanmoins, un parcours d'index seul est possible
  parce que le plan n'a pas besoin de vérifier de nouveau cette partie de la
  clause <code class="literal">WHERE</code> à l'exécution : toutes les entrées
  trouvées dans l'index ont obligatoirement <code class="literal">success = true</code>,
  donc il n'est pas nécessaire de le vérifier explicitement dans le plan. Les
  versions 9.6 et ultérieures de <span class="productname">PostgreSQL</span>
  reconnaîtront de tels cas et permettront aux parcours d'index seul d'être
  générés, mais les anciennes versions ne le pourront pas.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexes-partial.html" title="11.8. Index partiels"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.8. Index partiels</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/indexes-index-only-scans.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-opclass.html" title="11.10. Classes et familles d&#x27;opérateurs">11.10. Classes et familles d&#x27;opérateurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/indexes-index-only-scans.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indices.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
