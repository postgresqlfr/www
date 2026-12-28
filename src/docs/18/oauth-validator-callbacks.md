---
title: "50.3. Fonctions callbacks du validateur OAuth"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="oauth-validators.html">Modules de validation OAuth</a></span> » <span class="breadcrumb-node">Fonctions callbacks du validateur OAuth</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="oauth-validator-init.html" title="50.2. Fonctions d&#x27;initialisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 50.2. Fonctions d&#x27;initialisation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/oauth-validator-callbacks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="reference.html" title="Partie VI. Référence">Partie VI. Référence <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 50\.3\. Fonctions callbacks du validateur OAuth { id="OAUTH-VALIDATOR-CALLBACKS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-STARTUP">50.3.1. Callback d'initialisation (Startup)</a></span></dt><dt><span class="sect2"><a href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-VALIDATE">50.3.2. Callback de validation</a></span></dt><dt><span class="sect2"><a href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-SHUTDOWN">50.3.3. Callback d'arrêt (Shutdown)</a></span></dt></dl></div><p>
   Les modules de validation OAuth implémentent leur fonctionnalité en définissant
   un ensemble de fonctions callbacks. Le serveur les appelle selon les besoins
   pour traiter la demande d'authentification de l'utilisateur.
  </p></div>

### 50\.3\.1\. Callback d'initialisation (Startup) { id="OAUTH-VALIDATOR-CALLBACK-STARTUP" }

<div class="pgContent"><p>
    La fonction callback <code class="function">startup_cb</code> est appelée immédiatement après
    le chargement du module. Cette fonction peut être utilisée pour initialiser un état
    local et effectuer d'autres actions d'initialisation si nécessaire.
    Si le module de validation conserve un état, il peut l'enregistrer dans
    <code class="structfield">state-&gt;private_data</code>.

</p><pre class="programlisting">
typedef void (*ValidatorStartupCB) (ValidatorModuleState *state);
</pre><p>
   </p></div>

### 50\.3\.2\. Callback de validation { id="OAUTH-VALIDATOR-CALLBACK-VALIDATE" }

<div class="pgContent"><p>
    La fonction callback <code class="function">validate_cb</code> est exécutée lors de l'échange OAuth
    lorsqu'un utilisateur tente de s'authentifier à l'aide d'OAuth. Tout état défini
    dans des appels précédents sera disponible via <code class="structfield">state-&gt;private_data</code>.

</p><pre class="programlisting">
typedef bool (*ValidatorValidateCB) (const ValidatorModuleState *state,
                                     const char *token, const char *role,
                                     ValidatorModuleResult *result);
</pre><p>

    <em class="replaceable"><code>token</code></em> contiendra le jeton Bearer à valider.
    <span class="application">PostgreSQL</span> garantit que le jeton est syntaxiquement valide,
    mais aucune autre validation n'a encore été effectuée.
    <em class="replaceable"><code>role</code></em> contiendra le rôle avec lequel l'utilisateur
    souhaite se connecter. La fonction doit renseigner les paramètres de sortie
    dans la structure <code class="literal">result</code>, qui est définie comme suit :

</p><pre class="programlisting">
typedef struct ValidatorModuleResult
{
    bool        authorized;
    char       *authn_id;
} ValidatorModuleResult;
</pre><p>

    La connexion ne se poursuivra que si le module définit
    <code class="structfield">result-&gt;authorized</code> à <code class="literal">true</code>.
    Pour authentifier l'utilisateur, le nom d'utilisateur authentifié (déterminé
    via le jeton) doit être alloué avec <code class="function">palloc</code> et renvoyé
    dans le champ <code class="structfield">result-&gt;authn_id</code>.
    Alternativement, <code class="structfield">result-&gt;authn_id</code> peut être défini à
    <code class="literal">NULL</code> si le jeton est valide, mais que l'identité de l'utilisateur
    associée ne peut pas être déterminée.
   </p><p>
    Un validateur peut retourner <code class="literal">false</code> pour signaler une erreur interne,
    dans ce cas, les autres paramètres du résultat sont ignorés et la connexion échoue.
    Sinon, le validateur doit retourner <code class="literal">true</code> pour indiquer
    que le jeton a été traité et qu'une décision d'autorisation a été prise.
   </p><p>
    Le comportement après le retour de <code class="function">validate_cb</code> dépend de la
    configuration HBA spécifique. Normalement, le nom d'utilisateur dans
    <code class="structfield">result-&gt;authn_id</code> doit correspondre exactement au rôle
    avec lequel l'utilisateur tente de se connecter (ce comportement peut être modifié
    à l'aide d'une table de correspondance d'utilisateurs). Mais lorsqu'on utilise
    une règle HBA avec <code class="literal">delegate_ident_mapping</code> activé,
    <span class="productname">PostgreSQL</span> ne vérifiera pas la valeur de
    <code class="structfield">result-&gt;authn_id</code> ; dans ce cas, il revient
    au validateur de s'assurer que le jeton confère les privilèges nécessaires
    pour que l'utilisateur puisse se connecter avec le
    <em class="replaceable"><code>role</code></em> spécifié.
   </p></div>

### 50\.3\.3\. Callback d'arrêt (Shutdown) { id="OAUTH-VALIDATOR-CALLBACK-SHUTDOWN" }

<div class="pgContent"><p>
    La fonction callback <code class="function">shutdown_cb</code> est appelée lorsque le
    processus backend associé à la connexion a terminé la validation des jetons
    pour la connexion. Si le module de validation a alloué de la mémoire ou
    d'autres ressources, cette fonction doit les libérer afin d'éviter les
    fuites de mémoire.
</p><pre class="programlisting">
typedef void (*ValidatorShutdownCB) (ValidatorModuleState *state);
</pre><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="oauth-validator-init.html" title="50.2. Fonctions d&#x27;initialisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 50.2. Fonctions d&#x27;initialisation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/oauth-validator-callbacks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="reference.html" title="Partie VI. Référence">Partie VI. Référence <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/oauth-validator-callbacks.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/oauth-validators.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
