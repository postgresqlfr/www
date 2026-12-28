---
title: "20.15. Autorisation et authentification OAuth"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Autorisation et authentification OAuth</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="auth-bsd.html" title="20.14. Authentification BSD"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.14. Authentification BSD</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-oauth.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="client-authentication-problems.html" title="20.16. Problèmes d&#x27;authentification">20.16. Problèmes d&#x27;authentification <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 20\.15\. Autorisation et authentification OAuth { id="AUTH-OAUTH" }

<div class="pgContent"><a id="id-1.6.7.22.2" class="indexterm"></a><p>
   OAuth 2.0 est un cadre standardisé de l'industrie, défini dans la
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc6749" target="_top">RFC 6749</a>,
   qui permet à des applications tierces d'obtenir un accès limité à une
   ressource protégée.

   Le support du client Oauth doit être activé lors de la compilation de
   <span class="productname">PostgreSQL</span> ; voir <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>
   pour plus d'informations.
  </p><p>
   Cette documentation utilise la terminologie suivante pour décrire
   l'écosystème OAuth :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Propriétaire de la ressource (ou utilisateur final)</span></dt><dd><p>
       L'utilisateur ou le système qui possède des ressources protégées et peut
       accorder un accès à celles-ci.
       Cette documentation utilise également le terme <span class="emphasis"><em>utilisateur final</em></span>
       lorsque le propriétaire de la ressource est une personne.
       Lorsque vous utilisez <span class="application">psql</span> pour vous connecter
       à la base de données via OAuth, vous êtes le propriétaire
       de la ressource / utilisateur final.
      </p></dd><dt><span class="term">Client</span></dt><dd><p>
       Le système qui accès aux ressources protégées en utilisant des jetons d'accès.
       Les applications utilisant libpq, comme <span class="application">psql</span>, sont les clients
       OAuth lorsqu'elles se connectent à une instance <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term">Serveur de ressources</span></dt><dd><p>
       Le système hébergeant les ressources protégées auxquelles le client accède.
       L'instance <span class="productname">PostgreSQL</span> auquel on se connecte est
       le serveur de ressources.
      </p></dd><dt><span class="term">Fournisseur</span></dt><dd><p>
       L'organisation, l'éditeur de produit ou toute autre entité qui développe
       et/ou administre les serveurs d'autorisation OAuth et les clients pour
       une application donnée.
       Les différents fournisseurs choisissent généralement des détails
       d'implémentation différents pour leurs systèmes OAuth ; un client d'un
       fournisseur n'a généralement pas accès aux serveurs d'un autre.
      </p><p>
       Cette utilisation du terme « fournisseur ; n'est pas standard,
       mais elle semble largement répandue de manière informelle.
       (À ne pas confondre avec le terme similaire d'OpenID
       « fournisseur d'identité ».
       Bien que l'implémentation OAuth dans <span class="productname">PostgreSQL</span>
       soit conçue pour être interopérable et compatible avec
       OpenID Connect / OIDC, elle n'est pas elle-même un client OIDC
       et ne requiert pas son utilisation)
      </p></dd><dt><span class="term">Serveur d'autorisation</span></dt><dd><p>
       Le système qui reçoit les requêtes du client et émet des jetons
       d'accès après que le propriétaire de la ressource s'est authentifié
       et a donné son accord.
       <span class="productname">PostgreSQL</span> ne fournit pas de serveur
       d'autorisation ; cela relève de la responsabilité du fournisseur OAuth.
      </p></dd><dt><span class="term" id="AUTH-OAUTH-ISSUER">Émetteur</span></dt><dd><p>
       Un identifiant pour un serveur d'autorisation, présenté sous
       forme d'URL <code class="literal">https://</code>, qui fournit un
       « espace de noms » de confiance pour les clients et les
       applications OAuth.
       L'identifiant d'émetteur permet à un serveur d'autorisation unique
       de communiquer avec les clients d'entités mutuellement indépendantes,
       à condition qu'elles maintiennent des identifiants distincts.
      </p></dd></dl></div><p>

   </p><div class="note"><h3 class="title">Note</h3><p>
     Pour les petits déploiements, il peut ne pas y avoir de distinction
     significative entre le « fournisseur », le « serveur d'autorisation »
     et l'« émetteur ».
     Toutefois, dans des configurations plus complexes, il peut exister une
     relation de type un-à-plusieurs (ou plusieurs-à-plusieurs) :
     un fournisseur peut déléguer plusieurs identifiants d'émetteur à différents
     locataires, puis fournir plusieurs serveurs d'autorisation - éventuellement
     avec des ensembles de fonctionnalités différents — pour interagir avec
     leurs clients.
    </p></div><p>
  </p><p>
   <span class="productname">PostgreSQL</span> prend en charge les jetons de porteur,
   définis dans
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc6750" target="_top">RFC 6750</a>,
   qui sont un type de jeton d'accès utilisé avec OAuth 2.0, dans lequel le jeton
   est une chaîne opaque.
   Le format du jeton d'accès dépend de l'implémentation et est choisi par
   chaque serveur d'autorisation.
  </p><p>
   Les options de configuration suivantes sont prises en charge pour OAuth :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">issuer</code></span></dt><dd><p>
       Une URL HTTPS correspondant soit exactement à
       <a class="link" href="auth-oauth.html#AUTH-OAUTH-ISSUER">l'identifiant d'émetteur</a> du
       serveur d'autorisation, tel que défini dans son document de découverte,
       soit à un URI bien connu pointant directement vers ce document de
       découverte.
       Ce paramètre est requis.
      </p><p>
       Lorsqu'un client OAuth se connecte au serveur, une URL pour le document
       de découverte est construite à partir de l'identifiant d'émetteur.
       Par défaut, cette URL suit les conventions d'OpenID Connect Discovery :
       le chemin <code class="literal">/.well-known/openid-configuration</code> est ajouté
       à la fin de l'identifiant d'émetteur.
       Alternativement, si l'attribut <code class="literal">issuer</code> contient un segment
       de chemin <code class="literal">/.well-known/</code>, cette URL est utilisée telle quelle.
      </p><div class="warning"><h3 class="title">Avertissement</h3><p>
        Le client OAuth dans libpq exige que la valeur <code class="literal">issuer</code>
        configurée sur le serveur corresponde exactement à l'identifiant d'émetteur
        fourni dans le document de découverte, lequel doit à son tour correspondre
        à la configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-OAUTH-ISSUER">oauth_issuer</a> du client.
        Aucune variation de casse ou de format n'est autorisée.
       </p></div></dd><dt><span class="term"><code class="literal">scope</code></span></dt><dd><p>
       Une liste d'étendues OAuth, séparées par des espaces, nécessaires au serveur
       pour autoriser le client et authentifier l'utilisateur. Les valeurs
       appropriées sont déterminées par le serveur d'autorisation et le module
       de validation OAuth utilisé (voir <a class="xref" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth">Chapitre 50</a> pour
       plus d'informations sur les validateurs).
       Ce paramètre est requis.
      </p></dd><dt><span class="term"><code class="literal">validator</code></span></dt><dd><p>
       La bibliothèque à utiliser pour valider les jetons de porteur.
       Si elle est fournie, son nom doit correspondre exactement à l'une des
       bibliothèques listées dans <a class="xref" href="runtime-config-connection.html#GUC-OAUTH-VALIDATOR-LIBRARIES">oauth_validator_libraries</a>.
       Ce paramètre est optionnel, sauf si <code class="literal">oauth_validator_libraries</code>
       contient plus d'une bibliothèque, auquel cas il est requis.
      </p></dd><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Permet de faire la correspondance entre l'identité OAuth et les utilisateurs
       de la base de données. Voir <a class="xref" href="auth-username-maps.html" title="20.2. Correspondances d'utilisateurs">Section 20.2</a> pour plus
       de détails.
       Si aucune correspondance n'est spécifiée, le nom d'utilisateur associé
       au jeton (tel que déterminé par le validateur OAuth) doit correspondre
       exactement au nom du rôle demandé.
       Ce paramètre est optionnel.
      </p></dd><dt><span class="term" id="AUTH-OAUTH-DELEGATE-IDENT-MAPPING">
      <code class="literal">delegate_ident_mapping</code>
     </span></dt><dd><p>
       Une option avancée qui n'est pas destinée à un usage courant.
      </p><p>
       Lorsqu'elle est définie à <code class="literal">1</code>, la correspondance utilisateur
       standard via <code class="filename">pg_ident.conf</code> est ignorée, et le validateur
       OAuth prend l'entière responsabilité de la correspondance entre les identités
       et les rôles.
       Si le validateur autorise le jeton, le serveur fait confiance
       à l'autorisation de connexion sous le rôle demandé, et la connexion est
       acceptée, quelle que soit l'authentification de l'utilisateur.
      </p><p>
       Ce paramètre est incompatible avec <code class="literal">map</code>.
      </p><div class="warning"><h3 class="title">Avertissement</h3><p>
        <code class="literal">delegate_ident_mapping</code> offre une flexibilité
        supplémentaire dans la conception du système d'authentification,
        mais nécessite une implémentation rigoureuse du validateur Oauth,
        qui doit s'assurer que le jeton fourni confère bien les privilèges
        nécessaires à l'utilisateur, en plus des
        <a class="link" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth">vérifications standard</a>
        exigées pour tous les validateurs.
        À utiliser avec précaution.
       </p></div></dd></dl></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="auth-bsd.html" title="20.14. Authentification BSD"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.14. Authentification BSD</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-oauth.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="client-authentication-problems.html" title="20.16. Problèmes d&#x27;authentification">20.16. Problèmes d&#x27;authentification <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/auth-oauth.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
