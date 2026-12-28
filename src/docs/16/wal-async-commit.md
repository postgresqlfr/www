---
title: "30.4. Validation asynchrone (Asynchronous Commit)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="wal.html">Fiabilité et journaux de transaction</a></span> » <span class="breadcrumb-node">Validation asynchrone (Asynchronous Commit)</span><div class="supported-versions">Supported Versions: <a href="../18/wal-async-commit.html">18</a> / <a href="../17/wal-async-commit.html">17</a> / <strong>16</strong> / <a href="../15/wal-async-commit.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="wal-intro.html" title="30.3. Write-Ahead Logging (WAL)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 30.3. Write-Ahead Logging (WAL)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/wal-async-commit.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="wal-configuration.html" title="30.5. Configuration des journaux de transaction">30.5. Configuration des journaux de transaction <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 30\.4\. Validation asynchrone (Asynchronous Commit) { id="WAL-ASYNC-COMMIT" }

<div class="pgContent"><a id="id-1.6.17.6.2" class="indexterm"></a><a id="id-1.6.17.6.3" class="indexterm"></a><p>
   La <em class="firstterm">validation asynchrone</em> est une option qui
   permet aux transactions de se terminer plus rapidement. Le risque encouru
   est de perdre les transactions les plus récentes dans le cas où le serveur
   s'arrête brutalement. Dans beaucoup d'applications, le compromis est
   acceptable.
  </p><p>
   Comme le décrit la section précédente, la validation d'une
   transaction est habituellement <em class="firstterm">synchrone</em> :
   le serveur attend que les enregistrements des journaux de transaction
   soient bien sauvegardés sur le stockage permanent
   avant d'informer le client du succès de l'opération.
   Le client a donc la garantie qu'une
   transaction validée est stockée de façon sûre, donc même
   en cas d'arrêt brutal immédiatement après. Néanmoins, pour les petites
   transactions, ce délai est une partie importante de la durée totale
   d'exécution de la transaction. Sélectionner le mode de validation
   asynchrone signifie que le serveur annonce le succès de l'opération dès
   que la transaction est terminée logiquement, donc avant que les
   enregistrements du journal de transaction que cette transaction a
   générés ne soient réellement stockés sur disque. Ceci peut apporter
   une accélération importante pour les petites transactions.
  </p><p>
   La validation asynchrone introduit le risque des pertes de données.
   Il existe un petit délai entre le moment où le rapport de la fin d'une
   transaction est envoyé au client et celui où la transaction est réellement
   enregistrée (c'est-à-dire le moment où le résultat de cette transaction
   ne pourra pas être perdu même en cas d'arrêt brutal du serveur). Du coup,
   la validation asynchrone ne devrait pas être utilisée si le client
   se base sur le fait que la transaction est enregistrée de façon sûre.
   Par exemple, une banque ne devra pas utiliser la validation asynchrone
   pour une transaction enregistrant la sortie d'argent
   d'un distributeur bancaire.
   Dans de nombreux autres scénarios, comme la trace
   d'événements, il n'y a pas besoin de garantie forte de ce type.
  </p><p>
   Le risque pris avec l'utilisation de la validation asynchrone concerne
   la perte de données, pas la corruption de données. Si le serveur s'arrête
   brutalement, il redémarrera en rejouant les journaux de transaction
   jusqu'au dernier enregistrement vidé sur disque.
   La base sera donc restaurée dans un état cohérent mais toutes les transactions
   qui n'auront pas été enregistrées sur disque n'y apparaîtront pas.
   L'effet immédiat est donc la perte des toutes dernières transactions.
   Comme les
   transactions sont rejouées dans l'ordre de validation, aucune incohérence
   ne sera introduite  --  par exemple, si la transaction B fait des
   modifications sur les effets d'une précédente transaction A, il n'est pas
   possible que les effets de A soient perdus alors que les effets de B
   sont préservés.
  </p><p>
   L'utilisateur peut sélectionner le mode de validation de chaque
   transaction ; il est donc possible d'avoir en même temps des transactions
   validées en synchrone et en asynchrone.
   Cela offre une grande flexibilité dans le choix entre la performance
   et la certitude de la durabilité des transactions.
   Le mode de validation est contrôlé par le paramètre utilisateur
   <a class="xref" href="runtime-config-wal.html#GUC-SYNCHRONOUS-COMMIT">synchronous_commit</a>, qui peut être modifié comme
   tout autre paramètre utilisateur. Le mode utilisé pour une
   transaction dépend de la valeur de <code class="varname">synchronous_commit</code>
   quand démarre la validation de la transaction.
  </p><p>
   Certaines commandes, par exemple <code class="command">DROP TABLE</code>, sont
   forcées en mode synchrone quelle que soit la valeur du paramètre
   <code class="varname">synchronous_commit</code>. Ceci a pour but de s'assurer de
   la cohérence entre le système de fichiers du serveur et l'état logique
   de la base de données. Les commandes gérant la validation en deux phases
   (<span class="foreignphrase"><em class="foreignphrase">two-phase commit</em></span>),
   comme <code class="command">PREPARE TRANSACTION</code>, sont aussi toujours
   synchrones.
  </p><p>
   Si la base de données s'arrête brutalement dans la fenêtre de
   vulnérabilité entre une validation asynchrone
   et l'écriture des enregistrements dans le journal
   des transactions, les modifications réalisées lors de cette transaction
   <span class="emphasis"><em>seront</em></span> perdues. Cette fenêtre est limitée
   car un processus en tâche de fond (le <span class="quote">« <span class="quote">wal writer</span> »</span>)
   écrit sur le disque
   les enregistrements non écrits des journaux de transaction
   toutes les <a class="xref" href="runtime-config-wal.html#GUC-WAL-WRITER-DELAY">wal_writer_delay</a> millisecondes.
   La fenêtre de vulnérabilité s'étend en réalité à trois fois
   <code class="varname">wal_writer_delay</code> car le processus d'écriture des
   journaux de transaction est conçu pour favoriser l'écriture de pages
   complètes lors des périodes de grosses activités.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Un arrêt en mode immédiat est équivalent à un arrêt brutal et causera
    du coup la perte des validations asynchrones.
   </p></div><p>
   La validation asynchrone fournit un comportement différent de la simple
   désactivation de <a class="xref" href="runtime-config-wal.html#GUC-FSYNC">fsync</a>. <code class="varname">fsync</code> est
   un paramètre pour le serveur entier qui modifie le comportement de toutes
   les transactions.
   Il désactive dans <span class="productname">PostgreSQL</span>
   toute la logique qui tente de synchroniser les
   écritures dans les différentes parties de la base,
   et donc un arrêt brutal (plus précisément
   un arrêt brutal du matériel ou du système d'exploitation, pas un plantage
   de <span class="productname">PostgreSQL</span> lui-même) pourrait résulter
   en une corruption arbitraire de l'état de la base de données. Dans de
   nombreux scénarios, la validation asynchrone fournit la majorité des
   améliorations de performances obtenues par la désactivation de
   <code class="varname">fsync</code>, mais sans le risque de la corruption de données.
  </p><p>
   <a class="xref" href="runtime-config-wal.html#GUC-COMMIT-DELAY">commit_delay</a> semble aussi très similaire à la
   validation asynchrone mais il s'agit en fait d'une méthode de validation
   synchrone (en fait, <code class="varname">commit_delay</code> est ignoré lors d'une
   validation asynchrone). <code class="varname">commit_delay</code>
   provoque un délai avant la mise à jour sur disque
   du <acronym class="acronym">WAL</acronym> d'une transaction,
   dans l'espoir que l'opération profite à d'autres transactions
   commitées à peu près au même moment. Ce paramètre peut
   être vu comme le moyen d'augmenter la fenêtre de temps durant laquelle
   chaque transaction peut participer à un même vidage sur disque, pour amortir
   son coût sur plusieurs transactions.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="wal-intro.html" title="30.3. Write-Ahead Logging (WAL)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 30.3. Write-Ahead Logging (WAL)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/wal-async-commit.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="wal-configuration.html" title="30.5. Configuration des journaux de transaction">30.5. Configuration des journaux de transaction <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/wal-async-commit.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/wal.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
