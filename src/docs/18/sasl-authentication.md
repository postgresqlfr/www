---
title: "54.3. Authentification SASL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Authentification SASL</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sasl-authentication.html">17</a> / <a href="../16/sasl-authentication.html">16</a> / <a href="../15/sasl-authentication.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="protocol-flow.html" title="54.2. Flot de messages"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.2. Flot de messages</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 54. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sasl-authentication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-replication.html" title="54.4. Protocole de réplication en flux">54.4. Protocole de réplication en flux <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.3\. Authentification SASL { id="SASL-AUTHENTICATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="sasl-authentication.html#SASL-SCRAM-SHA-256">54.3.1. Authentification SCRAM-SHA-256</a></span></dt><dt><span class="sect2"><a href="sasl-authentication.html#SASL-OAUTHBEARER">54.3.2. Authentification OAUTHBEARER</a></span></dt></dl></div><p>
   <em class="firstterm">SASL</em> est un cadre pour l'authentification dans des
   protocoles orientés connexions. Actuellement,
   <span class="productname">PostgreSQL</span> implémente trois mécanismes
   d'authentification SASL, SCRAM-SHA-256, SCRAM-SHA-256-PLUS et OAUTHBEARER.
   D'autres
   pourraient être ajoutés dans le futur. Les étapes ci-dessous illustrent
   comment l'authentification SASL est réalisé en général, alors que la
   sous-section suivante donne plus de détails sur ces mécanismes particuliers.
  </p><div class="procedure" id="id-1.10.6.8.3"><p class="title"><strong>Flot de message d'authentification SASL</strong></p><ol class="procedure" type="1"><li class="step" id="SASL-AUTH-BEGIN"><p>
     Pour commencer un échange d'authentification SASL, le serveur envoie un
     message AuthenticationSASL. Il inclut une liste des mécanismes
     d'authentification SASL que le serveur peut accepter, dans l'ordre de
     préférence du serveur.
    </p></li><li class="step" id="SASL-AUTH-INITIAL-RESPONSE"><p>
     Le client sélectionne un des mécanismes supportés dans la liste, et envoie
     un message SASLInitialResponse au serveur. Le message inclut le nom du
     mécanisme sélectionné, et un optionnel <code class="literal">Initial Client
     Response</code>, si le mécanisme sélectionné utilise cela.
    </p></li><li class="step" id="SASL-AUTH-CONTINUE"><p>
     Un ou plusieurs messages <code class="literal">server-challenge</code> et
     <code class="literal">client-response</code> suivront. Chaque message
     <code class="literal">server-challenge</code> est envoyé dans un message
     AuthenticationSASLContinue, suivi par une réponse d'un client dans un
     message SASLResponse. Les particularités des messages sont spécifiques au
     mécanisme.
    </p></li><li class="step" id="SASL-AUTH-END"><p>
     Enfin, quand l'échange d'authentification est terminé avec succès, le
     serveur envoie un message AuthenticationSASLFinal optionnel, suivi
     immédiatement par
     un message AuthenticationOk. Le message AuthenticationSASLFinal contient
     des données supplémentaires du serveur au client, dont le contenu est
     spécifique au mécanisme d'authentification sélectionné. Si le mécanisme
     d'authentification n'utilise pas les données supplémentaires envoyées en
     fin, le message AuthenticationSASLFinal n'est pas envoyé.
    </p></li></ol></div><p>
   En cas d'erreur, le serveur peut annuler l'authentification à tout moment,
   et envoie un message ErrorMessage.
  </p></div>

### 54\.3\.1\. Authentification SCRAM\-SHA\-256 { id="SASL-SCRAM-SHA-256" }

<div class="pgContent"><p>
    <code class="literal">SCRAM-SHA-256</code>, et sa variante avec liens entre canaux
    <code class="literal">SCRAM-SHA-256-PLUS</code>, sont des mécanismes 
    d'authentification basés sur les mots de passe. Ils sont décrits en détails
    dans
    <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc7677" target="_top">RFC 7677</a>
    et <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc5802" target="_top">RFC 5802</a>.
   </p><p>
    Quand SCRAM-SHA-256 est utilisé dans PostgreSQL, le serveur ignorera le nom
    d'utilisateur que le client envoie dans
    <code class="structname">client-first-message</code>. Le nom d'utilisateur qui
    était déjà envoyé dans le message de démarrage est utilisé à la place.
    <span class="productname">PostgreSQL</span> accepte plusieurs encodages de
    caractères, alors que SCRAM impose l'utilisation d'UTF-8 pour le nom
    d'utilisateur, donc il pourrait être impossible de représenter le nom
    d'utilisateur PostgreSQL en UTF-8.
   </p><p>
    La spécification SCRAM impose que le mot de passe soit aussi en UTF-8, et
    soit traité avec l'algorithme <em class="firstterm">SASLprep</em>. Néanmoins,
    <span class="productname">PostgreSQL</span> ne requiert pas l'utilisation d'UTF-8
    pour le mot de passE. Quand le mot de passe d'un utilisateur est configuré,
    il est traité avec SASLprep comme s'il était en UTF-8, quelque soit
    l'encodage réel. Néanmoins, s'il ne s'agit pas d'une séquence légale
    d'octets UTF-8 ou s'il contient des séquences d'octets UTF-8 qui sont
    interdites par l'algorithme SASLprep, le mot de passe brut sera utilisé sans
    le traitement de SASLprep, au lieu de renvoyer une erreur. Ceci permet au
    mot de passe d'être normalisé quand il est en UTF-8, en autorisant toujours
    l'utilisation d'un mot de passe non UTF-8, sans nécessiter que le système
    connaisse l'encodage du mot de passe.
   </p><p>
    La liaison de canal (<em class="firstterm">Channel binding</em>) est accepté par
    PostgreSQL si ce dernier a été compilé avec le support de SSL. Le nom du
    mécanisme SASL pour SCRAM avec liaison de canal est
    <code class="literal">SCRAM-SHA-256-PLUS</code>. Le type de liaison utilisé par
    PostgreSQL est <code class="literal">tls-server-end-point</code>.
   </p><p>
    Dans <acronym class="acronym">SCRAM</acronym> sans liaison de canal, le serveur choisit un
    nombre aléatoire qui est transmis au client pour être mélangé avec le mot de
    passe fourni par l'utilisateur dans le hachage transmis du mot de passe.
    Bien que ceci empêche le hachage du mot de passe d'être retransmis avec
    succès dans une session ultérieure, cela n'empêche pas un faux serveur entre
    le serveur réel et le client de passer la valeur aléatoire du serveur et de
    s'authentifier avec succès.
   </p><p>
    <acronym class="acronym">SCRAM</acronym> avec liaison de canal empêche ce type d'attaques
    <span class="foreignphrase"><em class="foreignphrase">man-in-the-middle</em></span> en mélangeant la signature
    du certificat du serveur dans le hachage transmis du mot de passe. Bien
    qu'un faux serveur peut retransmettre le certificat du vrai serveur, il n'a
    pas accès à la clé privée correspondant à ce certificat et ne peut donc pas
    prouver qu'il en est le propriétaire, imposant de ce fait un échec de la
    connexion SSL.
   </p><div class="procedure" id="id-1.10.6.8.5.8"><p class="title"><strong>Exemple</strong></p><ol class="procedure" type="1"><li class="step" id="SCRAM-BEGIN"><p>
      Le serveur envoie un message AuthenticationSASL. Il inclut une liste des
      mécanismes d'authentification SASL que le serveur peut accepter. Ce sera
      <code class="literal">SCRAM-SHA-256-PLUS</code> et <code class="literal">SCRAM-SHA-256</code>
      si le serveur dispose du support de SSL. Dans le cas contraire, ce sera
      uniquement le dernier.
     </p></li><li class="step" id="SCRAM-CLIENT-FIRST"><p>
      Le client répond en envoyant un message SASLInitialResponse, qui indique
      le mécanisme choisi, <code class="literal">SCRAM-SHA-256</code> ou
      <code class="literal">SCRAM-SHA-256-PLUS</code>. (Un client est libre de choisir un
      mécanisme mais pour une sécurité plus forte, il devra choisir la variante
      à liaison de canal s'il le gère.) Dans le champ <code class="literal">Initial Client
      response</code>, le message contient le message SCRAM
      <code class="structname">client-first-message</code>. Le message
      <code class="structname">client-first-message</code> contient aussi le type de
      liaison de canal choisi par le client.
     </p></li><li class="step" id="SCRAM-SERVER-FIRST"><p>
      Le serveur envoie un message AuthenticationSASLContinue, avec un message
      SCRAM <code class="structname">server-first-message</code> comme contenu.
     </p></li><li class="step" id="SCRAM-CLIENT-FINAL"><p>
      Le client envoie un message SASLResponse, avec le message SCRAM
      <code class="structname">client-final-message</code> comme contenu.
     </p></li><li class="step" id="SCRAM-SERVER-FINAL"><p>
      Le serveur envoie un message AuthenticationSASLFinal, avec le message
      SCRAM <code class="structname">server-final-message</code>, suivi immédiatement
      par un message AuthenticationOk.
     </p></li></ol></div></div>

### 54\.3\.2\. Authentification OAUTHBEARER { id="SASL-OAUTHBEARER" }

<div class="pgContent"><p>
    <code class="literal">OAUTHBEARER</code> est un mécanisme basé sur un jeton pour une
    authentification fédérée. Il est décrit en détails dans la
    <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc7628" target="_top">RFC 7628</a>.
   </p><p>
    Un échange typique diffère suivant si le client a déjà un jeton en cache
    pour l'utilisation actuel. Si ce n'est pas le cas, l'échange se fera sur
    deux connexions : la première connexion « de découverte » pour obtenir
    les méta-données OAuth du serveur, et la deuxième connexion pour énvoyer le
    jeton après que le client l'ait obtenu. (libpq n'implémente pas actuellement
    une méthode de cache, donc il utilise l'échange à deux connexions.)
   </p><p>
    Ce mécanisme est initié par le client, comme SCRAM. La réponse initiale
    du client consiste en l'en-tête standard GS2 utilisé par SCRAM, suivi par
    une liste de paires <code class="literal">clé=valeur</code>. La seule clé actuellement
    supportée par le serveur est <code class="literal">auth</code>, qui contient le jeton
    du porteur. <code class="literal">OAUTHBEARER</code> spécifie en plus trois composants
    optionnels de la réponse initiale du client (le <code class="literal">authzid</code>
    de l'en-tête GS2, et les clés <code class="structfield">host</code> et
    <code class="structfield">port</code>) qui sont actuellement ignorés par le
    serveur.
   </p><p>
    <code class="literal">OAUTHBEARER</code> n'accepte pas le <span class="foreignphrase"><em class="foreignphrase">channel
    binding</em></span>, et il n'y a pas de mécanisme
    « OAUTHBEARER-PLUS ». Ce mécanisme n'utilise pas les données du
    serveur lors d'une authentification réussie, donc le message
    AuthenticationSASLFinal message n'est pas utilisé dans l'échange.
   </p><div class="procedure" id="id-1.10.6.8.6.6"><p class="title"><strong>Exemple</strong></p><ol class="procedure" type="1"><li class="step"><p>
      Lors du premier échange, le serveur envoie un message AuthenticationSASL
      avec le mécanisme <code class="literal">OAUTHBEARER</code> indiqué.
     </p></li><li class="step"><p>
      Le client réponds en envoyant un message SASLInitialResponse qui indique
      le mécanisme <code class="literal">OAUTHBEARER</code>. En supposant que le client
      n'a pas déjà un jeton du porteur valide pour l'utilisateur actuel, le
      champ <code class="structfield">auth</code> est vide, indiquant une connexion
      de découverte.
     </p></li><li class="step"><p>
      Le serveur envoie un message AuthenticationSASLContinue contenant un
      <code class="literal">statut</code> d'erreur avec une URI bien connue et les portées
      que le client doit utiliser pour conduire un flux OAuth.
     </p></li><li class="step"><p>
      Le client envoie un message SASLResponse contenant l'ensemble vide (un
      seul octet <code class="literal">0x01</code>) pour finir sa moitié de l'échange de
      découverte.
     </p></li><li class="step"><p>
      Le serveur envoie un ErrorMessage pour faire échouer le premier échange.
     </p><p>
      À ce moment, le client conduit un flux parmi différents flux OAuth
      possibles pour obtenir un jeton du porteur, en utilisant toutes les
      métadonnées avec lesquelles il a été configuré, en plus de celles fournies
      par le serveur. (Cette description est laissée vague délibérément ;
      <code class="literal">OAUTHBEARER</code> n'indique pas ou ne réclame pas de
      méthodes particulières pour obtenir un jeton.)
     </p><p>
      Une fois qu'il a un jeton, le client se reconnecte au serveur pour
      l'échange final :
     </p></li><li class="step"><p>
      Le serveur envoie de nouveau un message AuthenticationSASL avec le
      mécanisme <code class="literal">OAUTHBEARER</code> indiqué.
     </p></li><li class="step"><p>
      Le client réponds en envoyant un message SASLInitialResponse, mais cette
      fois, le champ <code class="structfield">auth</code> dans le message contient
      le jeton du porteur qui a été obtenu lors du flux du client.
     </p></li><li class="step"><p>
      Le serveur valide le jeton en suivant les instructions du fournisseur
      de jeton. Si le client est autorisé à se connecter, il envoie un message
      AuthenticationOk pour terminer l'échange SASL.
     </p></li></ol></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="protocol-flow.html" title="54.2. Flot de messages"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.2. Flot de messages</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 54. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sasl-authentication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-replication.html" title="54.4. Protocole de réplication en flux">54.4. Protocole de réplication en flux <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sasl-authentication.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/protocol.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
