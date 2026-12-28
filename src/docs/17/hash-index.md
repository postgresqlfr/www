---
title: "64.6. Index Hash"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indextypes.html">Méthodes d'accès natives des index</a></span> » <span class="breadcrumb-node">Index Hash</span><div class="supported-versions">Supported Versions: <a href="../18/hash-index.html">18</a> / <strong>17</strong> / <a href="../16/hash-index.html">16</a> / <a href="../15/hash-index.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="brin.html" title="64.5. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.5. Index BRIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indextypes.html" title="Chapitre 64. Méthodes d&#x27;accès natives des index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/hash-index.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="storage.html" title="Chapitre 65. Stockage physique de la base de données">Chapitre 65. Stockage physique de la base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 64\.6\. Index Hash { id="HASH-INDEX" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="hash-index.html#HASH-INTRO">64.6.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="hash-index.html#HASH-IMPLEMENTATION">64.6.2. Implémentation</a></span></dt></dl></div><a id="id-1.10.17.7.2" class="indexterm"></a></div>

### 64\.6\.1\. Aperçu { id="HASH-INTRO" }

<div class="pgContent"><p>
  <span class="productname">PostgreSQL</span> propose une implémentation d'index
  hash sur disque, qui est résistant aux crashs. Tout type de données peut
  être indexé par un index hash, y compris les types de données qui n'ont pas
  un ordre linéaire bien défini. Les index hash stockent seulement la valeur
  hachée de la donnée en cours d'indexation. De ce fait, il n'y a pas de
  restrictions sur la taille de la colonne en cours d'indexation.
 </p><p>
  Les index hash supportent seulement les index à une colonne et ne gèrent pas
  l'unicité des valeurs.
 </p><p>
  Les index hash acceptent uniquement l'opérateur <code class="literal">=</code>, donc
  les clauses WHERE qui spécifient des opérations sur des intervalles ne
  seront pas capables de tirer avantages des index hash.
 </p><p>
  Chaque ligne d'un index hash stocke la valeur hachée sur 4 octets, pas la
  valeur réelle de la colonne. Ceci a pour conséquence qu'un index hash peut
  être bien plus petit que le même index en B-tree lors de l'indexation de
  données volumineuses, telles que des UUID, des URL, etc. L'absence de la
  valeur dans la colonne rend aussi tous les parcours d'index à perte. Les
  index hash peuvent prendre part à des parcours d'index bitmap et à des
  parcours inverses.
 </p><p>
  Les index hash sont plus optimisés pour des charges de travail fortes en
  SELECT et UPDATE qui font des recherches d'égalité sur des tables
  volumineuses. Dans un index B-tree, les recherches doivent descendre dans
  l'arbre jusqu'à trouver le bloc feuille. Dans les tables avec des millions
  de lignes, cette descente peut augmenter le temps d'accès aux données.
  L'équivalent du bloc feuille dans un index hash est appelé un bloc bucket.
  Dans le cas d'un index hash, l'accès à ce bloc bucket est direct, réduisant
  ainsi le temps d'accès dans les tables volumineuses. Cette réduction des
  I/O logiques est encore plus prononcée sur les index/données qui sont plus
  volumineuses que le cache (shared_buffers) et la RAM.
 </p><p>
  Les index hash ont été conçus pour faire face à des distributions inégales
  des valeurs hachées. L'accès direct aux blocs bucket fonctionne bien si les
  valeurs hachées sont distribuées de façon égale. Quand des insertions
  remplissent le bloc bucket, des blocs overflow supplémentaires sont chaînés
  à ce bloc bucket, étendant localement le stockage des lignes d'index qui
  correspondent à cette valeur hachée. Lors du parcours d'un bucket pour
  l'exécution des requêtes, nous avons besoin de parcourir tous les blocs
  overflow. De ce fait, un index hash non balancé pourrait se révéler pire
  qu'un B-Tree en terme de nombre d'accès aux blocs requis pour certaines
  données.
 </p><p>
  En résultat des cas d'overflow, nous pouvons dire que les index hash sont
  préférables dans le cas de données uniques, ou tout du moins pratiquement
  uniques, ou de données avec un petit nombre de lignes par bucket. Une façon
  d'éviter les problèmes est d'exclure les valeurs très fréquentes de l'index
  en utilisant une condition d'index partiel mais ceci n'est pas réalisable
  dans beaucoup de cas.
 </p><p>
  Tout comme les B-Trees, les index hash réalisent de simples suppressions de
  lignes d'index. Une opération de maintenance supprime les lignes d'index
  connues pour pouvoir être supprimées sans risque (ceux dont le bit LP_DEAD
  de l'identifiant de l'élément est déjà initialisé). Si une insertion ne
  trouve pas d'espace disponible sur un bloc, nous essayons d'éviter de créer
  un nouveau bloc overflow en tentant de supprimer les lignes d'index mortes.
  La suppression ne peut survenir si le bloc est verrouillé à ce moment. La
  suppression des pointeurs d'index morts survient aussi lors du VACUUM.
 </p><p>
  S'il peut, VACUUM essaiera aussi de faire tenir les lignes d'index dans
  aussi peu de blocs overflow que possible, minimisant ainsi la chaîne
  d'overflow. Si un bloc overflow devient vide, les blocs d'overflow peuvent
  être recyclés pour réutilisation dans les autres buckets, bien que nous ne
  les renvoyons jamais au système d'exploitation. Il n'y a actuellement
  aucune fonctionnalité pour réduire un index hash, autrement qu'en le
  reconstruisant avec REINDEX. Il n'existe pas non plus de fonctionnalité
  pour réduire le nombre de buckets.
 </p><p>
  Les index hash peuvent étendre le nombre de blocs bucket au fur et à mesure
  de l'augmentation du nombre de lignes indexées. La correspondance clé de
  hachage - numéro de bucket est choisie pour que l'index puisse croître de
  façon incrémentale. Quand un nouveau bucket est à ajouter à l'index, un
  seul bucket existant devra être divisé, avec certains de ses
  enregistrements transférés dans le nouveau bucket suivant la correspondance
  mise à jour clé - numéro de bucket.
 </p><p>
  Cet agrandissement survient en avant-plan, ce qui pourrait augmenter la
  durée d'exécution des insertions par les utilisateurs. De ce fait, les
  index hash pourraient ne pas convenir pour des tables ayant un nombre de
  lignes augmentant rapidement.
 </p></div>

### 64\.6\.2\. Implémentation { id="HASH-IMPLEMENTATION" }

<div class="pgContent"><p>
  Il existe quatre types de blocs dans un index hash : le bloc de
  méta-données (bloc zéro), qui contient des informations de contrôle
  allouées statiquement ; les blocs des buckets principaux  les
  blocs overflow ; et les blocs bitmap qui conservent la trace des blocs
  overflow libérés et disponibles pour réutilisation. Dans un but
  d'adressage, les blocs bitmap sont vus comme un sous-ensemble des blocs
  overflow.
 </p><p>
  À la fois le parcours de l'index et l'insertion de lignes nécessitent de
  localiser le bucket où une ligne donnée doit être située. Pour faire cela,
  nous avons besoin du nombre de buckets, de la valeur haute
  (<span class="foreignphrase"><em class="foreignphrase">highmask</em></span>) et de la valeur basse
  (<span class="foreignphrase"><em class="foreignphrase">lowmask</em></span>) partir de le bloc de
  méta-données ; néanmoins, il n'est pas souhaitable pour des raisons de
  performance d'avoir à verrouiller le bloc de méta-données à chaque fois
  qu'il est nécessaire de réaliser cette opération.
 </p><p>
  Les blocs buckets primaires et les blocs overflow sont alloués
  indépendamment car n'importe quel index pourrait avoir plus ou moins de
  blocs overflow suivant son nombre de buckets. Le code des index hash
  utilise un ensemble intéressant de règles d'adressage pour accepter un
  nombre variable de blocs overflow sans avoir à déplacer des blocs buckets
  primaires après leur création.
 </p><p>
  Chaque ligne dans la table indexée est représentée par un seul enregistrement
  dans l'index hash. Les enregistrements de l'index hash sont stockés dans
  des blocs buckets et, s'ils existent, dans des blocs overflow. Nous
  accélérons les recherches en conservant les entrées d'index de tout bloc
  d'index triées par son code de hachage, permettant ainsi l'utilisation de
  recherche binaire dans un bloc d'index. Notez néanmoins qu'il n'y a pas de
  garantie d'un ordre des codes de hachage sur plusieurs blocs d'index d'un
  bucket.
 </p><p>
  Les algorithmes de division de bucket pour étendre un index hash sont trop
  complexes pour être mentionnés ici, mais ils sont décrits dans le fichier
  <code class="filename">src/backend/access/hash/README</code>. L'algorithme de
  division est garanti contre les crashs et peut être relancé s'il ne s'est
  pas terminé correctement.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="brin.html" title="64.5. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.5. Index BRIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indextypes.html" title="Chapitre 64. Méthodes d&#x27;accès natives des index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/hash-index.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="storage.html" title="Chapitre 65. Stockage physique de la base de données">Chapitre 65. Stockage physique de la base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/hash-index.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/hash.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
