---
title: "54.10. Résumé des changements depuis le protocole 2.0"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Résumé des changements depuis le protocole 2.0</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/protocol-changes.html">17</a> / <a href="../16/protocol-changes.html">16</a> / <a href="../15/protocol-changes.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="protocol-logicalrep-message-formats.html" title="54.9. Formats des messages de la réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.9. Formats des messages de la réplication logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 54. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/protocol-changes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="source.html" title="Chapitre 55. Conventions de codage pour PostgreSQL">Chapitre 55. Conventions de codage pour PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.10\. Résumé des changements depuis le protocole 2\.0 { id="PROTOCOL-CHANGES" }

<div class="pgContent"><p>
   Cette section fournit une liste rapide des changements, au bénéfice des
   développeurs essayant de mettre à jour leur bibliothèque client existante
   avec le protocole 3.0.
  </p><p>
   Le paquet de démarrage initial utilise un format flexible de liste de chaînes
   de caractères, au lieu d'un format fixé. Notez que les valeurs par défaut
   d'une session pour les paramètres d'exécution peuvent maintenant être
   spécifiées directement dans le paquet de démarrage. (En fait, vous pouvez le
   faire avant en utilisant le champ <code class="literal">options</code> mais, étant
   donné la largeur limité de ce champ et le manque de moyen pour mettre entre
   guillemets les espaces blancs dans les valeurs, ce n'était pas une technique
   très sûre.)
  </p><p>
   Tous les messages ont maintenant un compteur de longueur suivant
   immédiatement l'octet du type de message (sauf pour les paquets de démarrage
   qui n'ont pas d'octet de type). De plus, notez que le message PasswordMessage
   a maintenant un octet de type
  </p><p>
   Les messages ErrorResponse et NoticeResponse ('<code class="literal">E</code>' et
   '<code class="literal">N</code>') contiennent maintenant plusieurs champs, à partir
   desquels le code du client peut assembler un message d'erreur avec le
   niveau de verbosité désiré. Notez que les champs individuels ne finiront
   habituellement pas avec un retour chariot, alors que la chaîne seule
   envoyée dans le protocole précédent le faisait toujours.
  </p><p>
   Le message ReadyForQuery ('<code class="literal">Z</code>') inclut un indicateur de
   statut de transaction.
  </p><p>
   La distinction entre les types de message BinaryRow et DataRow n'existe
   plus ; le type de message DataRow sert à renvoyer des données dans tous
   les formats. Notez que la disposition de DataRow a changé pour faciliter
   l'analyse. De plus, la représentation des valeurs binaires a changé :
   elle n'est plus directement liée à la représentation interne du serveur.
  </p><p>
   Il existe un nouveau sous-protocole de <span class="quote">« <span class="quote">requête étendue</span> »</span>, qui
   ajoute les types de message client Parse, Bind, Execute, Describe, Close,
   Flush et Sync, ainsi que les types de message backend ParseComplete,
   BindComplete, PortalSuspended, ParameterDescription, NoData et CloseComplete.
   Les clients existants n'ont pas besoin de s'occuper de ce sous-protocole,
   mais l'utiliser pourrait permettre des améliorations en performance et en
   fonctionnalité.
  </p><p>
   Les données de <code class="command">COPY</code> sont maintenant encapsulées dans des
   messages CopyData et CopyDone. Il existe une façon bien définie de reprendre
   après des erreurs survenues pendant un <code class="command">COPY</code>. Le
   <span class="quote">« <span class="quote"><code class="literal">\.</code></span> »</span> de la dernière ligne n'est plus
   nécessaire, et n'est plus envoyé lors d'un <code class="command">COPY OUT</code>. (Il
   est toujours reconnu comme terminaison lors d'un <code class="command">COPY IN</code>
   en mode texte, mais pas en mode CSV. Le comportement en mode texte
   est abandonnée et finira par être supprimée.) Le
   <code class="command">COPY</code> binaire est supporté. Les messages CopyInResponse et
   CopyOutResponse incluent des champs indiquant le nombre de colonnes et le
   format de chaque colonne.
  </p><p>
   La disposition des messages FunctionCall et FunctionCallResponse a changé.
   FunctionCall accepte maintenant de passer des arguments NULL aux fonctions.
   Il peut aussi gérer de passer des paramètres et de récupérer des résultats au
   format texte ou binaire. Il n'y a plus de raison de considérer FunctionCall
   comme une faille potentielle de sécurité car il n'offre pas d'accès direct
   aux représentations internes des données du serveur.
  </p><p>
   Le backend envoie des messages ParameterStatus ('<code class="literal">S</code>')
   lors du démarrage de la connexion pour tous les paramètres qu'il considère
   intéressant pour la bibliothèque cliente. De plus, un message
   ParameterStatus est envoyé à chaque fois que la valeur active est modifiée
   pour chacun de ces paramètres.
  </p><p>
   Le message RowDescription ('<code class="literal">T</code>') apporte de nouveaux champs
   pour l'OID de la table et le numéro de la colonne pour chaque colonne
   de la ligne décrite. Il affiche aussi le code format pour chaque colonne.
  </p><p>
   Le message CursorResponse ('<code class="literal">P</code>') n'est plus généré par le
   backend.
  </p><p>
   Le message NotificationResponse ('<code class="literal">A</code>') a un champ
   supplémentaire de type chaîne de caractères, qui peut porter une
   <span class="quote">« <span class="quote">charge</span> »</span> passé depuis l'événement <code class="command">NOTIFY</code>.
  </p><p>
   Le message EmptyQueryResponse ('<code class="literal">I</code>') incluait un paramètre
   de chaîne vide ; il a été supprimé.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="protocol-logicalrep-message-formats.html" title="54.9. Formats des messages de la réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.9. Formats des messages de la réplication logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 54. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/protocol-changes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="source.html" title="Chapitre 55. Conventions de codage pour PostgreSQL">Chapitre 55. Conventions de codage pour PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/protocol-changes.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/protocol.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
