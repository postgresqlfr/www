---
title: "54.10. Résumé des changements depuis le protocole 2.0"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Résumé des changements depuis le protocole 2.0</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/protocol-changes.html">17</a> / <a href="../16/protocol-changes.html">16</a> / <a href="../15/protocol-changes.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="protocol-logicalrep-message-formats.html" title="54.9. Formats des messages de la réplication logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="protocol.html" title="Chapitre 54. Protocole Frontend/Backend">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="source.html" title="Chapitre 55. Conventions de codage pour PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.9. Formats des messages de la réplication logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 55. Conventions de codage pour PostgreSQL</td></tr></table></div></div>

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
  </p></div>
