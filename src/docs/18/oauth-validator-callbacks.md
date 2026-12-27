---
title: "50.3. Fonctions callbacks du validateur OAuth"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="oauth-validators.html">Modules de validation OAuth</a></span> » <span class="breadcrumb-node">Fonctions callbacks du validateur OAuth</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="oauth-validator-init.html" title="50.2. Fonctions d'initialisation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="reference.html" title="Partie VI. Référence">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">50.2. Fonctions d'initialisation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie VI. Référence</td></tr></table></div></div>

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
   </p></div>
