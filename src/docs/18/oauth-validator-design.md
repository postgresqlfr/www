---
title: "50.1. Concevoir un module de validation de manière sécurisée"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="oauth-validators.html">Modules de validation OAuth</a></span> » <span class="breadcrumb-node">Concevoir un module de validation de manière sécurisée</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 50. Modules de validation OAuth</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/oauth-validator-design.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="oauth-validator-init.html" title="50.2. Fonctions d&#x27;initialisation">50.2. Fonctions d&#x27;initialisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 50\.1\. Concevoir un module de validation de manière sécurisée { id="OAUTH-VALIDATOR-DESIGN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-RESPONSIBILITIES">50.1.1. Responsabilités du validateur</a></span></dt><dt><span class="sect2"><a href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-GUIDELINES">50.1.2. Recommandations générales de développement</a></span></dt><dt><span class="sect2"><a href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-USERMAP-DELEGATION">50.1.3. Autorisation des utilisateurs (Délégation via usermap)</a></span></dt></dl></div><div class="warning"><h3 class="title">Avertissement</h3><p>
    Lire et comprendre entièrement cette section avant d'implémenter un module
    de validation est crucial. Un validateur défaillant est potentiellement pire
    qu'une absence totale d'authentification, car il donne une fausse impression de sécurité
    et peut être utilisé dans le cadre d'attaques ciblant d'autres composants de l'écosystème
    OAuth.
   </p></div></div>

### 50\.1\.1\. Responsabilités du validateur { id="OAUTH-VALIDATOR-DESIGN-RESPONSIBILITIES" }

<div class="pgContent"><p>
    Bien que les modules puissent adopter des approches très différentes pour valider
    les jetons, une implémentation doit généralement effectuer trois actions distinctes :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Valider le jeton</span></dt><dd><p>
       Le validateur doit d'abord s'assurer que le jeton présenté est bien un jeton
       Bearer valide pour l'authentification du client. La manière exacte dépend du
       fournisseur, mais elle implique généralement soit des opérations cryptographiques
       pour prouver que le jeton a été émis par une entité de confiance (validation
       hors ligne), soit la présentation du jeton à cette entité afin qu'elle effectue la
       validation à sa place (validation en ligne).
      </p><p>
       La validation en ligne, généralement mise en œuvre via
       <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc7662" target="_top">OAuth Token
       Introspection</a>, demande moins d'étapes de la part du module et
       permet la révocation centralisée des jetons en cas de vol ou de mauvaise
       attribution. Cependant, elle nécessite au minimum un appel réseau par
       tentative d'authentification (tous devant être réalisés dans le délai défini par
       <a class="xref" href="runtime-config-connection.html#GUC-AUTHENTICATION-TIMEOUT">authentication_timeout</a>). De plus, certains fournisseurs
       n'exposent pas de point d'introspection pour les serveurs de ressources externes.
      </p><p>
       La validation hors ligne est beaucoup plus complexe, nécessitant souvent que le
       validateur maintienne une liste de clés de signature de confiance et vérifie
       la signature cryptographique du jeton ainsi que son contenu. L'implémentation
       doit respecter à la lettre les directives du fournisseur, y compris la vérification
       de l'émetteur (« d'où vient ce jeton ? »), du destinataire (« pour qui est
       ce jeton ? ») et de la période de validité (« quand ce jeton est-il utilisable ? »).
       Comme il n'y a pas de communication avec le fournisseur, la révocation centralisée
       n'est pas possible ; les validateurs hors ligne peuvent vouloir restreindre la durée
       maximale de validité d'un jeton.
      </p><p>
       Si le jeton ne peut pas être validé, le module doit immédiatement échouer.
       Toute tentative d'authentification/autorisation est inutile si le jeton
       Bearer n'a pas été émis par une entité de confiance.
      </p></dd><dt><span class="term">Autoriser le client</span></dt><dd><p>
       Ensuite, le validateur doit s'assurer que l'utilisateur final a bien donné
       au client l'autorisation d'accéder au serveur en son nom. Cela implique
       généralement de vérifier les portées (scopes) associées au jeton, afin de
       s'assurer qu'elles couvrent l'accès à la base de données selon les paramètres
       HBA actuels.
      </p><p>
       L'objectif de cette étape est d'éviter qu'un client OAuth n'obtienne un
       jeton sous de faux prétextes. Si le validateur exige que tous les jetons
       comportent des portées couvrant l'accès à la base de données, le fournisseur
       doit alors inciter explicitement l'utilisateur à accorder cet accès lors du
       processus. Cela lui donne l'opportunité de refuser la demande si le client
       n'est pas censé utiliser ses identifiants pour se connecter à des bases de
       données.
      </p><p>
       Bien qu'il soit possible d'établir l'autorisation du client sans portées
       explicites, en s'appuyant sur une connaissance externe de l'architecture
       déployée, cela écarte l'utilisateur du processus, l'empêchant ainsi de
       détecter d'éventuelles erreurs de déploiement, erreurs qui pourraient alors
       être exploitées silencieusement. L'accès à la base de données doit être
       strictement limité aux seuls clients de confiance
       <a href="#ftn.id-1.8.17.6.3.3.2.2.3.1" class="footnote"><sup class="footnote" id="id-1.8.17.6.3.3.2.2.3.1">[17]</sup></a>
       si aucune invite ne demande à l'utilisateur des portées supplémentaires.
      </p><p>
       Même si l'autorisation échoue, un module peut choisir de continuer à
       extraire les informations d'authentification du jeton à des fins d'audit
       et de débogage.
      </p></dd><dt><span class="term">Authentifier l'utilisateur final</span></dt><dd><p>
       Enfin, le validateur doit déterminer un identifiant d'utilisateur associé
       au jeton, soit en demandant cette information au fournisseur, soit en l'extrayant
       directement du jeton, puis renvoyer cet identifiant au serveur (qui prendra
       ensuite une décision finale d'autorisation selon la configuration HBA).
       Cet identifiant sera disponible durant la session via
       <a class="link" href="functions-info.html#FUNCTIONS-INFO-SESSION-TABLE" title="Tableau 9.71. Fonctions d'information sur la session"><code class="function">system_user</code></a>
       et enregistré dans les journaux du serveur si <a class="xref" href="runtime-config-logging.html#GUC-LOG-CONNECTIONS">log_connections</a>
       est activé.
      </p><p>
       Les différents fournisseurs peuvent enregistrer divers types d'informations
       d'authentification pour un utilisateur final, généralement appelés
       <span class="emphasis"><em>claims</em></span> (revendications). En général, les fournisseurs
       documentent quelles revendications sont suffisamment fiables pour être
       utilisées dans les décisions d'autorisation, et lesquelles ne le sont pas
       (par exemple, il ne serait probablement pas judicieux d'utiliser le nom complet
       d'un utilisateur comme identifiant d'authentification, car beaucoup de fournisseurs
       permettent aux utilisateurs de modifier leur nom d'affichage de manière arbitraire).
       En définitive, le choix de la ou des revendications à utiliser dépend de
       l'implémentation du fournisseur et des besoins de l'application.
      </p><p>
       Note que la connexion anonyme ou pseudonyme est également possible, en activant
       la délégation via une table de correspondance des utilisateurs (<span class="foreignphrase"><em class="foreignphrase">usermap delegation</em></span>) ;
       voir <a class="xref" href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-USERMAP-DELEGATION" title="50.1.3. Autorisation des utilisateurs (Délégation via usermap)">Section 50.1.3</a>
      </p></dd></dl></div></div>

### 50\.1\.2\. Recommandations générales de développement { id="OAUTH-VALIDATOR-DESIGN-GUIDELINES" }

<div class="pgContent"><p>
    Les développeurs doivent garder à l'esprit les éléments suivants lors de
    l'implémentation de la validation de jetons :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Confidentialité des jetons</span></dt><dd><p>
       Les modules ne doivent jamais écrire les jetons, ni même des parties de
       jetons, dans les journaux du serveur. Cela reste vrai même si le module
       considère le jeton comme invalide ; un attaquant qui parvient à tromper
       un client pour qu'il communique avec le mauvais fournisseur ne doit pas
       pouvoir récupérer ce jeton (valide par ailleurs) depuis le disque.

      </p><p>
       Les implémentations qui envoient des jetons sur le réseau (par exemple,
       pour effectuer une validation en ligne auprès d'un fournisseur) doivent
       authentifier le pair distant et s'assurer qu'un transport fortement
       sécurisé est utilisé.
      </p></dd><dt><span class="term">Journalisation</span></dt><dd><p>
       Les modules peuvent utiliser les mêmes
       <a class="link" href="error-message-reporting.html" title="55.2. Reporter les erreurs dans le serveur">mécanismes de journalisation</a>
       que les extensions standards ; toutefois, les règles pour l'émission de
       messages vers le client sont légèrement différentes pendant la phase
       d'authentification de la connexion. En règle générale, les modules doivent
       consigner les problèmes de vérification au niveau <code class="symbol">COMMERROR</code>
       et retourner normalement, au lieu d'utiliser <code class="symbol">ERROR</code>
       ou <code class="symbol">FATAL</code> pour dérouler la pile, afin d'éviter toute fuite
       d'informations vers les clients non authentifiés.
      </p></dd><dt><span class="term">Interruptibilité</span></dt><dd><p>
       Les modules doivent rester interruptibles par des signaux, afin que le serveur
       puisse gérer correctement les délais d'authentification et les signaux d'arrêt
       émis par <span class="application">pg_ctl</span>. Par exemple, les appels
       bloquants sur des sockets doivent généralement être remplacés
       par du code capable de gérer à la fois les évènements sur les sockets et
       les interruptions sans condition de course (voir <code class="function">WaitLatchOrSocket()</code>,
       <code class="function">WaitEventSetWait()</code>, etc.), et les boucles longues
       doivent périodiquement appeler <code class="function">CHECK_FOR_INTERRUPTS()</code>.
       Ne pas suivre ces recommandations peut entraîner des sessions serveur
       non réactives.
      </p></dd><dt><span class="term">Tests</span></dt><dd><p>
       La couverture de tests complète d'un système OAuth dépasse le cadre de cette
       documentation, mais à minima, les tests négatifs doivent être considérés comme
       obligatoires. Il est trivial de concevoir un module qui laisse entrer les
       utilisateurs autorisés ; tout l'enjeu est d'empêcher l'accès aux utilisateurs
       non autorisés.
      </p></dd><dt><span class="term">Documentation</span></dt><dd><p>
       Les implémentations de validateurs doivent documenter le contenu et le format
       de l'identifiant authentifié qui est transmis au serveur pour chaque utilisateur,
       car les administrateurs de base de données (DBA) peuvent avoir besoin de cette
       information pour créer les correspondances dans <code class="filename">pg_ident.conf</code>
       (par exemple, s'agit-il d'une adresse e-mail ? d'un identifiant organisationnel ?
       d'un UUID ?).
       Elles doivent aussi indiquer s'il est sûr d'utiliser le module avec l'option
       <code class="symbol">delegate_ident_mapping=1</code>, ainsi que les éventuelles
       configurations supplémentaires nécessaires.
      </p></dd></dl></div></div>

### 50\.1\.3\. Autorisation des utilisateurs (Délégation via usermap) { id="OAUTH-VALIDATOR-DESIGN-USERMAP-DELEGATION" }

<div class="pgContent"><p>
    Le résultat standard d'un module de validation est un identifiant
    utilisateur, que le serveur comparera ensuite aux correspondances définies
    dans <a class="link" href="auth-username-maps.html" title="20.2. Correspondances d'utilisateurs"><code class="filename">pg_ident.conf</code></a>
    pour déterminer si l'utilisateur final est autorisé à se connecter.
    Toutefois, OAuth est en lui-même un cadre d'autorisation, et les jetons
    peuvent contenir des informations relatives aux privilèges de l'utilisateur.
    Par exemple, un jeton peut être associé aux groupes organisationnels auxquels
    appartient un utilisateur, ou à la liste des rôles qu'il peut assumer, et
    reproduire ces informations dans des fichiers de correspondance locaux sur
    chaque serveur n'est pas forcément souhaitable.
   </p><p>
    Pour contourner entièrement la correspondance des noms d'utilisateur et
    confier au module de validation la responsabilité supplémentaire
    d'autoriser les connexions utilisateur, le HBA peut être configuré avec
    <a class="xref" href="auth-oauth.html#AUTH-OAUTH-DELEGATE-IDENT-MAPPING">delegate_ident_mapping</a>. Le module peut alors
    utiliser les portées (scopes) du jeton ou une méthode équivalente pour décider
    si l'utilisateur est autorisé à se connecter avec le rôle souhaité.
    L'identifiant utilisateur sera toujours enregistré par le serveur, mais il
    n'interviendra plus dans la décision de poursuite de la connexion.
   </p><p>
    Avec ce mécanisme, l'authentification devient optionnelle, tant que le module
    signale que la connexion est autorisée, l'ouverture de session se poursuit,
    même si aucun identifiant utilisateur n'est renseigné. Cela permet de mettre
    en œuvre un accès anonyme ou pseudonyme à la base de données, où le fournisseur
    tiers effectue toute l'authentification nécessaire, sans fournir aucune
    information permettant d'identifier l'utilisateur au serveur (certains
    fournisseurs peuvent générer un identifiant anonymisé à enregistrer à des fins
    d'audit ultérieur).
   </p><p>
    La délégation via usermap offre une flexibilité architecturale maximale,
    mais elle fait du module de validation un point de défaillance unique pour
    l'autorisation des connexions. À utiliser avec prudence.
   </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.8.17.6.3.3.2.2.3.1" class="footnote"><p><a href="#id-1.8.17.6.3.3.2.2.3.1" class="para"><sup class="para">[17] </sup></a>
         C'est-à-dire, « de confiance » dans le sens où le client OAuth et le
         serveur <span class="productname">PostgreSQL</span> sont contrôlés par la même
         entité. Notamment, le flux de client d'autorisation par appareil
         (Device Authorization) pris en charge par libpq ne répond généralement
         pas à ce critère, car il est conçu pour des clients publics ou non fiables.
        </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 50. Modules de validation OAuth</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/oauth-validator-design.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="oauth-validator-init.html" title="50.2. Fonctions d&#x27;initialisation">50.2. Fonctions d&#x27;initialisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/oauth-validator-design.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/oauth-validators.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
