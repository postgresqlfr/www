---
title: "49.9. Envoi en flux de grosses transactions pour le décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Envoi en flux de grosses transactions pour le décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-streaming.html">18</a> / <a href="../17/logicaldecoding-streaming.html">17</a> / <strong>16</strong> / <a href="../15/logicaldecoding-streaming.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logicaldecoding-synchronous.html" title="49.8. Support de la réplication synchrone pour le décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.8. Support de la réplication synchrone pour le décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/logicaldecoding-streaming.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique">49.10. Support du Two-phase commit pour le décodage logique <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 49\.9\. Envoi en flux de grosses transactions pour le décodage logique { id="LOGICALDECODING-STREAMING" }

<div class="pgContent"><p>
   Les fonctions callbacks simples pour le plugin de sortie
   (soit <code class="function">begin_cb</code>, <code class="function">change_cb</code>,
   <code class="function">commit_cb</code> et <code class="function">message_cb</code>) sont
   uniquement appelées quand la transaction se termine avec un COMMIT. Les
   changements sont toujours décodés à partir des journaux de transactions,
   mais sont seulement passés au plugin de sortie à la validation de la
   transaction (et ignorés si la transaction est annulée).
  </p><p>
   Ceci signifie que, bien que le décodage survient de façon incrémental et
   pourrait déborder sur disque pour que l'utilisation de la mémoire reste
   sous contrôle, tous les changements décodés seront transmis au moment de
   la validation de la transaction (ou plus précisément quand le COMMIT sera
   décodé du journal de transaction). Suivant la taille de la transaction et
   la bande passante du réseau, le temps de transfert pourrait augmenter de
   façon significative le délai du rejeu.
  </p><p>
   Pour réduire le délai de rejeu causé par les grosses transactions, un
   plugin de sortie peut fournir des fonctions callback supplémentaires pour
   accepter un flux incrémental de transactions en cours. Il existe plusieurs
   fonctions callback requises pour un flux
   (<code class="function">stream_start_cb</code>,
   <code class="function">stream_stop_cb</code>, <code class="function">stream_abort_cb</code>,
   <code class="function">stream_commit_cb</code> et
   <code class="function">stream_change_cb</code>) et deux fonctions callback
   optionnelles (<code class="function">stream_message_cb</code> et
   <code class="function">stream_truncate_cb</code>).
  </p><p>
   Lors du flux d'une transaction en cours, les changements (et les messages)
   sont envoyés en blocs démarqués par les fonctions
   <code class="function">stream_start_cb</code> et
   <code class="function">stream_stop_cb</code>. Une fois que tous les changements
   décodés ont été transmis, la transaction peut être validée en utilisant la
   fonction callback <code class="function">stream_commit_cb</code>(ou possiblement
   annulée en utilisant la fonction callback
   <code class="function">stream_abort_cb</code>). Si les validations en deux phases
   sont supportées, la transaction peut être préparée en utilisant la
   fonction callback <code class="function">stream_prepare_cb</code>, la commande de
   validation <code class="command">COMMIT PREPARED</code> en utilisant la fonction
   callback <code class="function">commit_prepared_cb</code>, et la commande
   d'annulation en utilisant la fonction callback
   <code class="function">rollback_prepared_cb</code>.
  </p><p>
   Une séquence d'exemple d'appels de callbacks pour un flux sur une transaction
   pourrait ressembler à ceci :

   </p><pre class="programlisting">stream_start_cb(...);   &lt;-- début du premier bloc de changements
  stream_change_cb(...);
  stream_change_cb(...);
  stream_message_cb(...);
  stream_change_cb(...);
  ...
  stream_change_cb(...);
stream_stop_cb(...);    &lt;-- fin du premier bloc de changements

stream_start_cb(...);   &lt;-- début du deuxième bloc de changements
  stream_change_cb(...);
  stream_change_cb(...);
  stream_change_cb(...);
  ...
  stream_message_cb(...);
  stream_change_cb(...);
stream_stop_cb(...);    &lt;-- fin du deuxième bloc de changements


[a. when using normal commit]
stream_commit_cb(...);  &lt;-- validation de la transaction en flux

[b. when using two-phase commit]
stream_prepare_cb(...);   &lt;-- prépare la transaction en flux
commit_prepared_cb(...);  &lt;-- commit de la transaction préparée</pre><p>
  </p><p>
   La séquence réelle d'appels de fonctions callback pourrait être plus
   compliquée bien sûr. Il pourrait y avoir des blocs pour plusieurs
   transactions en flux, certaines des transactions pourraient être annulées,
   etc.
  </p><p>
   De façon similaire au comportement de débordement sur disque, le flux est
   déclenché quand la quantité totale de changements décodés du WAL
   (pour toutes les transactions en cours) dépasse la limite définie par le
   paramètre <code class="varname">logical_decoding_work_mem</code>. À ce moment-là, la
   transaction de haut niveau la plus large (mesuré par la quantité de
   mémoire actuellement utilisée pour les changements décodés) est
   sélectionnée et envoyée en flux. Néanmoins, dans certains cas, nous avons
   encore besoin de déborder sur disque même si le flux est activé parce que
   nous dépassons la limite de mémoire, mais nous n'avons pas encore décodé
   la ligne complète, par exemple seulement le décodage de l'insertion d'un
   TOAST, mais pas celle de la table principale.
  </p><p>
   Même lors de flux de grosses transactions, les changements sont toujours
   appliqués dans l'ordre des validations, préservant les mêmes garanties que
   le mode sans flux.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logicaldecoding-synchronous.html" title="49.8. Support de la réplication synchrone pour le décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.8. Support de la réplication synchrone pour le décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/logicaldecoding-streaming.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique">49.10. Support du Two-phase commit pour le décodage logique <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/logicaldecoding-streaming.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logicaldecoding.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
