---
title: "32.20. Support d'OAuth"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Support d'OAuth</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-ssl.html" title="32.19. Support de SSL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-threading.html" title="32.21. Comportement des programmes threadés">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.19. Support de SSL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.21. Comportement des programmes threadés</td></tr></table></div></div>

## 32\.20\. Support d'OAuth { id="LIBPQ-OAUTH" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS">32.20.1. Hooks Authdata</a></span></dt><dt><span class="sect2"><a href="libpq-oauth.html#LIBPQ-OAUTH-DEBUGGING">32.20.2. Paramètres de débogage et pour les développeurs</a></span></dt></dl></div><p>
   <span class="application">libpq</span> intègre le support du flux client OAuth v2
   Device Authorization, comme indiqué dans
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc8628" target="_top">RFC 8628</a>,
   en tant que module optionnel. Voir la <a class="link" href="install-make.html#CONFIGURE-OPTION-WITH-LIBCURL">documentation d'installation</a>
   pour des informations sur l'activation du support pour l'autorisation de
   périphérique en tant que flux natif.
  </p><p>
   Quand le support est activé et que le module optionnel est installé,
   <span class="application">libpq</span> utilisera le flux natif par défaut si le
   <a class="link" href="auth-oauth.html" title="20.15. Autorisation et authentification OAuth">demande un jeton de porteur</a> lors de
   l'authentification. Ce flux peut être utilisé même si le système exécutant
   l'application cliente n'a pas de navigateur web utilisable, par exemple lors
   de l'exécution d'un client via <acronym class="acronym">SSH</acronym>.
  </p><p>
   Par défaut, le flux natif affichera une URL à visiter et un code utilisateur
   à saisir ici :
</p><pre class="programlisting">
$ psql 'dbname=postgres oauth_issuer=https://example.com oauth_client_id=...'
Visit https://example.com/device and enter the code: ABCD-EFGH
</pre><p>
   (Cet invite pourrait être
   <a class="link" href="libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-PROMPT-OAUTH-DEVICE">personnalisée</a>.)
   L'utilisateur saisira alors son fournisseur OAuth, qui demandera s'il doit
   autoriser libpq et le serveur à réaliser des actions à leur place. Une bonne
   pratique est de toujours vérifier l'URL et les droits affichés pour s'assurer
   qu'elles correspondent à votre attente avant de continuer. Les droits ne
   doivent pas être donnés à des tiers en qui vous n'avez pas confiance.
  </p><p>
   Les applications clientes peuvent implémenter leur propre flux pour
   personnaliser l'interaction et l'intégration avec les applications. Voir
   <a class="xref" href="libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS" title="32.20.1. Hooks Authdata">Section 32.20.1</a> pour plus d'informations sur
   l'ajout d'un flux personnalisé à <span class="application">libpq</span>.
  </p><p>
   Pour qu'un flux client OAuth soit utilisable, la chaîne de connexion doit
   contenir au minimum <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-OAUTH-ISSUER">oauth_issuer</a> et
   <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-OAUTH-CLIENT-ID">oauth_client_id</a>. (Ces paramètres sont
   déterminés par le fournisseur OAuth de votre organisation.) Le flux natif
   nécessite en plus que le serveur d'autorisation OAuth publie un
   <span class="foreignphrase"><em class="foreignphrase">endpoint</em></span> d'autorisation du périphérique.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le flux natif d'autorisation du périphérique n'est actuellement pas accepté
    sur Windows. Les flux clients personnalisés peuvent toujours être
    implémentés.
   </p></div></div>

### 32\.20\.1\. Hooks Authdata { id="LIBPQ-OAUTH-AUTHDATA-HOOKS" }

<div class="pgContent"><p>
    Le comportement d'un flux OAuth peut être modifié ou remplacé par un client
    en utilisant l'API des hooks suivantes :

    </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQSETAUTHDATAHOOK"><span class="term"><code class="function">PQsetAuthDataHook</code><a id="id-1.7.3.27.8.2.1.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETAUTHDATAHOOK" class="id_link">#</a></dt><dd><p>
        Initialise <code class="symbol">PGauthDataHook</code>, surchargeant la gestion par
        <span class="application">libpq</span> d'un ou plusieurs aspects du client
        OAuth.
</p><pre class="synopsis">
void PQsetAuthDataHook(PQauthDataHook_type hook);
</pre><p>
        Si <em class="replaceable"><code>hook</code></em> vaut <code class="literal">NULL</code>, le
        gestionnaire par défaut sera réinstallé. Sinon l'application passe un
        pointeur à une fonction callback dont la signature est :
</p><pre class="programlisting">
int hook_fn(PGauthData type, PGconn *conn, void *data);
</pre><p>
        que <span class="application">libpq</span> appellera quand une action est
        requise de l'application. <em class="replaceable"><code>type</code></em> décrit la
        requête faite, <em class="replaceable"><code>conn</code></em> est le pointeur vers la
        connexion en cours d'authentification, et <em class="replaceable"><code>data</code></em>
        pointe vers les métadonnées spécifiques à la requête. Le contenu de ce
        pointeur est déterminé par <em class="replaceable"><code>type</code></em> ; voir
        <a class="xref" href="libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS-TYPES" title="32.20.1.1. Types de hook">Section 32.20.1.1</a> pour la liste
        supportée.
       </p><p>
        Les hooks peuvent être chaînés ensemble pour permettre un comportement
        coopératif et/ou une solution de repli. En général, l'implémentation
        d'un hook doit examiner le <em class="replaceable"><code>type</code></em> en entrée
        (et, potentiellement, les métadonnées de la requête et/ou la
        configuration pour la connexion <em class="replaceable"><code>conn</code></em> en cours
        d'utilisation) pour décider de gérer ou non une partie spécifique de
        authdata. Dans le cas contraire, il doit déléguer au hook précédent dans
        la chaîne (récupérable via <code class="function">PQgetAuthDataHook</code>).
       </p><p>
        Le succès est indiqué en renvoyant un entier positif. Un entier négatif
        signale une condition d'erreur et provoque l'abandon de la tentative de
        connexion. (Une valeur zéro est réservée pour l'implémentation par
        défaut.)
       </p></dd><dt id="LIBPQ-PQGETAUTHDATAHOOK"><span class="term"><code class="function">PQgetAuthDataHook</code><a id="id-1.7.3.27.8.2.1.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETAUTHDATAHOOK" class="id_link">#</a></dt><dd><p>
        Récupère la valeur actuelle de <code class="symbol">PGauthDataHook</code>.
</p><pre class="synopsis">
PQauthDataHook_type PQgetAuthDataHook(void);
</pre><p>
        Au moment de l'initialisation (avant le premier appel à
        <code class="function">PQsetAuthDataHook</code>), cette fonction renverra
        <code class="symbol">PQdefaultAuthDataHook</code>.
       </p></dd></dl></div><p>
   </p></div>

#### 32\.20\.1\.1\. Types de hook { id="LIBPQ-OAUTH-AUTHDATA-HOOKS-TYPES" }

<div class="pgContent"><p>
     Les types <code class="symbol">PGauthData</code> suivants et leur structure
     <em class="replaceable"><code>data</code></em> correspondant sont définis :

     </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-OAUTH-AUTHDATA-PROMPT-OAUTH-DEVICE"><span class="term">
        <code class="symbol">PQAUTHDATA_PROMPT_OAUTH_DEVICE</code>
        <a id="id-1.7.3.27.8.3.2.3.1.1.2" class="indexterm"></a>
       </span> <a href="#LIBPQ-OAUTH-AUTHDATA-PROMPT-OAUTH-DEVICE" class="id_link">#</a></dt><dd><p>
         Remplace l'invite par défaut de l'utilisateur lors du flux client
         natif d'autorisation du périphérique. <em class="replaceable"><code>data</code></em>
         pointe vers une instance de <code class="symbol">PGpromptOAuthDevice</code> :
</p><pre class="synopsis">
typedef struct _PGpromptOAuthDevice
{
    const char *verification_uri;   /* verification URI to visit */
    const char *user_code;          /* user code to enter */
    const char *verification_uri_complete;  /* optional combination of URI and
                                             * code, or NULL */
    int         expires_in;         /* seconds until user code expires */
} PGpromptOAuthDevice;
</pre><p>
        </p><p>
         Le flux d'autorisation de périphérique OAuth qui
         <a class="link" href="install-make.html#CONFIGURE-OPTION-WITH-LIBCURL">peut être inclus</a>
         dans <span class="application">libpq</span> nécessite que l'utilisateur
         final visite une URL avec un navigateur puis saisisse un code qui
         permet à <span class="application">libpq</span> de se connecter au serveur
         en leur nom. L'invite par défaut affiche seulement le
         <code class="literal">verification_uri</code> et le <code class="literal">user_code</code>
         sur la sortie des erreurs. Les implémentations de remplacement
         pourraient afficher cette information en utilisant toute autre méthode,
         par exemple avec une interface graphique.
        </p><p>
         Ce callback est seulement appelé lors du flux d'autorisation natif du
         périphérique. Si l'application installe un
         <a class="link" href="libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-OAUTH-BEARER-TOKEN">flux OAuth
         personnalisé</a> ou que <span class="application">libpq</span> n'était pas
         compilé avec le support du flux natif, ce type authdata ne sera pas
         utilisé.
        </p><p>
         Si un <code class="structfield">verification_uri_complete</code> non NULL est
         fourni, il pourrait être utilisé en option pour une vérification non
         textuelle (par exemple en affichant un QR-code). L'URL et le code
         utilisateur devront toujours être affichés à l'utilisateur final dans
         ce cas car le code devra être manuellement confirmé par le fournisseur
         et l'URL laisse les utilisateurs continuer, même s'ils ne peuvent pas
         utiliser la méthode non textuelle. Pour plus d'informations, voir la
         section 3.3.1 dans la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc8628#section-3.3.1" target="_top">RFC
         8628</a>.
        </p></dd><dt id="LIBPQ-OAUTH-AUTHDATA-OAUTH-BEARER-TOKEN"><span class="term">
        <code class="symbol">PQAUTHDATA_OAUTH_BEARER_TOKEN</code>
        <a id="id-1.7.3.27.8.3.2.3.2.1.2" class="indexterm"></a>
       </span> <a href="#LIBPQ-OAUTH-AUTHDATA-OAUTH-BEARER-TOKEN" class="id_link">#</a></dt><dd><p>
         Ajoute une implémentation personnalisée d'un flux, remplaçant le flux
         natif s'il est <a class="link" href="install-make.html#CONFIGURE-OPTION-WITH-LIBCURL">installé</a>. Le hook doit
         soit renvoyer directement un jeton du porteur pour la combinaison
         utilisateur/fournisseur/portée, si une est disponible sans blocage,
         soit configurer un callback asynchrone pour en récupérer un.
        </p><p>
         <em class="replaceable"><code>data</code></em> pointe vers une instance de
         <code class="symbol">PGoauthBearerRequest</code>, qui doit être remplie par cette
         implémentation :
</p><pre class="synopsis">
typedef struct PGoauthBearerRequest
{
    /* Entrées du Hook (constantes pour tous les appels) */
    const char *openid_configuration; /* URL de découverte OIDC */
    const char *scope;                /* portée(s) requise(s), ou NULL */

    /* Sorties du Hook */

    /*
     * Callback implémentant un flux personnalisé OAuth asynchrone. La signature
     * est dépendante de la plateforme : PQ_SOCKTYPE est SOCKET sur Windows, et
     * int partout ailleurs.
     */
    PostgresPollingStatusType (*async) (PGconn *conn,
                                        struct PGoauthBearerRequest *request,
                                        PQ_SOCKTYPE *altsock);

    /* Callback pour nettoyer des allocations personnalisées. */
    void        (*cleanup) (PGconn *conn, struct PGoauthBearerRequest *request);

    char       *token;   /* jeton du porteur acquis */
    void       *user;    /* données allouées définies par le hook */
} PGoauthBearerRequest;
</pre><p>
        </p><p>
         Deux pièces d'information sont fournies au hook par
         <span class="application">libpq</span> :
         <em class="replaceable"><code>openid_configuration</code></em> contient l'URL d'un
         document de découverte OAuth décrivant les flux acceptés par le serveur
         d'autorisation, et <em class="replaceable"><code>scope</code></em> contient une liste
         (potentiellement vide) de portées OAuth séparées par des espace,
         requises pour accéder au serveur. Ils peuvent être
         <code class="literal">NULL</code> pour indiquer que l'information n'est pas
         disponible. (Dans ce cas, les implémentations pourraient être capables
         d'établir les prérequis en utilisant une certaine connaissance
         pré-configurée, ou elles pourraient choisir d'échouer.)
        </p><p>
         La sortie finale du hook est <em class="replaceable"><code>token</code></em>, qui doit
         pointer vers un jeton valide du porteur pour l'utiliser sur la
         connexion. (Ce jeton doit être fourni par <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-OAUTH-ISSUER">oauth_issuer</a> et contenir les portées
         demandées, sinon la connexion sera rejetée par le module de validation
         du serveur.) La chaîne allouée du jeton doit rester valide jusqu'à ce
         que <span class="application">libpq</span> ait terminé l'étape de
         connexion ; le hook doit configurer un callback
         <em class="replaceable"><code>cleanup</code></em> qui sera appelé quand
         <span class="application">libpq</span> n'en a plus besoin.
        </p><p>
         Si une implémentation ne peut pas immédiatement produire un jeton
         (<em class="replaceable"><code>token</code></em>) lors de l'appel initial au hook,
         il doit configurer le callback <em class="replaceable"><code>async</code></em> pour
         gérer une communication non bloquante avec le serveur d'autorisation.
         <a href="#ftn.id-1.7.3.27.8.3.2.3.2.2.5.3" class="footnote"><sup class="footnote" id="id-1.7.3.27.8.3.2.3.2.2.5.3">[16]</sup></a>
         Elle sera appelée pour commencer le flux immédiatement au retour du
         hook. Quand le callback ne peut plus avancer sans bloquer, il doit
         renvoyer soit <code class="symbol">PGRES_POLLING_READING</code> soit
         <code class="symbol">PGRES_POLLING_WRITING</code> après avoir configuré
         <code class="literal">*altsock</code> sur le descripteur de fichier qui sera
         marqué prêt en lecture/écriture quand la progression pourra reprendre.
         (Ce descripteur est ensuite fourniau haut niveau de la boucle
         d'interrogation via <code class="function">PQsocket()</code>.) Renvoyez
         <code class="symbol">PGRES_POLLING_OK</code> après avoir configuré
         <em class="replaceable"><code>token</code></em> quand le flux est terminé, ou
         <code class="symbol">PGRES_POLLING_FAILED</code> pour indiquer l'échec.
        </p><p>
         Les implémentations pourraient vouloir enregistrer des données
         supplémentaires entre les appels aux callbacks
         <em class="replaceable"><code>async</code></em> et <em class="replaceable"><code>cleanup</code></em>.
         Le pointeur <em class="replaceable"><code>user</code></em> est fourni dans ce
         but ; <span class="application">libpq</span> ne touchera pas à son
         contenu et les applications pourraient l'utiliser à leur convenance.
         (Rappelez-vous de libérer toute allocation pendant le nettoyage du
         jeton.)
        </p></dd></dl></div><p>
    </p></div>

### 32\.20\.2\. Paramètres de débogage et pour les développeurs { id="LIBPQ-OAUTH-DEBUGGING" }

<div class="pgContent"><p>
    Un « mode de debogage dangereux » peut être activé en configurant
    la variable d'environnement <code class="envar">PGOAUTHDEBUG=UNSAFE</code>. Cette
    fonctionnalité est fournie pour faciliter uniquement le développement
    local et les tests. Il fait plusieurs choses que vous ne voulez pas sur un
    système de production :

    </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
       permet l'utilisation d'HTTP (donc non chiffré) pendant l'échange avec le
       fournisseur OAuth
      </p></li><li class="listitem"><p>
       permet de remplacer la liste CA de confiance du système avec le contenu
       de la variable d'environnement <code class="envar">PGOAUTHCAFILE</code>
      </p></li><li class="listitem"><p>
       affiche le trafic HTTP (contenant plusieurs secrets critiques) sur la
       sortie des erreurs pendant le flux OAuth
      </p></li><li class="listitem"><p>
       permet l'utilisation d'intervalles de nouvelles tentatives à zéro seconde
       qui peut causer le fait que le client entre dans une boucle et consomme
       sans raison du CPU
      </p></li></ul></div><p>
   </p><div class="warning"><h3 class="title">Avertissement</h3><p>
     Ne partagez pas la sortie d'un trafic de flux OAuth avec des tierces
     parties. Il contient des secrets qui peuvent être utilisés pour attaquer
     vos clients et serveurs.
    </p></div><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.7.3.27.8.3.2.3.2.2.5.3" class="footnote"><p><a href="#id-1.7.3.27.8.3.2.3.2.2.5.3" class="para"><sup class="para">[16] </sup></a>
           Réaliser des opérations bloquantes lors de l'appel du hook
           <code class="symbol">PQAUTHDATA_OAUTH_BEARER_TOKEN</code> interférera avec
           l'API de connexion non bloquante, tel que
           <code class="function">PQconnectPoll</code> et empêchera les connexions
           concurrentes de progresser. Les applications qui utilisent seulement
           les primitives de connexion synchrones, comme
           <code class="function">PQconnectdb</code>, pourraient récupérer en synchrone
           un jeton provenant du hook au lieu d'implémenter le callback
           <em class="replaceable"><code>async</code></em> mais elles seront nécessairement
           limitées à une connexion à la fois.
          </p></div></div></div>
