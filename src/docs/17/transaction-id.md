---
title: "66.1. Transactions et identifiants"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="transactions.html">Traitement des transactions</a></span> » <span class="breadcrumb-node">Transactions et identifiants</span><div class="supported-versions">Supported Versions: <a href="../18/transaction-id.html">18</a> / <strong>17</strong> / <a href="../16/transaction-id.html">16</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="transactions.html" title="Chapitre 66. Traitement des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 66. Traitement des transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="transactions.html" title="Chapitre 66. Traitement des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/transaction-id.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xact-locking.html" title="66.2. Transactions et verrouillages">66.2. Transactions et verrouillages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 66\.1\. Transactions et identifiants { id="TRANSACTION-ID" }

<div class="pgContent"><p>
   Les transactions peuvent être créées explicitement en utilisant
   <code class="command">BEGIN</code> ou <code class="command">START TRANSACTION</code>
   et elles sont terminées en utilisant
   <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code>. Les requêtes SQL
   en dehors de transactions explicites utilisent automatiquement des
   transactions à une requête.
  </p><p>
   Chaque transaction est identifiée par un
   <code class="literal">VirtualTransactionId</code> unique (aussi appelé
   <code class="literal">virtualXID</code> ou <code class="literal">vxid</code>), qui est compris
   d'un identifiant du processus serveur (ou <code class="literal">procNumber</code>) et
   d'un nombre local à chaque backend affecté séquentiellement, connu sous
   le nom de <code class="literal">localXID</code>. Par exemple, l'identifiant de transaction
   virtuelle <code class="literal">4/12532</code> a le <code class="literal">procNumber</code>
   <code class="literal">4</code> et un <code class="literal">localXID</code>
   <code class="literal">12532</code>.
  </p><p>
   Les <code class="literal">TransactionId</code> non virtuels (ou <code class="literal">xid</code>),
   par exemple <code class="literal">278394</code>, sont affectés séquentiellement aux
   transactions à partir d'un compteur global utilisé par toutes les bases
   de données de l'instance <span class="productname">PostgreSQL</span>. Cette
   affectation survient quand une transaction écrit pour la première fois dans
   la base de données. Cela signifie que les xids avec une numérotation basse
   ont commencé à écrire avant les xids ayant une numérotation haute. Notez
   que l'ordre dans lequel les transactions réalisent leur première écriture
   en base peut être différent de l'ordre dans lequel les transactions ont
   démarré, tout particulièrement si la transaction a commencé avec des requêtes
   qui n'ont fait que des lectures dans la base.
  </p><p>
   Le type interne d'un identifiant de transaction, <code class="type">xid</code>, est
   sur 32 bits et boucle après 4 milliards de transactions. Un epoch sur 32 bit
   est incrémenté à chaque boucle. Il existe aussi un type <code class="type">xid8</code>
   sur 64 bits qui inclut cet epoch et, de ce fait, ne boucle pas pendant toute
   la vie d'une installation ; il peut être converti en xid. Les fonctions
   de <a class="xref" href="functions-info.html#FUNCTIONS-PG-SNAPSHOT" title="Tableau 9.82. Fonctions d'identifiants de transaction et d'informations sur les images de base">Tableau 9.82</a> renvoient des valeurs de type
   <code class="type">xid8</code>. Les xid sont utilisés comme base du mécanisme de concurrence
   <a class="link" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">MVCC</a> de <span class="productname">PostgreSQL</span> ainsi
   que pour la réplication en flux.
  </p><p>
   Quand une transaction de niveau haut avec un xid (non virtuel) se valide,
   elle est marquée comme validée dans le sous-répertoire
   <code class="filename">pg_xact</code>. Des informations supplémentaires sont
   enregistrées dans le répertoire <code class="filename">pg_commit_ts</code> si <a class="xref" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP">track_commit_timestamp</a> est activé.
  </p><p>
   En plus des <code class="literal">vxid</code> et <code class="literal">xid</code>, les transactions
   préparées se voient affectées des identifiants globaux, <span class="foreignphrase"><em class="foreignphrase">Global
   Transaction Identifiers</em></span> (<acronym class="acronym">GID</acronym>). Les GID sont
   des chaînes comprenant jusqu'à 200 octets. La correspondance GID vers xid est
   montrée dans <a class="link" href="view-pg-prepared-xacts.html" title="52.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="transactions.html" title="Chapitre 66. Traitement des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 66. Traitement des transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="transactions.html" title="Chapitre 66. Traitement des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/transaction-id.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xact-locking.html" title="66.2. Transactions et verrouillages">66.2. Transactions et verrouillages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/transaction-id.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xact.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
