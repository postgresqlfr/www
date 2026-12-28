---
title: "49.10. Support du Two-phase commit pour le décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Support du Two-phase commit pour le décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-two-phase-commits.html">18</a> / <a href="../17/logicaldecoding-two-phase-commits.html">17</a> / <a href="../16/logicaldecoding-two-phase-commits.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.9. Envoi en flux de grosses transactions pour le décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/logicaldecoding-two-phase-commits.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication">Chapitre 50. Tracer la progression de la réplication <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 49\.10\. Support du Two\-phase commit pour le décodage logique { id="LOGICALDECODING-TWO-PHASE-COMMITS" }

<div class="pgContent"><p>
   Avec les fonctions callbacks simples pour le plugin de sortie
   (donc <code class="function">begin_cb</code>, <code class="function">change_cb</code>,
   <code class="function">commit_cb</code> et <code class="function">message_cb</code>), les
   commandes du two-phase commit comme <code class="command">PREPARE
   TRANSACTION</code>, <code class="command">COMMIT PREPARED</code> et
   <code class="command">ROLLBACK PREPARED</code> ne sont pas décodées. Alors que
   <code class="command">PREPARE TRANSACTION</code> est ignoré, <code class="command">COMMIT
   PREPARED</code> est décodé comme un <code class="command">COMMIT</code> et
   <code class="command">ROLLBACK PREPARED</code> est décodé comme un
   <code class="command">ROLLBACK</code>.
  </p><p>
   Pour accepter le flux des commandes de la validation en deux phases, un
   plugin de sortie doit fournir des fonctions callbacks supplémentaires. Il
   existe plusieurs fonctions callbacks requises pour le two-phase commit
   (<code class="function">begin_prepare_cb</code>, <code class="function">prepare_cb</code>,
   <code class="function">commit_prepared_cb</code>,
   <code class="function">rollback_prepared_cb</code> et
   <code class="function">stream_prepare_cb</code>) et une fonction callback
   facultative(<code class="function">filter_prepare_cb</code>).
  </p><p>
   Si les fonctions callbacks du plugin de sortie sont fournies pour le
   décodage des commandes de validation en deux phases, alors, sur un
   <code class="command">PREPARE TRANSACTION</code>, les changements de cette
   transaction sont décodés, passés au plugin de sortie, et la fonction
   callback <code class="function">prepare_cb</code> est appelée. Ceci change de la
   configuration basique de décodage où les changements sont seulement passés
   au plugin de sortie quand une transaction est validée. Le début d'une
   transaction préparée est indiqué par la fonction callback
   <code class="function">begin_prepare_cb</code>.
  </p><p>
   Quand une transaction préparée est annulée en utilisant <code class="command">ROLLBACK
   PREPARED</code>, alors la fonction callback
   <code class="function">rollback_prepared_cb</code> est appelée, et quand la
   transaction préparée est validée en utilisant <code class="command">COMMIT
   PREPARED</code>, alors la fonction callback
   <code class="function">commit_prepared_cb</code> est appelée.
  </p><p>
   En option, le plugin de sortie peut définir des règles de filtres via
   <code class="function">filter_prepare_cb</code> pour décoder uniquement les
   transactions en deux phases. Ceci peut se faire avec la correspondance de
   motif sur <em class="parameter"><code>gid</code></em> ou via des recherches en utilisant
   <em class="parameter"><code>xid</code></em>.
  </p><p>
   Les utilisateurs qui veulent décoder les transactions préparées doivent
   faire attention aux points mentionnés ci-dessous :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Si la transaction préparée a verrouillé des tables systèmes en mode
      exclusif, alors le décodage de la préparation peut bloquer jusqu'à la
      validation de la transaction principale.
     </p></li><li class="listitem"><p>
      La solution de réplication logique qui construit une validation en deux
      phases distribuée en utilisant cette fonctionnalité peut provoquer un
      deadlock si la transaction préparée a verrouillé en exclusif des tables
      systèmes. Pour éviter ceci, les utilisateurs doivent éviter d'avoir des
      verrous sur des tables systèmes (comme une commande
      <code class="command">LOCK</code> explicite) dans de telles transactions.
      Voir <a class="xref" href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS" title="49.8.2. Mises en garde">Section 49.8.2</a> pour les
      détails.
     </p></li></ul></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.9. Envoi en flux de grosses transactions pour le décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/logicaldecoding-two-phase-commits.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication">Chapitre 50. Tracer la progression de la réplication <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/logicaldecoding-two-phase-commits.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logicaldecoding.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
