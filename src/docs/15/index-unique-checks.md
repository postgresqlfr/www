---
title: "64.5. Vérification de l'unicité par les index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Vérification de l'unicité par les index</span><div class="supported-versions">Supported Versions: <a href="../18/index-unique-checks.html">18</a> / <a href="../17/index-unique-checks.html">17</a> / <a href="../16/index-unique-checks.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="index-locking.html" title="64.4. Considérations sur le verrouillage d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.4. Considérations sur le verrouillage d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 64. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/index-unique-checks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-cost-estimation.html" title="64.6. Fonctions d&#x27;estimation des coûts d&#x27;index">64.6. Fonctions d&#x27;estimation des coûts d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 64\.5\. Vérification de l'unicité par les index { id="INDEX-UNIQUE-CHECKS" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> assure les contraintes d'unicité SQL
   par des <em class="firstterm">index uniques</em>, qui sont des index qui
   refusent des entrées multiples pour un même clé. Une méthode d'accès qui
   supporte cette fonctionnalité initialise
   <code class="structfield">amcanunique</code> à true. (À ce jour, seul B-tree le
   supporte). Les colonnes listées dans la clause <code class="literal">INCLUDE</code>
   ne sont pas considérées lors de la vérification d'unicité.
  </p><p>
   Du fait de MVCC, il est toujours nécessaire de permettre à des entrées dupliquées
   d'exister physiquement dans un index : elles peuvent faire
   référence à des versions successives d'une même ligne logique.
   Nous voulons garantir qu'aucune image MVCC n'inclut deux
   lignes avec les mêmes clés d'index. Cela se résume aux cas suivants,
   à vérifier à l'insertion d'une nouvelle ligne dans un index
   d'unicité :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      si une ligne valide conflictuelle a été supprimée par la transaction
      courante, pas de problème. (En particulier, comme un UPDATE supprime
      toujours l'ancienne version de la ligne avant d'insérer la nouvelle
      version, cela permet un UPDATE sur une ligne sans changer la clé) ;
     </p></li><li class="listitem"><p>
      si une ligne conflictuelle a été insérée par une transaction non encore
      validée, l'inséreur potentiel doit attendre de voir si la transaction
      est validée. Si elle est annulée, alors il n'y a pas de conflit.
      Si elle est validée sans avoir supprimé la ligne conflictuelle,
      il y a violation de la contrainte d'unicité. (En pratique,
      on attend que l'autre transaction finisse et le contrôle de visibilité
      est effectué à nouveau dans son intégralité) ;
     </p></li><li class="listitem"><p>
      de façon similaire, si une ligne conflictuelle validée est supprimée par
      une transaction encore non validée, l'inséreur potentiel doit attendre la
      validation ou l'annulation de cette transaction et recommencer le test.
     </p></li></ul></div><p>
  </p><p>
   De plus, immédiatement avant de lever une violation d'unicité
   en fonction des règles ci-dessus, la méthode d'accès doit
   revérifier l'état de la ligne en cours d'insertion. Si elle
   est validée mais est déjà morte, alors aucune erreur ne
   survient. (Ce cas ne peut pas survenir lors du scénario ordinaire
   d'insertion d'une ligne tout juste créée par la
   transaction en cours. Cela peut néanmoins arriver lors d'un
   <code class="command">CREATE UNIQUE INDEX CONCURRENTLY</code>.)
  </p><p>
   La méthode d'accès à l'index doit appliquer elle-même ces tests,
   ce qui signifie qu'elle doit accéder à la table pour vérifier le
   statut de validation de toute ligne présentant une clé dupliquée
   au regard du contenu de l'index. C'est sans doute moche et non
   modulaire, mais cela permet d'éviter un travail redondant : si un test
   séparé était effectué, alors la recherche d'une ligne conflictuelle dans
   l'index serait en grande partie répétée lors de la recherche d'une place pour
   la nouvelle entrée d'index. Qui plus, est, il n'y a pas
   de façon évidente d'éviter des <span class="foreignphrase"><em class="foreignphrase">race conditions</em></span>,
   sauf si la recherche de conflit
   est partie intégrante de l'insertion d'une nouvelle entrée d'index.
  </p><p>
   Si la contrainte unique est déferrable, il y a une complication
   supplémentaire : nous devons être capable d'insérer une entrée d'index
   pour une nouvelle ligne mais devons déferrer toute erreur de violation de
   l'unicité jusqu'à la fin de l'instruction, voire après. Pour éviter
   des recherches répétées et inutiles dans l'index, la méthode d'accès
   doit faire une vérification préliminaire d'unicité dès
   l'insertion initiale. Si elle ne montre pas de conflit avec une
   ligne visible, nous avons terminé. Sinon, nous devons planifier une
   nouvelle vérification quand il sera temps de forcer la contrainte. Si,
   lors de la nouvelle vérification, la ligne insérée et d'autres lignes de
   la même clé sont vivantes, alors l'erreur doit être rapportée. (Notez que,
   dans ce contexte, <span class="quote">« <span class="quote">vivant</span> »</span> signifie réellement <span class="quote">« <span class="quote">toute
    ligne dans la chaîne HOT de l'entrée d'index est vivante</span> »</span>.)
   Pour implanter ceci, la fonction <code class="function">aminsert</code> reçoit un
   paramètre <code class="literal">checkUnique</code> qui peut avoir une des valeurs
   suivantes :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <code class="literal">UNIQUE_CHECK_NO</code> indique qu'aucun test d'unicité
      ne doit être fait (ce n'est pas un index unique).
     </p></li><li class="listitem"><p>
      <code class="literal">UNIQUE_CHECK_YES</code> indique qu'il s'agit d'un index
      unique non déferrable et la vérification de l'unicité doit se faire
      immédiatement, comme décrit ci-dessus.
     </p></li><li class="listitem"><p>
      <code class="literal">UNIQUE_CHECK_PARTIAL</code> indique que la contrainte
      unique est déferrable. <span class="productname">PostgreSQL</span> utilisera
      ce mode pour insérer l'entrée d'index de chaque ligne. La méthode
      d'accès doit autoriser les entrées dupliquées dans l'index et rapporter
      tout duplicat potentiel en renvoyant FALSE à partir de
      <code class="function">aminsert</code>. Pour chaque ligne pour laquelle FALSE
      est renvoyé, une revérification déferrée sera planifiée.
     </p><p>
      La méthode d'accès doit identifier toute ligne qui pourrait violer la
      contrainte unique, mais rapporter des faux positifs n'est pas une
      erreur. Cela permet de faire la vérification sans attendre la fin des
      autres transactions ; les conflits rapportés ici ne sont pas
      traités comme des erreurs, et seront revérifiés plus tard, à un moment
      où ils ne seront peut-être plus en conflit.
     </p></li><li class="listitem"><p>
      <code class="literal">UNIQUE_CHECK_EXISTING</code> indique qu'une
      revérification déferrée d'une ligne a été rapportée en
      violation potentielle d'unicité. Bien que cela soit implémenté par un
      appel à <code class="function">aminsert</code>, la méthode d'accès ne doit
      <span class="emphasis"><em>pas</em></span> insérer une nouvelle entrée d'index dans ce
      cas. L'entrée d'index est déjà présente. À la place, la méthode d'accès
      doit vérifier s'il existe une autre entrée d'index vivante. Si c'est le
      cas et que la ligne cible est toujours vivante, elle doit rapporter
      l'erreur.
     </p><p>
      Il est recommendé que, dans un appel à
      <code class="literal">UNIQUE_CHECK_EXISTING</code>, la méthode d'accès vérifie en
      plus que la ligne cible ait réellement une entrée existante dans l'index
      et de lever une erreur si ce n'est pas le cas. C'est une bonne idée
      car les valeurs de la ligne d'index passées à
      <code class="function">aminsert</code> auront été recalculées. Si la définition
      de l'index implique des fonctions qui ne sont pas vraiment immutables,
      nous pourrions être en train de vérifier une mauvaise partie de l'index. Vérifier que la
      ligne cible est trouvée dans la revérification permet de s'assurer que
      nous recherchons les mêmes valeurs de la ligne comme elles ont été
      utilisées lors de l'insertion originale.
     </p></li></ul></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="index-locking.html" title="64.4. Considérations sur le verrouillage d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.4. Considérations sur le verrouillage d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 64. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/index-unique-checks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-cost-estimation.html" title="64.6. Fonctions d&#x27;estimation des coûts d&#x27;index">64.6. Fonctions d&#x27;estimation des coûts d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/index-unique-checks.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indexam.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
