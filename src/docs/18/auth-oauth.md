---
title: "20.15. Autorisation et authentification OAuth"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Autorisation et authentification OAuth</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-bsd.html" title="20.14. Authentification BSD">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 20. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="client-authentication-problems.html" title="20.16. Problèmes d'authentification">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.14. Authentification BSD </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.16. Problèmes d'authentification</td></tr></table></div></div>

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
  </p></div>
