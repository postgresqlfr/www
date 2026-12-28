---
title: "64.4. Considérations sur le verrouillage d'index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Considérations sur le verrouillage d'index</span><div class="supported-versions">Supported Versions: <a href="../18/index-locking.html">18</a> / <a href="../17/index-locking.html">17</a> / <strong>16</strong> / <a href="../15/index-locking.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="index-scanning.html" title="64.3. Parcours d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.3. Parcours d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 64. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/index-locking.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-unique-checks.html" title="64.5. Vérification de l&#x27;unicité par les index">64.5. Vérification de l&#x27;unicité par les index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 64\.4\. Considérations sur le verrouillage d'index { id="INDEX-LOCKING" }

<div class="pgContent"><p>
   Les méthodes d'accès aux index doivent gérer des mises à jour
   concurrentes de l'index par plusieurs processus.
   Le système principal de <span class="productname">PostgreSQL</span> obtient
   <code class="literal">AccessShareLock</code> sur l'index lors d'un parcours d'index et
   <code class="literal">RowExclusiveLock</code> lors de sa mise à jour (ce qui inclut le
   <code class="command">VACUUM</code> simple). Comme ces types de
   verrous ne sont pas conflictuels, la méthode d'accès est responsable de la
   finesse du verrouillage dont elle a besoin. Un verrou de type
   <code class="literal">ACCESS EXCLUSIVE</code> sur l'intégralité de l'index entier
   n'est posé qu'à la création de l'index, sa destruction ou lors d'un
   <code class="literal">REINDEX</code> (un verrou <code class="literal">SHARE UPDATE
   EXCLUSIVE</code> est pris à la place avec l'option
   <code class="literal">CONCURRENTLY</code>).
  </p><p>
   Construire un type d'index qui supporte les mises à jour concurrentes
   requiert une analyse complète et subtile. Pour les
   types d'index B-tree et hash, on peut lire les implications sur les décisions
   de conception dans
   <code class="filename">src/backend/access/nbtree/README</code> et
   <code class="filename">src/backend/access/hash/README</code>.
  </p><p>
   En plus des besoins de cohérence interne de l'index, les mises à jour
   concurrentes créent des problèmes de cohérence entre la table parente
   (<span class="foreignphrase"><em class="foreignphrase">heap</em></span>)
   et l'index. Comme <span class="productname">PostgreSQL</span> sépare les accès
   et les mises à
   jour de la table et ceux de l'index, il existe des fenêtres temporelles
   pendant lesquelles l'index et l'en-tête peuvent être incohérents. Ce problème
   est géré avec les règles suivantes :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      une nouvelle entrée dans la table est effectuée avant son entrée
      dans l'index. (Un parcours d'index concurrent peut alors ne pas
      voir l'entrée dans la table. Ce n'est pas gênant dans la mesure où un
      lecteur de l'index ne s'intéresse pas à une ligne non validée. Voir
      <a class="xref" href="index-unique-checks.html" title="64.5. Vérification de l'unicité par les index">Section 64.5</a>) ;
     </p></li><li class="listitem"><p>
      lorsqu'une entrée de la table va être supprimée (par <code class="command">VACUUM</code>),
      on doit d'abord supprimer toutes les entrées d'index ;
     </p></li><li class="listitem"><p>
      un parcours d'index doit maintenir
      un lien sur la page d'index contenant le dernier élément renvoyé par
      <code class="function">amgettuple</code>, et <code class="function">ambulkdelete</code> ne peut
      supprimer des entrées de pages liées à d'autres processus. La
      raison figure ci-dessous.
     </p></li></ul></div><p>

   Sans la troisième règle, il serait possible qu'un lecteur d'index voit
   une entrée dans l'index juste avant qu'elle ne soit supprimée par un
   <code class="command">VACUUM</code> et arrive à l'entrée correspondante de
   la table après sa suppression par le <code class="command">VACUUM</code>.
   Cela ne pose aucun problème sérieux si cet élément
   est toujours inutilisé quand le lecteur l'atteint, car tout emplacement
   vide est ignoré par <code class="function">heap_fetch()</code>. Mais que se passe-t-il si
   un troisième moteur a déjà ré-utilisé l'emplacement de l'élément pour quelque
   chose d'autre ? Lors de l'utilisation d'un instantané (<span class="foreignphrase"><em class="foreignphrase">snapshot</em></span>) compatible MVCC, il n'y
   a pas de problème car le nouvel occupant de l'emplacement est certain d'être
   trop récent pour apparaître dans l'instantané.
   En revanche, avec un
   instantané non-compatible MVCC (tel que <code class="literal">SnapshotAny</code>), une
   ligne qui ne correspond pas aux clés de parcours peut être acceptée ou
   retournée. Ce scénario peut être évité en imposant que les clés de parcours
   soient re-confrontées à la table dans tous les cas, mais cela est
   trop coûteux. À la place, un lien sur une page d'index est utilisé comme
   <span class="foreignphrase"><em class="foreignphrase">proxy</em></span> pour indiquer que le
   lecteur peut être <span class="quote">« <span class="quote">en route</span> »</span> depuis l'entrée
   d'index vers l'entrée de table correspondante. Bloquer <code class="function">ambulkdelete</code>
   sur un tel lien assure que <code class="command">VACUUM</code> ne peut pas supprimer
   l'entrée de la table avant que le lecteur n'en ait terminé avec elle. Cette
   solution est peu coûteuse en temps d'exécution, et n'ajoute de surcharge du
   fait du blocage que dans les rares cas où il y a vraiment un conflit.
  </p><p>
   Cette solution requiert que les parcours d'index soient
   <span class="quote">« <span class="quote">synchrones</span> »</span> : chaque ligne de la table doit être récupérée
   immédiatement après récupération de l'entrée d'index correspondante.
   Cela est coûteux pour plusieurs raisons. Un parcours <span class="quote">« <span class="quote">asynchrone</span> »</span>,
   où l'on récupère de nombreux TID depuis l'index et où l'on ne visite la table
   que plus tard, requiert moins de
   surcharge de verrouillage de l'index et autorise un modèle d'accès à
   la table plus efficace. D'après l'analyse ci-dessus,
   l'approche synchrone doit être utilisée pour les instantanés non compatibles avec
   MVCC, mais un parcours asynchrone est possible pour une requête utilisant
   un instantané MVCC.
  </p><p>
   Dans un parcours d'index <code class="function">amgetbitmap</code>, la méthode d'accès
   ne bloque l'index pour aucune des lignes
   renvoyées. C'est pourquoi de tels parcours ne sont fiables
   qu'avec les instantanés compatibles MVCC.
  </p><p>
   Quand le drapeau <code class="structfield">ampredlocks</code> n'est pas en place,
   tout parcours par cette méthode d'accès au sein d'une transaction
   sérialisable acquerra un verrou prédicat non bloquant sur l'index
   complet. Ceci génèrera un conflit de lecture/écriture à l'insertion d'une
   ligne dans cet index par une transaction sérialisable concurrente. Si
   certains motifs de tels conflits sont détectés dans un
   ensemble de transactions sérialisables concurrentes, une de ces transactions
   peut être annulée pour protéger l'intégrité des données. Quand le
   drapeau est en place, il indique que la méthode d'accès
   implémente un verrou prédicat plus fin, qui tend à réduire la fréquence
   d'annulation de telles requêtes.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="index-scanning.html" title="64.3. Parcours d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.3. Parcours d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 64. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/index-locking.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-unique-checks.html" title="64.5. Vérification de l&#x27;unicité par les index">64.5. Vérification de l&#x27;unicité par les index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/index-locking.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indexam.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
