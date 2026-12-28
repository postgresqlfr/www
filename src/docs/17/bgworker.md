---
title: "Chapitre 46. Processus en tâche de fond (background worker)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Processus en tâche de fond (background worker)</span><div class="supported-versions">Supported Versions: <a href="../18/bgworker.html">18</a> / <strong>17</strong> / <a href="../16/bgworker.html">16</a> / <a href="../15/bgworker.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="spi-exemples.html" title="45.6. Exemples"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 45.6. Exemples</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="server-programming.html" title="Partie V. Programmation serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/bgworker.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47. Décodage logique (Logical Decoding) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 46\. Processus en tâche de fond (background worker) { id="BGWORKER" }

<div class="pgContent"><a id="id-1.8.13.2" class="indexterm"></a><p>
  PostgreSQL peut être étendu pour lancer du code utilisateur dans des processus
  séparés. Ces processus sont démarrés, arrêtés et supervisés par
  <code class="command">postgres</code>, ce qui leur permet d'avoir un cycle de vie
  étroitement lié au statut du serveur. Ces processus sont attachés à la zone de
  mémoire partagée de <span class="productname">PostgreSQL</span> et ont l'option de
  se connecter aux bases de manière interne ; ils peuvent également
  exécuter de multiples transactions séquentiellement, comme n'importe quel
  processus client standard connecté au serveur. De plus, en se liant avec la
  bibliothèque <span class="application">libpq</span>, ils peuvent se connecter au
  serveur et se comporter comme une application cliente standard.
 </p><div class="warning"><h3 class="title">Avertissement</h3><p>
   Il y a de considérables risques de robustesse et sécurité lorsque l'on utilise
   des processus background worker. En effet, ceux-ci étant écrits en langage
   <code class="literal">C</code>, ils ont un accès total aux données. Les administrateurs
   désirant activer des modules incluant des processus background worker devraient
   prendre énormément de précautions. Seuls les modules soigneusement testés
   devraient être autorisés à lancer des processus background worker.
  </p></div><p>
  Les processus en tâche de fond peuvent être initialisés au moment où
  <span class="productname">PostgreSQL</span> est démarré en incluant le nom du
  module dans <code class="varname">shared_preload_libraries</code>.  Un module qui
  souhaite fonctionner comme un processus en tâche de fond peut s'enregistrer en
  appelant <code class="function">RegisterBackgroundWorker(<code class="type">BackgroundWorker</code>
   <em class="parameter"><code>*worker</code></em>)</code> dans son
  <code class="function">_PG_init()</code>.  Les processus en tâche de fond peuvent
  également être démarrés après que le système ait démarré et soit en
  fonctionnement en appelant la fonction
  <code class="function">RegisterDynamicBackgroundWorker( <code class="type">BackgroundWorker</code>
   <em class="parameter"><code>*worker</code></em>, <code class="type">BackgroundWorkerHandle</code>
   <em class="parameter"><code>**handle</code></em>)</code>. À la différence de
  <code class="function">RegisterBackgroundWorker</code>, qui ne peut être appelée que
  depuis le processus
  postmaster,<code class="function">RegisterDynamicBackgroundWorker</code> doit être
  appelée depuis un processus client standard ou un processus en tâche de
  fond.
 </p><p>
  La structure <code class="structname">BackgroundWorker</code> est définie ainsi :
  </p><pre class="programlisting">
typedef void (*bgworker_main_type)(Datum main_arg);
typedef struct BackgroundWorker
{
    char        bgw_name[BGW_MAXLEN];
    char        bgw_type[BGW_MAXLEN];
    int         bgw_flags;
    BgWorkerStartTime bgw_start_time;
    int         bgw_restart_time;       /* in seconds, or BGW_NEVER_RESTART */
    char        bgw_library_name[MAXPGPATH];
    char        bgw_function_name[BGW_MAXLEN];
    Datum       bgw_main_arg;
    char        bgw_extra[BGW_EXTRALEN];
    pid_t       bgw_notify_pid;
} BackgroundWorker;
  </pre><p>
 </p><p>
  <code class="structfield">bgw_name</code> et <code class="structfield">bgw_type</code>
  sont des chaînes de caractères à utiliser
  dans les messages de trace, liste de processus et autres listes similaires.
  <code class="structfield">bgw_type</code> devrait être identique pour tous les
  processus en tâche de fond du même type pour qu'il soit possible de grouper
  ces processus avec une liste des processus par exemple. Par contre,
  <code class="structfield">bgw_name</code> peut contenir des informations
  supplémentaires sur ce processus spécifique. (Typiquement, la chaîne de
  <code class="structfield">bgw_name</code> contiendra le type en quelque sort, mais
  ce n'est pas requis strictement.)
 </p><p>
  <code class="structfield">bgw_flags</code> est un masque de bit OR indiquant les
  capacités que veut le module. Les valeurs possibles sont
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">BGWORKER_SHMEM_ACCESS</code></span></dt><dd><p>
      <a id="id-1.8.13.8.2.1.2.1.1" class="indexterm"></a>
      Réclame un accès à la mémoire partagée. C'est requis.
     </p></dd><dt><span class="term"><code class="literal">BGWORKER_BACKEND_DATABASE_CONNECTION</code></span></dt><dd><p>
      <a id="id-1.8.13.8.2.2.2.1.1" class="indexterm"></a>
      Réclame la capacité à établir une connexion à une base à partir de
      laquelle il peut ensuite exécuter des transactions et des requêtes. Un
      processus en tâche de fond utilisant
      <code class="literal">BGWORKER_BACKEND_DATABASE_CONNECTION</code> pour se connecter
      à une base doit aussi s'attacher à la mémoire partagée en utilisant
      <code class="literal">BGWORKER_SHMEM_ACCESS</code>. Dans le cas contraire, son
      démarrage échouera.
     </p></dd></dl></div><p>

 </p><p>
  <code class="structfield">bgw_start_time</code> spécifie l'état du serveur dans lequel
  <code class="command">postgres</code> devrait démarrer le processus ; les valeurs possibles
  sont <code class="literal">BgWorkerStart_PostmasterStart</code> (démarrer dès que
  <code class="command">postgres</code> lui-même a fini sa propre initialisation ;
  les processus réclamant celà ne sont pas éligibles à une connexion à la base de données),
  <code class="literal">BgWorkerStart_ConsistentState</code> (démarrer dès qu'un état cohérent
  a été atteint sur un serveur esclave en lecture seule, permettant aux processus de se
  connecter aux bases et d'exécuter des requêtes en lecture seule), et
  <code class="literal">BgWorkerStart_RecoveryFinished</code> (démarrer dès que le système
  est entré dans un état de lecture-écriture normal). Notez que les deux dernières
  valeurs sont équivalentes sur un serveur qui n'est pas un esclave en lecture seule.
  Notez également que ces valeurs indiquent uniquement quand les processus doivent
  être démarrés ; ils ne s'arrêtent pas quand un état différent est atteint.
 </p><p>
  <code class="structfield">bgw_restart_time</code> est un intervalle, en secondes,
  que <code class="command">postgres</code> doit attendre avant de redémarrer un
  processus, si celui-ci a subi un arrêt brutal. Cet intervalle peut être une valeur
  positive ou <code class="literal">BGW_NEVER_RESTART</code>, indiquant de ne pas redémarrer
  le processus suite à un arrêt brutal.
 </p><p>
  <code class="structfield">bgw_library_name</code> est le nom d'une bibliothèque
  dans laquelle le point d'entrée initial pour le processus en tâche de fond
  devrait être recherché. La bibliothèque nommée sera chargée dynamiquement
  par le processus en tâche de fond et <code class="structfield">bgw_function_name</code>
  sera utiliser pour identifier la fonction à appeler. S'il appelle une fonction
  du code du moteur, il faudrait plutôt le configurer à
  <code class="literal">"postgres"</code>.
 </p><p>
  <code class="structfield">bgw_function_name</code> est le nom de la fonction à utiliser
  comme point d'entrée vers le nouveau background worker. Si cette fonction est
  dans une bibliothèque chargée dynamiquement, elle doit être marquée
  <code class="literal">PGDLLEXPORT</code> (et non pas <code class="literal">static</code>).
 </p><p>
  <code class="structfield">bgw_main_arg</code> est l'argument <code class="type">Datum</code> de
  la fonction principale du processus. Cette fonction principale devrait prendre
  un seul argument de type <code class="type">Datum</code> et renvoyer <code class="type">void</code>.
  <code class="structfield">bgw_main_arg</code> sera passé comme argument. De plus,
  la variable globale <code class="literal">MyBgworkerEntry</code> pointe vers une copie
  de la structure <code class="structname">BackgroundWorker</code> passé au moment de
  l'enregistrement ; le processus pourrait trouver utile d'examiner cette
  structure.
 </p><p>
  Sur Windows (et partout où <code class="literal">EXEC_BACKEND</code> est défini) ou
  dans des processus en tâche de fond dynamiques, il n'est pas sûr de passer
  un <code class="type">Datum</code> par référence, il faut le passer par valeur. Si un
  argument est requis, il est plus sûr de passer un int32 ou toute autre petite
  valeur et l'utiliser comme un index d'un tableau alloué en mémoire partagée.
  Si une valeur comme un <code class="type">cstring</code> ou un <code class="type">text</code> est
  passée, alors le pointeur ne sera pas valide à partir du nouveau processus
  en tâche de fond.
 </p><p>
  <code class="structfield">bgw_extra</code> peut contenir des données
  supplémentaires à fournir au background worker. Contrairement à
  <code class="structfield">bgw_main_arg</code>, cette donnée n'est pas fourni comme
  argument de la fonction principale du processus. Elle est accessible via la
  variable <code class="literal">MyBgworkerEntry</code>, comme discuté ci-dessus.
 </p><p>
  <code class="structfield">bgw_notify_pid</code> est le PID d'un processus client
  PostgreSQL auquel le postmaster devrait envoyer un signal <code class="literal">SIGUSR1</code>
  quand le processus est démarré ou quitte.  Il devrait valoir 0 pour les
  processus en tâche de fond enregistrés lors du démarrage du postmaster, ou
  quand le processus client enregistrant le processus en tâche de fond ne
  souhaite pas attendre que le processus en tâche de fond ne démarre.  Sinon,
  il devrait être initialisé à <code class="literal">MyProcPid</code>.
 </p><p>Une fois démarré, le processus peut se connecter à une base en appelant
  <code class="function">BackgroundWorkerInitializeConnection(<em class="parameter"><code>char *dbname</code></em>, <em class="parameter"><code>char *username</code></em>, <em class="parameter"><code>uint32 flags</code></em>)</code> ou
  <code class="function">BackgroundWorkerInitializeConnectionByOid(<em class="parameter"><code>Oid dboid</code></em>, <em class="parameter"><code>Oid useroid</code></em>, <em class="parameter"><code>uint32 flags</code></em>)</code>.
  Cela autorise le processus à exécuter des transactions et des requêtes en
  utilisant l'interface <code class="literal">SPI</code>. Si <code class="varname">dbname</code>
  vaut NULL ou que <code class="varname">dboid</code> vaut
  <code class="literal">InvalidOid</code>, la session n'est pas connectée à une base en
  particulier, mais les catalogues partagés peuvent être accédés. Si
  <code class="varname">username</code> vaut NULL ou que <code class="varname">useroid</code> vaut
  <code class="literal">InvalidOid</code>, le processus sera démarré avec le superutilisateur
  créé durant <code class="command">initdb</code>. Si
  <code class="literal">BGWORKER_BYPASS_ALLOWCONN</code> est indiqué pour le paramètre
  <code class="varname">flags</code>, il est possible de contourner la restriction de se
  connecter aux bases de données ne permettant pas une connexions des
  utilisateurs.
  Si <code class="literal">BGWORKER_BYPASS_ROLELOGINCHECK</code> est indiqué pour le
  paramètre <code class="varname">flags</code>, il est possible de contourner la
  vérification du compte pour le rôle utilisé pour se connecter aux bases.
  Un background worker ne peut être appelé que par une de ces
  deux fonctions, et seulement une fois. Il n'est pas possible de changer de
  base de données.
 </p><p>
  Les signaux sont initialement bloqués jusqu'à ce que le contrôle atteigne
  la fonction principale du background worker, et doivent être débloqués
  par elle ; cela permet une personnalisation des
  gestionnaires de signaux du processus, si nécessaire. Les signaux peuvent
  être débloqués dans le nouveau processus en appellant
  <code class="function">BackgroundWorkerUnblockSignals</code> et bloqués en appelant
  <code class="function">BackgroundWorkerBlockSignals</code>.
 </p><p>
  Si <code class="structfield">bgw_restart_time</code> est configuré à
  <code class="literal">BGW_NEVER_RESTART</code> pour un processus en tâche de fond ou
  s'il quitte avec un code de sortie 0, ou encore s'il est terminé par
  <code class="function">TerminateBackgroundWorker</code>, il sera automatiquement
  désenregistré par le postmaster lors de sa sortie.  Sinon, il sera redémarré
  après que la période de temps configurée via
  <code class="structfield">bgw_restart_time</code>, ou immédiatement si le
  postmaster réinitialise l'instance à cause d'une défaillance d'un processus
  client.  Les processus en tâche de fond qui nécessitent de suspendre leur
  exécution seulement temporairement devraient utiliser un sommeil interruptible
  plutôt que de quitter. Vérifiez que le drapeau
  <code class="literal">WL_POSTMASTER_DEATH</code> est positionné lors de l'appel à cette
  fonction, et vérifiez le code retour pour une sortie rapide dans le cas
  d'urgence où <code class="command">postgres</code> lui-même se termine.
 </p><p>
  Quand un processus en tâche de fond est enregistré en utilisant la fonction
  <code class="function">RegisterDynamicBackgroundWorker</code>, le processus client
  effectuant cet enregistrement peut obtenir des informations concernant le
  statut du processus en tâche de fond.  Les processus clients souhaitant faire
  cela devraient fournir l'adresse d'un <code class="type">BackgroundWorkerHandle *</code>
  comme second argument pour <code class="function">RegisterDynamicBackgroundWorker</code>.
  Si l'enregistrement du processus en tâche de fond est réussi, ce pointeur
  sera initialisé avec un handle opaque qui peut alors être fourni à
  <code class="function">GetBackgroundWorkerPid(<em class="parameter"><code>BackgroundWorkerHandle *</code></em>, <em class="parameter"><code>pid_t *</code></em>)</code> ou
  <code class="function">TerminateBackgroundWorker(<em class="parameter"><code>BackgroundWorkerHandle *</code></em>)</code>.
  <code class="function">GetBackgroundWorkerPid</code> peut être utilisé pour interroger
  le statut du processus en tâche de fond : une valeur de retour valant
  <code class="literal">BGWH_NOT_YET_STARTED</code> indique que le processus en tâche de
  fond n'a pas encore été démarré par le postmaster;
  <code class="literal">BGWH_STOPPED</code> indique qu'il a été démarré mais n'est plus
  en fonctionnement; et <code class="literal">BGWH_STARTED</code> indique qu'il est
  actuellement en fonctionnement.  Dans le dernier cas, le PID sera également
  renvoyé via le deuxième argument.
  <code class="function">TerminateBackgroundWorker</code> demande postmaster d'envoyer
  un signal  <code class="literal">SIGTERM</code> au processus en tâche de fond s'il est
  en train de fonctionner, et de le désenregistrer dès qu'il ne sera plus en
  fonctionnement.
 </p><p>
  Dans certains cas, un processus qui enregistre un processus en tâche de
  fond peut souhaiter attendre le démarrage du processus en tâche de fond.
  Ceci peut être fait en initialisant <code class="structfield">bgw_notify_pid</code>
  à <code class="literal">MyProcPid</code> et en fournissant ensuite le
  <code class="type">BackgroundWorkerHandle *</code> obtenu au moment de l'enregistrement à
  la fonction
  <code class="function">WaitForBackgroundWorkerStartup(<em class="parameter"><code>BackgroundWorkerHandle
    *handle</code></em>, <em class="parameter"><code>pid_t *</code></em>)</code>.
  Cette fonctionne bloquera jusqu'à ce que le postmaster ait tenté de démarrer
  le processus en tâche de fond, ou jusqu'à l'arrêt du postmaster.  Si le
  processus en tâche de fond est en fonctionnement, la valeur retournée sera
  <code class="literal">BGWH_STARTED</code>, et le PID sera écrit à l'adresse fournie.
  Sinon, la valeur de retour sera <code class="literal">BGWH_STOPPED</code> ou
  <code class="literal">BGWH_POSTMASTER_DIED</code>.
 </p><p>
  Un processus peut aussi attendre l'arrêt d'un autre processus en tâche de
  fond, en utilisant la fonction
  <code class="function">WaitForBackgroundWorkerShutdown(<em class="parameter"><code>BackgroundWorkerHandle
    *handle</code></em>)</code> et en passant le
  <code class="type">BackgroundWorkerHandle *</code> obtenu à l'enregistrement. Cette
  fonction bloquera l'exécution jusqu'à l'arrêt de l'autre processus ou
  jusqu'à la mort de postmaster. Quand le processus en tâche de fond quitte,
  la valeur de retour est <code class="literal">BGWH_STOPPED</code>. Si postmaster
  meurt, il renverra <code class="literal">BGWH_POSTMASTER_DIED</code>.
 </p><p>
  Les processus en tâche de fond peuvent envoyer des messages de notificatio
  asynchrones, soit en utilisant la commande <code class="command">NOTIFY</code> via
  <acronym class="acronym">SPI</acronym>, soit directement avec <code class="function">Async_Notify
  ()</code>. De telles notifications seront envoyées au moment du commit.
  Les processus en tâche de fond ne doivent pas s'enregistrer pour recevoir
  des notifications asynchrones avec la commande <code class="command">LISTEN</code>,
  car il n'existe pas d'infrastructure pour qu'un tel processus puisse
  consommer ce type de notifications.
 </p><p>
  Le module contrib <code class="filename">src/test/modules/worker_spi</code> contient
  un exemple fonctionnel, qui démontre quelques techniques utiles.
 </p><p>
  Le nombre maximum de processus en tâche de fond enregistré est limité par
  <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="spi-exemples.html" title="45.6. Exemples"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 45.6. Exemples</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="server-programming.html" title="Partie V. Programmation serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/bgworker.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47. Décodage logique (Logical Decoding) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/bgworker.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/bgworker.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
