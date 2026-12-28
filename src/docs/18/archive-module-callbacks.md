---
title: "49.2. Fonctions de support d'un module d'archivage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="archive-modules.html">Modules d'archivage</a></span> » <span class="breadcrumb-node">Fonctions de support d'un module d'archivage</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/archive-module-callbacks.html">17</a> / <a href="../16/archive-module-callbacks.html">16</a> / <a href="../15/archive-module-callbacks.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="archive-module-init.html" title="49.1. Fonctions d&#x27;initialisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.1. Fonctions d&#x27;initialisation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="archive-modules.html" title="Chapitre 49. Modules d&#x27;archivage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/archive-module-callbacks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth">Chapitre 50. Modules de validation OAuth <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 49\.2\. Fonctions de support d'un module d'archivage { id="ARCHIVE-MODULE-CALLBACKS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-STARTUP">49.2.1. Fonction de rappel au démarrage</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-CHECK">49.2.2. Fonction de vérification</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-ARCHIVE">49.2.3. Fonction d'archivage</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-SHUTDOWN">49.2.4. Fonction d'arrêt</a></span></dt></dl></div><p>
   Les fonctions de support d'archivage définissent le comportement d'archivage proprement
   dit du module. Le serveur les appellera suivant les besoins pour traiter chaque
   fichier segment WAL individuellement.
  </p></div>

### 49\.2\.1\. Fonction de rappel au démarrage { id="ARCHIVE-MODULE-STARTUP" }

<div class="pgContent"><p>
    La fonction de rappel <code class="function">startup_cb</code> est appelée peu après
    le chargement du module. Ce rappel peut être utilisé pour effectuer
    toute initialisation requise. Si le module d'archivage comprend des états,
    il est possible de les stocker en
    utilisant <code class="structfield">state-&gt;private_data</code>.

</p><pre class="programlisting">
typedef void (*ArchiveStartupCB) (ArchiveModuleState *state);
</pre><p>
   </p></div>

### 49\.2\.2\. Fonction de vérification { id="ARCHIVE-MODULE-CHECK" }

<div class="pgContent"><p>
    La fonction de support <code class="function">check_configured_cb</code> est appelée pour
    déterminer si le module est pleinement configuré et prêt à traiter des
    fichiers segment WAL (par exemple, si ses paramètres de configuration sont
    définis avec des valeurs valides). Si la fonction
    <code class="function">check_configured_cb</code> n'est pas définie, le serveur
    présumera que le module est configuré.

</p><pre class="programlisting">
typedef bool (*ArchiveCheckConfiguredCB) (ArchiveModuleState *state);
</pre><p>

    Si <code class="literal">true</code> est renvoyé, le serveur procédera à l'archivage
    en appelant la fonction <code class="function">archive_file_cb</code>. Si
    <code class="literal">false</code> est renvoyé, l'archivage ne sera pas effectué, et
    l'archiver émettra le message suivant dans les traces du serveur :
</p><pre class="screen">WARNING:  archive_mode enabled, yet archiving is not configured</pre><p>
    Dans ce dernier cas, le serveur appellera périodiquement cette fonction, et
    l'archivage ne sera effectué que lorsque le booléen <code class="literal">true</code> sera
    renvoyé.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Lorsqu'il renvoie <code class="literal">false</code>, il pourrait être utile
     d'ajouter quelques informations supplémentaires au message
     d'avertissement générique. Pour cela, vous pouvez fournir un message à
     la macro <code class="function">arch_module_check_errdetail</code> avant de
     renvoyer <code class="literal">false</code>. Tout comme <code class="function">errdetail
     ()</code>, cette macro accepte une chaîne de formatage suivie d'une
     liste optionnelle d'arguments. La chaîne résultante sera émise sous la
     forme d'une ligne <code class="literal">DETAIL</code> du message d'avertissement.
    </p></div></div>

### 49\.2\.3\. Fonction d'archivage { id="ARCHIVE-MODULE-ARCHIVE" }

<div class="pgContent"><p>
    La fonction <code class="function">archive_file_cb</code> est appelée pour archiver un
    fichier segment WAL individuel.

</p><pre class="programlisting">
typedef bool (*ArchiveFileCB) (ArchiveModuleState *state, const char *file, const char *path);
</pre><p>

    Si la valeur <code class="literal">true</code> est renvoyée, le serveur procédera comme si le
    fichier était archivé avec succès, ce qui peut inclure de recycler ou supprimer
    le fichier segment WAL original. Si la valeur <code class="literal">false</code> ou une
    erreur est renvoyée, le
    serveur conservera le fichier segment WAL original et réessayera de
    l'archiver plus tard.
    <em class="replaceable"><code>file</code></em> contiendra juste le nom du fichier du segment WAL à
    archiver, alors que <code class="literal">path</code> contiendra le chemin complet du
    fichier segment WAL (nom du fichier inclus).
   </p><div class="note"><h3 class="title">Note</h3><p>
     La fonction callback <code class="function">archive_file_cb</code> est appelé dans
     un contexte mémoire succinct qui sera réinitialisé entre chaque appel.
     Si vous avez besoin d'un stockage plus permanent, créez un contexte
     mémoire dans la fonction callback <code class="function">startup_cb</code> du
     module.
    </p></div></div>

### 49\.2\.4\. Fonction d'arrêt { id="ARCHIVE-MODULE-SHUTDOWN" }

<div class="pgContent"><p>
    La fonction <code class="function">shutdown_cb</code> est appelée quand le processus
    archiver s'arrête (par exemple, après une erreur) ou si la valeur de
    <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-LIBRARY">archive_library</a> change. Si la fonction
    <code class="function">shutdown_cb</code> n'est pas définie, aucune action spécifique
    ne sera entreprise lors de ces situations.
    Si le module d'archivage gère des états, ce rappel devrait les libérer pour éviter
    des fuites mémoire.

</p><pre class="programlisting">
typedef void (*ArchiveShutdownCB) (ArchiveModuleState *state);
</pre><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="archive-module-init.html" title="49.1. Fonctions d&#x27;initialisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.1. Fonctions d&#x27;initialisation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="archive-modules.html" title="Chapitre 49. Modules d&#x27;archivage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/archive-module-callbacks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="oauth-validators.html" title="Chapitre 50. Modules de validation OAuth">Chapitre 50. Modules de validation OAuth <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/archive-module-callbacks.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/archive-modules.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
