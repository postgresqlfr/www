---
title: "50.2. Fonctions d'initialisation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="oauth-validators.html">Modules de validation OAuth</a></span> » <span class="breadcrumb-node">Fonctions d'initialisation</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="oauth-validator-design.html" title="50.1. Concevoir un module de validation de manière sécurisée">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="oauth-validator-callbacks.html" title="50.3. Fonctions callbacks du validateur OAuth">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">50.1. Concevoir un module de validation de manière sécurisée </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 50.3. Fonctions callbacks du validateur OAuth</td></tr></table></div></div>

## 50\.2\. Fonctions d'initialisation { id="OAUTH-VALIDATOR-INIT" }

<div class="pgContent"><a id="id-1.8.17.7.2" class="indexterm"></a><p>
   Les modules de validation OAuth sont chargés dynamiquement à partir des
   bibliothèques partagées listées dans <a class="xref" href="runtime-config-connection.html#GUC-OAUTH-VALIDATOR-LIBRARIES">oauth_validator_libraries</a>.
   Les modules sont chargés à la demande lorsqu'une tentative de connexion le requiert.
   Le chemin de recherche standard des bibliothèques est utilisé pour localiser la
   bibliothèque. Pour fournir les fonctions de callback du validateur et indiquer que la
   bibliothèque est bien un module de validation OAuth, une fonction nommée
   <code class="function">_PG_oauth_validator_module_init</code> doit être définie.
   La valeur de retour de cette fonction doit être un pointeur vers une structure
   de type <code class="structname">OAuthValidatorCallbacks</code>, qui contient un nombre
   magique ainsi que des pointeurs vers les fonctions de validation du module.
   Le pointeur retourné doit avoir une durée de vie égale à celle du serveur,
   ce qui est généralement obtenu en le définissant comme une variable
   <code class="literal">static const</code> dans la portée globale.
</p><pre class="programlisting">
typedef struct OAuthValidatorCallbacks
{
    uint32        magic;            /* doit être défini à PG_OAUTH_VALIDATOR_MAGIC */

    ValidatorStartupCB startup_cb;
    ValidatorShutdownCB shutdown_cb;
    ValidatorValidateCB validate_cb;
} OAuthValidatorCallbacks;

typedef const OAuthValidatorCallbacks *(*OAuthValidatorModuleInit) (void);
</pre><p>

   Seule la fonction callback <code class="structfield">validate_cb</code> est obligatoire, les autres
    sont optionnelles.
  </p></div>
