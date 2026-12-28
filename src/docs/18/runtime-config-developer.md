---
title: "19.17. Options pour les développeurs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Options pour les développeurs</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/runtime-config-developer.html">17</a> / <a href="../16/runtime-config-developer.html">16</a> / <a href="../15/runtime-config-developer.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config-custom.html" title="19.16. Options personnalisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.16. Options personnalisées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/runtime-config-developer.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-short.html" title="19.18. Options courtes">19.18. Options courtes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.17\. Options pour les développeurs { id="RUNTIME-CONFIG-DEVELOPER" }

<div class="pgContent"><p>
    Les paramètres qui suivent ont été développés à des fins de test et ne
    doivent pas être utilisés sur une base de production. Cependant, certains
    d'entre eux peuvent aider à restaurer des bases de données corrompues. En
    tant que tel, ils sont exclus du fichier d'exemple de
    <code class="filename">postgresql.conf</code>. Un certain nombre d'entre eux
    requièrent des options de compilation spéciales pour fonctionner.
   </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-ALLOW-IN-PLACE-TABLESPACES"><span class="term"><code class="varname">allow_in_place_tablespaces</code> (<code class="type">boolean</code>)
     <a id="id-1.6.6.20.3.1.1.3" class="indexterm"></a>
     </span> <a href="#GUC-ALLOW-IN-PLACE-TABLESPACES" class="id_link">#</a></dt><dd><p>
       Autorise la création de tablespaces dans des répertoires à l'intérieur de
       <code class="filename">pg_tblspc</code>, quand une chaîne vide d'emplacement est
       fournie à la commande. Ceci a pour but de permettre de tester des
       scénarios de réplication où les serveurs primaire et secondaire sont
       exécutés sur la même machine.  De tels répertoires pourraient gêner les
       outils de sauvegarde qui s'attendent à ne trouver que des liens
       symboliques dans ce répertoire. Seuls les superutilisateurs et les
       utilisateurs avec le droit <code class="literal">SET</code> approprié peuvent
       modifier cette configuration.
      </p></dd><dt id="GUC-ALLOW-SYSTEM-TABLE-MODS"><span class="term"><code class="varname">allow_system_table_mods</code> (<code class="type">boolean</code>)</span> <a href="#GUC-ALLOW-SYSTEM-TABLE-MODS" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.2.2.1" class="indexterm"></a><p>
       Permet les modifications de la structure de tables systèmes ainsi que
       certaines autres actions risquées sur les tables systèmes. Ceci n'est
       autrement pas autorisé, y compris pour les superutilisateurs. Une
       mauvaise utilisation de ce paramètre peut causer des pertes de données
       irrécupérables ou une corruption sérieuse du système de bases de
       données. Seuls les superutilisateurs et les utilisateurs disposant des
       droits <code class="literal">SET</code> adéquats peuvent modifier ce paramètre.
      </p></dd><dt id="GUC-BACKTRACE-FUNCTIONS"><span class="term"><code class="varname">backtrace_functions</code> (<code class="type">string</code>)
      <a id="id-1.6.6.20.3.3.1.3" class="indexterm"></a>
     </span> <a href="#GUC-BACKTRACE-FUNCTIONS" class="id_link">#</a></dt><dd><p>
       Ce paramètre contient une liste de noms de fonctions C séparés par des
       virgules. Si une erreur est levée et que le nom d'une fonction C où une
       erreur survient correspond à une valeur de la liste, alors la pile
       d'appel est écrite dans les traces du serveur avec le message d'erreur.
       Ceci peut être utilisé pour déboguer des aires spécifiques du code
       source.
      </p><p>
       Cette fonctionnalité n'est pas disponible sur toutes les plateformes et
       la qualité des traces dépend des options de compilation.
      </p><p>
       Ce paramètre peut seulement être configuré par les superutilisateurs
       et les utilisateurs disposant des droits <code class="literal">SET</code> adéquats.
      </p></dd><dt id="GUC-DEBUG-COPY-PARSE-PLAN-TREES"><span class="term"><code class="varname">debug_copy_parse_plan_trees</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.4.1.3" class="indexterm"></a>
      </span> <a href="#GUC-DEBUG-COPY-PARSE-PLAN-TREES" class="id_link">#</a></dt><dd><p>
        Activer ceci force tous les arbres d'analyse et de plan à être passés
        au travers de <code class="function">copyObject()</code>, pour faciliter la
        découverte d'erreurs et d'omissions dans
        <code class="function">copyObject()</code>. La valeur par défaut est off.
       </p><p>
        Ce paramètre est seulement disponible quand
        <code class="symbol">DEBUG_NODE_TESTS_ENABLED</code> était défini lors de la
        compilation (ce qui arrive automatiquement lors de l'utilisation de
        l'option <code class="option">--enable-cassert</code> de
        <span class="application">configure</span>).
       </p></dd><dt id="GUC-DEBUG-DISCARD-CACHES"><span class="term"><code class="varname">debug_discard_caches</code> (<code class="type">integer</code>)
     <a id="id-1.6.6.20.3.5.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DEBUG-DISCARD-CACHES" class="id_link">#</a></dt><dd><p>
       Quand il est configuré à <code class="literal">1</code>, chaque entrée cache du
       catalogue système est invalidé dès la première opportunité, que ces
       entrées soient invalides ou pas. Le maintien en cache du catalogue
       système est de fait désactivé, le serveur sera donc plus lent. Des
       valeurs plus grandes permettent de faire tourner l'invalidation du
       cache de manière récursive, ce qui rendra le serveur encore plus lent.
       Ce paramètre n'est utile que pour tester la logique du cache
       elle-même. La valeur par défaut est <code class="literal">0</code> et permet
       d'avoir un comportement normal du cache du catalogue système.
      </p><p>
       Ce paramètre peut être très utile lorsqu'on essaye de reproduire un bug
       lié à des changements concurrents du catalogue système. Dans tous les
       autres cas, il est rarement utile. Lisez le code source de
       <code class="filename">inval.c</code> et
       <code class="filename">pg_config_manual.h</code> pour plus d'informations.
      </p><p>
       Ce paramètre est accepté quand <code class="symbol">CLOBBER_CACHE_ENABLED</code> a
       été défini lors de la compilation (ce qui se fait automatiquement
       lorsqu'on utilise l'outil <span class="application">configure</span> avec
       l'option <code class="option">--enable-cassert</code>). Sur un système de
       production, la valeur de ce paramètre sera toujours
       <code class="literal">0</code> et tenter de le changer ramènera une erreur.
      </p></dd><dt id="GUC-DEBUG-IO-DIRECT"><span class="term"><code class="varname">debug_io_direct</code> (<code class="type">string</code>)
     <a id="id-1.6.6.20.3.6.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DEBUG-IO-DIRECT" class="id_link">#</a></dt><dd><p>
        Demande au noyau de minimiser les effets de mise en cache pour les
        données des relations et des fichiers de transactions WAL utilisant
        <code class="literal">O_DIRECT</code> (pour la plupart des systèmes de type Unix),
        <code class="literal">F_NOCACHE</code> (macOS) ou
        <code class="literal">FILE_FLAG_NO_BUFFERING</code> (Windows).
       </p><p>
        Peut être défini comme une chaîne vide (valeur par défaut) pour
        désactiver l'utilisation d'entrées/sorties directes, ou une liste
        d'opérations séparées par des virgules qui doivent utiliser des
        entrées/sorties directes. Les options valides sont
        <code class="literal">data</code> pour les fichiers de données principaux,
        <code class="literal">wal</code> pour les fichiers de transactions, et
        <code class="literal">wal_init</code> pour les fichiers de transactions WAL lors
        de leur création initiale. Ce paramètre peut seulement être configuré
        au démarrage.
       </p><p>
        Certains systèmes d'exploitation et systèmes de fichiers ne prennent pas
        en charge les entrées/sorties directes.  Les paramètres autres que ceux
        par défaut peuvent être rejetés au démarrage ou provoquer des erreurs.
       </p><p>
        Actuellement, cette fonctionnalité réduit les performances et est
        destinée aux tests des développeurs uniquement.
       </p></dd><dt id="GUC-DEBUG-PARALLEL-QUERY"><span class="term"><code class="varname">debug_parallel_query</code> (<code class="type">enum</code>)
      <a id="id-1.6.6.20.3.7.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DEBUG-PARALLEL-QUERY" class="id_link">#</a></dt><dd><p>
       Permet la parallélisation des requêtes à des fins de test, même dans
       les cas où aucune amélioration de performance n'est attendue. Les
       valeurs autorisées de <code class="varname">force_parallel_mode</code> sont
       <code class="literal">off</code> (la parallélisation n'est utilisée que si elle
       doit être bénéfique), <code class="literal">on</code>(la parallélisation est
       forcée pour toutes les requêtes pour lesquelles elle est considérée
       comme sans risque) et <code class="literal">regress</code>
       (comme <code class="literal">on</code>, mais avec quelques différences indiquées
       ci-dessous).
      </p><p>
       Positionner ce paramètre à <code class="literal">on</code> va ajouter un nœud de
       type <code class="literal">Gather</code> au début de chaque plan d'exécution
       lorsque cela n'est pas risqué, de manière à ce que la requête tourne
       au sein d'un processus parallèle. Ainsi, même lorsqu'un processus
       parallèle n'est pas disponible ou lorsqu'il ne peut pas être utilisé,
       pour la création de sous-transactions par exemple, un processus
       parallèle est créé à moins que le planificateur ne repère une
       opération ne pouvant pas être parallélisée. Si des erreurs ou des
       comportements inattendus sont constatés alors que ce paramètre est
       configuré à <code class="literal">on</code>, certaines fonctions utilisées dans
       la requête devront être marquées comme <code class="literal">PARALLEL
       UNSAFE</code> (ou sinon <code class="literal">PARALLEL RESTRICTED</code>).
      </p><p>
       Positionner ce paramètre à <code class="literal">regress</code> permet de
       bénéficier de tous les effets de la valeur <code class="literal">on</code> tout
       en ajoutant des fonctionnalités ayant pour but d'améliorer les tests
       de non régression automatisés. Normalement, les messages d'un
       processus de parallélisation incluent une ligne de contexte indiquant
       qu'il s'agit d'un processus de parallélisation, mais le positionnement
       du paramètre à <code class="literal">regress</code> supprime cette ligne de
       telle manière que la sortie est la même que pour une exécution non
       parallélisée. De plus, les nœuds de type <code class="literal">Gather</code> qui
       sont ajoutés au plan d'exécution sont cachées dans l'affichage de
       <code class="literal">EXPLAIN</code> de manière à ce que l'affichage soit le
       même que si le paramètre était positionné à <code class="literal">off</code>.
      </p></dd><dt id="GUC-DEBUG-RAW-EXPRESSION-COVERAGE-TEST"><span class="term"><code class="varname">debug_raw_expression_coverage_test</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.8.1.3" class="indexterm"></a>
      </span> <a href="#GUC-DEBUG-RAW-EXPRESSION-COVERAGE-TEST" class="id_link">#</a></dt><dd><p>
        Activer ceci force l'exécution de
        <code class="function">raw_expression_tree_walker()</code> sur tous les arbres
        bruts d'analyse pour les requêtes DML. Cela facilite la récupération
        des erreurs et les omissions dans cette fonction. La valeur par défaut
        est off.
       </p><p>
        Ce paramètre est seulement disponible quand
        <code class="symbol">DEBUG_NODE_TESTS_ENABLED</code> était défini au moment de la
        compilation (ce qui arrive automatiquement lors de l'utilisation de
        l'option <code class="option">--enable-cassert</code> de
        <span class="application">configure</span>).
       </p></dd><dt id="GUC-DEBUG-WRITE-READ-PARSE-PLAN-TREES"><span class="term"><code class="varname">debug_write_read_parse_plan_trees</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.9.1.3" class="indexterm"></a>
      </span> <a href="#GUC-DEBUG-WRITE-READ-PARSE-PLAN-TREES" class="id_link">#</a></dt><dd><p>
        Activer ceci force l'analyse par
        <code class="filename">outfuncs.c</code>/<code class="filename">readfuncs.c</code> de tous
        les arbres d'analyse et de planification. Cela facilite la découverte
        des erreurs et omissions dans ces modules. La valeur par défaut est off.
       </p><p>
        Ce paramètre est seulement disponible quand
        <code class="symbol">DEBUG_NODE_TESTS_ENABLED</code> était défini au moment de la
        compilation (ce qui arrive automatiquement lors de l'utilisation de
        l'option <code class="option">--enable-cassert</code> de
        <span class="application">configure</span>.
       </p></dd><dt id="GUC-IGNORE-SYSTEM-INDEXES"><span class="term"><code class="varname">ignore_system_indexes</code> (<code class="type">boolean</code>)</span> <a href="#GUC-IGNORE-SYSTEM-INDEXES" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.10.2.1" class="indexterm"></a><p>
       Ignore les index système lors de la lecture des tables système (mais
       continue de les mettre à jour lors de modifications des tables).
       Cela s'avère utile lors de la récupération d'index système endommagés. Ce
       paramètre ne peut pas être modifié après le démarrage de la session.
      </p></dd><dt id="GUC-POST-AUTH-DELAY"><span class="term"><code class="varname">post_auth_delay</code> (<code class="type">integer</code>)</span> <a href="#GUC-POST-AUTH-DELAY" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.11.2.1" class="indexterm"></a><p>
       Durée d'attente, après l'étape d'authentification, lorsqu'un nouveau
       processus serveur est lancé. Ceci a pour but de donner l'opportunité aux
       développeurs d'attacher un débogueur au processus serveur. Si cette
       valeur est indiquée sans unité, elle est comprise pour un nombre de
       secondes. La valeur par défaut, 0, désactive ce délai. Ce paramètre ne
       peut pas être modifié après le démarrage de la session.
      </p></dd><dt id="GUC-PRE-AUTH-DELAY"><span class="term"><code class="varname">pre_auth_delay</code> (<code class="type">integer</code>)</span> <a href="#GUC-PRE-AUTH-DELAY" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.12.2.1" class="indexterm"></a><p>
       Durée d'attente, juste après la création d'un nouveau processus, avant
       le processus d'authentification. Ceci a pour but de donner une
       opportunité aux développeurs d'attacher un débogueur au processus
       serveur pour tracer les mauvais comportements pendant
       l'authentification. Si cette valeur est indiquée sans unité, elle est
       comprise pour un nombre de secondes. La valeur par défaut, 0, désactive
       ce délai. Ce paramètre ne peut être configuré que dans le fichier
       <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de
       commande.
      </p></dd><dt id="GUC-TRACE-NOTIFY"><span class="term"><code class="varname">trace_notify</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACE-NOTIFY" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.13.2.1" class="indexterm"></a><p>
       Produit un grand nombre de sorties de débogage pour les commandes
       <code class="command">LISTEN</code> et <code class="command">NOTIFY</code>.
       <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a> ou
       <a class="xref" href="runtime-config-logging.html#GUC-LOG-MIN-MESSAGES">log_min_messages</a> doivent être positionnées à
       <code class="literal">DEBUG1</code> ou plus bas pour envoyer cette sortie sur les
       traces client ou serveur, respectivement.
      </p></dd><dt id="GUC-TRACE-SORT"><span class="term"><code class="varname">trace_sort</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACE-SORT" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.14.2.1" class="indexterm"></a><p>
       Si ce paramètre est actif, des informations concernant l'utilisation
       des ressources lors des opérations de tri sont émises.
      </p></dd><dt id="GUC-TRACE-LOCKS"><span class="term"><code class="varname">trace_locks</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACE-LOCKS" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.15.2.1" class="indexterm"></a><p>
       Si activé, émet des informations à propos de l'utilisation des verrous.
       L'information fournie inclut le type d'opération de verrouillage,
       le type de verrou et l'identifiant unique de l'objet verrouillé ou
       déverrouillé. Sont aussi inclus les masques de bits pour les types de
       verrous déjà accordés pour cet objet, ainsi que pour les types de verrous
       attendus sur cet objet. Pour chaque type de verrou un décompte du nombre
       de verrous accordés et en attente est aussi retourné, ainsi que les totaux.
       Un exemple de sortie dans le journal applicatif est montré ici :
      </p><pre class="screen">
LOG:  LockAcquire: new: lock(0xb7acd844) id(24688,24696,0,0,0,1)
      grantMask(0) req(0,0,0,0,0,0,0)=0 grant(0,0,0,0,0,0,0)=0
      wait(0) type(AccessShareLock)
LOG:  GrantLock: lock(0xb7acd844) id(24688,24696,0,0,0,1)
      grantMask(2) req(1,0,0,0,0,0,0)=1 grant(1,0,0,0,0,0,0)=1
      wait(0) type(AccessShareLock)
LOG:  UnGrantLock: updated: lock(0xb7acd844) id(24688,24696,0,0,0,1)
      grantMask(0) req(0,0,0,0,0,0,0)=0 grant(0,0,0,0,0,0,0)=0
      wait(0) type(AccessShareLock)
LOG:  CleanUpLock: deleting: lock(0xb7acd844) id(24688,24696,0,0,0,1)
      grantMask(0) req(0,0,0,0,0,0,0)=0 grant(0,0,0,0,0,0,0)=0
      wait(0) type(INVALID)
      </pre><p>
       Les détails de la structure retournée peuvent être trouvés dans
       <code class="filename">src/include/storage/lock.h</code>.
      </p><p>
       Ce paramètre n'est disponible que si la macro <code class="symbol">LOCK_DEBUG</code>
       a été définie quand <span class="productname">PostgreSQL</span> a été
       compilé.
      </p></dd><dt id="GUC-TRACE-LWLOCKS"><span class="term"><code class="varname">trace_lwlocks</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACE-LWLOCKS" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.16.2.1" class="indexterm"></a><p>
       Si à on, génère des informations à propos de l'utilisation de verrous
       légers (lightweight lock). Les verrous légers servent principalement
       à fournir une exclusion mutuelle d'accès aux structures de données en
       mémoire partagée.
      </p><p>
       Ce paramètre n'est disponible que si la macro <code class="symbol">LOCK_DEBUG</code>
       a été définie quand <span class="productname">PostgreSQL</span> a été
       compilé.
      </p></dd><dt id="GUC-TRACE-USERLOCKS"><span class="term"><code class="varname">trace_userlocks</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRACE-USERLOCKS" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.17.2.1" class="indexterm"></a><p>
       Si activé, génère des informations à propos de l'utilisation de verrous
       utilisateurs. La sortie est la même que pour <code class="symbol">trace_locks</code>,
       mais restreinte aux verrous informatifs.
      </p></dd><dt id="GUC-TRACE-LOCK-OIDMIN"><span class="term"><code class="varname">trace_lock_oidmin</code> (<code class="type">integer</code>)</span> <a href="#GUC-TRACE-LOCK-OIDMIN" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.18.2.1" class="indexterm"></a><p>
       Si positionné, ne trace pas les verrouillages pour des tables en dessous
       de cet OID. (à utiliser pour ne pas avoir de sortie pour les tables
       systèmes)
      </p><p>
       Ce paramètre n'est disponible que si la macro <code class="symbol">LOCK_DEBUG</code>
       a été définie quand <span class="productname">PostgreSQL</span> a été
       compilé.
      </p></dd><dt id="GUC-TRACE-LOCK-TABLE"><span class="term"><code class="varname">trace_lock_table</code> (<code class="type">integer</code>)</span> <a href="#GUC-TRACE-LOCK-TABLE" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.19.2.1" class="indexterm"></a><p>
       Tracer les verrouillages sur cette table de façon inconditionnelle.
      </p><p>
       Ce paramètre n'est disponible que si la macro <code class="symbol">LOCK_DEBUG</code>
       a été définie quand <span class="productname">PostgreSQL</span> a été
       compilé.
      </p></dd><dt id="GUC-DEBUG-DEADLOCKS"><span class="term"><code class="varname">debug_deadlocks</code> (<code class="type">boolean</code>)</span> <a href="#GUC-DEBUG-DEADLOCKS" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.20.2.1" class="indexterm"></a><p>
       Si positionné, génère des informations à propos de tous les verrous en cours
       quand l'expiration de temps d'attente d'un verrou mortel se produit.
      </p><p>
       Ce paramètre n'est disponible que si la macro <code class="symbol">LOCK_DEBUG</code>
       a été définie quand <span class="productname">PostgreSQL</span> a été
       compilé.
      </p></dd><dt id="GUC-LOG-BTREE-BUILD-STATS"><span class="term"><code class="varname">log_btree_build_stats</code> (<code class="type">boolean</code>)</span> <a href="#GUC-LOG-BTREE-BUILD-STATS" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.21.2.1" class="indexterm"></a><p>
       Si positionné, trace des statistiques d'utilisation de ressource système
       (mémoire et processeur) sur différentes opérations B-tree.
      </p><p>
       Ce paramètre n'est disponible que si la macro <code class="symbol">BTREE_BUILD_STATS</code>
       a été définie quand <span class="productname">PostgreSQL</span> a été
       compilé.
      </p></dd><dt id="GUC-WAL-CONSISTENCY-CHECKING"><span class="term"><code class="varname">wal_consistency_checking</code> (<code class="type">string</code>)
      <a id="id-1.6.6.20.3.22.1.3" class="indexterm"></a>
     </span> <a href="#GUC-WAL-CONSISTENCY-CHECKING" class="id_link">#</a></dt><dd><p>
       Ce paramètre est destiné à être utilisé pour vérifier la présence de
       bugs dans les routines d'application de WAL.  Une fois activé, des images
       de l'intégralité des pages sont ajoutées aux enregistrements.  Si
       l'enregistrement est ensuite rejoué, le système appliquera d'abord chaque
       enregistrement et testera ensuite si les tampons modifiés par
       l'enregistrement correspond aux images stockées.  Dans certains cas
       (comme les hint bits), des variations mineures sont acceptables, et
       seront ignorées.  Toute différence inattendue provoquera une erreur
       fatale, ce qui arrêtera la restauration.
      </p><p>
       La valeur par défaut pour ce paramètre est une chaîne vide, ce qui désactive la fonctionnalité.
       Le paramètre peut être positionné à <code class="literal">all</code> pour vérifier tous les enregistrements,
       ou une liste séparée par des virgules de gestionnaires de sources afin de
       vérifier uniquement les enregistrements en fonction de ces gestionnaires
       de ressource.  Actuellement, les gestionnaires de ressource supportés
       sont <code class="literal">heap</code>, <code class="literal">heap2</code>,
       <code class="literal">btree</code>, <code class="literal">hash</code>,
       <code class="literal">gin</code>, <code class="literal">gist</code>,
       <code class="literal">sequence</code>, <code class="literal">spgist</code>,
       <code class="literal">brin</code>, et <code class="literal">generic</code>. Les extensions
       peuvent définir des gestionnaires de ressources supplémentaires. Seuls les
       superutilisateurs et les utilisateurs disposant des droits <code class="literal">SET</code>
       adéquats peuvent modifier ce paramètre.
      </p></dd><dt id="GUC-WAL-DEBUG"><span class="term"><code class="varname">wal_debug</code> (<code class="type">boolean</code>)</span> <a href="#GUC-WAL-DEBUG" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.23.2.1" class="indexterm"></a><p>
       Si ce paramètre est positionné à <code class="literal">on</code>, une sortie
       de débogage relative aux WAL est émise.
       Ce paramètre n'est disponible que si la macro <code class="symbol">WAL_DEBUG</code>
       a été définie au moment de la compilation de <span class="productname">PostgreSQL</span>.
      </p></dd><dt id="GUC-IGNORE-CHECKSUM-FAILURE"><span class="term"><code class="varname">ignore_checksum_failure</code> (<code class="type">boolean</code>)</span> <a href="#GUC-IGNORE-CHECKSUM-FAILURE" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.24.2.1" class="indexterm"></a><p>
       Ne fonctionne que si <a class="link" href="checksums.html" title="28.2. Sommes de contrôle pour les données">sommes de contrôle sur
       les fichiers de données</a> sont activées.
      </p><p>
       La détection d'un échec des sommes de vérification lors d'une lecture
       cause habituellement la levée d'une erreur par
       <span class="productname">PostgreSQL</span>, ce qui annule la transaction en
       cours. Activer <code class="varname">ignore_checksum_failure</code> fait que le
       système ignore l'échec (mais rapporte toujours un message d'avertissement)
       et continue le traitement. Ce comportement pourrait être la
       <span class="emphasis"><em>cause d'arrêts brutaux, de propagation ou de dissimulation de
        corruption, ou d'autres problèmes sérieux</em></span>. Néanmoins, il peut
       vous permettre de dépasser l'erreur et de récupérer les lignes endommagées
       qui pourraient toujours être présentes dans la table si l'en-tête du bloc
       est sain. Si l'en-tête est corrompu, une erreur sera rapportée même si cette
       option est activée. La configuration par défaut est <code class="literal">off</code>,
       et elle ne peut être modifiée que par un superutilisateur et par les utilisateurs
       disposant des droits <code class="literal">SET</code> adéquats.
      </p></dd><dt id="GUC-ZERO-DAMAGED-PAGES"><span class="term"><code class="varname">zero_damaged_pages</code> (<code class="type">boolean</code>)</span> <a href="#GUC-ZERO-DAMAGED-PAGES" class="id_link">#</a></dt><dd><a id="id-1.6.6.20.3.25.2.1" class="indexterm"></a><p>
       La détection d'en-tête de page endommagé cause normalement le
       renvoi d'une erreur par <span class="productname">PostgreSQL</span>,
       annulant du même coup la transaction en cours. Activer
       <code class="varname">zero_damaged_pages</code> fait que le système
       renvoie un message d'avertissement, efface la page endommagée en
       mémoire et continue son traitement. Ce comportement
       <span class="emphasis"><em>détruit des données</em></span>, très exactement toutes
       les lignes comprises dans la page endommagée. Néanmoins, il vous
       permet de passer l'erreur et de récupérer les lignes des pages
       non endommagées qui pourraient être présentes dans la table.
       C'est intéressant pour récupérer des données si une corruption
       est survenue à cause d'une erreur logicielle ou matérielle. Vous
       ne devriez pas activer cette option sauf si vous avez perdu tout
       espoir de récupérer les données des pages endommagées d'une table.
       L'effacement des pages n'est pas vidé sur disque donc il est
       recommandé de recréer la table ou l'index avant de désactiver
       de nouveau ce paramètre. La configuration par défaut est
       <code class="literal">off</code>, et peut seulement être modifiée par un
       superutilisateur ou par un utilisateur disposant des droits
       <code class="literal">SET</code> adéquats.
      </p></dd><dt id="GUC-IGNORE-INVALID-PAGES"><span class="term"><code class="varname">ignore_invalid_pages</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.26.1.3" class="indexterm"></a>
     </span> <a href="#GUC-IGNORE-INVALID-PAGES" class="id_link">#</a></dt><dd><p>
       Si configuré à <code class="literal">off</code> (la valeur par défaut), la
       détection d'enregistrements de journaux de transactions ayant des
       références à des pages invalides lors de la restauration fait que
       <span class="productname">PostgreSQL</span> lève une erreur de niveau PANIC,
       annulant la restauration. Configurer
       <code class="varname">ignore_invalid_pages</code> à <code class="literal">on</code> fait que
       le système ignore les références invalides de page dans les
       enregistrements des journaux de transactions (tout en renvoyant malgré
       tout un message d'avertissement) et continue la restauration. Ce
       comportement peut <span class="emphasis"><em>causer des crashs, des pertes de données,
        propager ou cacher la corruption, ainsi que différents autres problèmes
        sérieux</em></span>. Néanmoins, il peut vous permettre de passer l'erreur
       de niveau PANIC pour finir la restauration, et permettre ainsi au
       serveur de démarrer. Ce paramètre peut seulement être configuré au
       démarrage du serveur. Il a seulement un effet lors de la restauration et
       dans le mode standby.
      </p></dd><dt id="GUC-JIT-DEBUGGING-SUPPORT"><span class="term"><code class="varname">jit_debugging_support</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.27.1.3" class="indexterm"></a>
     </span> <a href="#GUC-JIT-DEBUGGING-SUPPORT" class="id_link">#</a></dt><dd><p>
       Si LLVM en est capable, enregistre les fonctions générées auprès de
       <span class="productname">GDB</span>. Cela facilite le débogage.
       Le paramétrage par défaut est <code class="literal">off</code>.
       Seuls les superutilisateurs peuvent modifier ce paramètre au lancement
       d'une session, et il ne peut jamais être modifié à l'intérieur d'une
       session.
      </p></dd><dt id="GUC-JIT-DUMP-BITCODE"><span class="term"><code class="varname">jit_dump_bitcode</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.28.1.3" class="indexterm"></a>
     </span> <a href="#GUC-JIT-DUMP-BITCODE" class="id_link">#</a></dt><dd><p>
       Écrit l'IR (<span class="foreignphrase"><em class="foreignphrase">intermediate representation</em></span>)
       de <span class="productname">LLVM</span> dans le système de fichiers, dans
       <a class="xref" href="runtime-config-file-locations.html#GUC-DATA-DIRECTORY">data_directory</a>. Ce n'est utile que pour travailler
       sur le fonctionnement interne de l'implémentation JIT.
       Le défaut est <code class="literal">off</code>.
       Seuls les superutilisateurs et les utilisateurs disposant des droits
       <code class="literal">SET</code> adéquats peuvent modifier ce paramètre.
      </p></dd><dt id="GUC-JIT-EXPRESSIONS"><span class="term"><code class="varname">jit_expressions</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.29.1.3" class="indexterm"></a>
     </span> <a href="#GUC-JIT-EXPRESSIONS" class="id_link">#</a></dt><dd><p>
       Détermine si les expressions sont compilées par JIT quand la
       compilation JIT est activée (voir <a class="xref" href="jit-decision.html" title="30.2. Quand utiliser le JIT ?">Section 30.2</a>). La
       valeur par défaut est <code class="literal">on</code>.
      </p></dd><dt id="GUC-JIT-PROFILING-SUPPORT"><span class="term"><code class="varname">jit_profiling_support</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.30.1.3" class="indexterm"></a>
     </span> <a href="#GUC-JIT-PROFILING-SUPPORT" class="id_link">#</a></dt><dd><p>
       Si LLVM le peut, pour que <span class="productname">perf</span> puisse
       profiler les fonctions générées par le JIT, écrit les données
       nécessaires dans des fichiers dans <code class="filename">~/.debug/jit/
       </code> ; l'utilisateur est responsable du nettoyage en temps
       voulu. Le paramétrage par défaut est <code class="literal">off</code>.
       Seuls les superutilisateurs peuvent modifier ce paramètre au lancement
       d'une session, et il ne peut jamais être modifié à l'intérieur d'une
       session.
      </p></dd><dt id="GUC-JIT-TUPLE-DEFORMING"><span class="term"><code class="varname">jit_tuple_deforming</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.20.3.31.1.3" class="indexterm"></a>
     </span> <a href="#GUC-JIT-TUPLE-DEFORMING" class="id_link">#</a></dt><dd><p>
       Détermine si le décodage d'enregistrement est compilé par le JIT,
       quand la compilation JIT est activée (voir <a class="xref" href="jit-decision.html" title="30.2. Quand utiliser le JIT ?">Section 30.2</a>). Le défaut est <code class="literal">on</code>.
      </p></dd><dt id="GUC-REMOVE-TEMP-FILES-AFTER-CRASH"><span class="term"><code class="varname">remove_temp_files_after_crash</code> (<code class="type">boolean</code>)
     <a id="id-1.6.6.20.3.32.1.3" class="indexterm"></a>
     </span> <a href="#GUC-REMOVE-TEMP-FILES-AFTER-CRASH" class="id_link">#</a></dt><dd><p>
       Quand initialisé à <code class="literal">on</code>, qui est la valeur par défaut,
       <span class="productname">PostgreSQL</span> va supprimer automatiquement les
       fichiers temporaires après un crash. Si désactivé, les fichiers vont
       rester et peuvent être utilisés pour le débogage, par exemple. De
       nombreux crashs peuvent mener cependant à l'accumulation de fichiers
       inutiles.
      </p></dd><dt id="GUC-SEND-ABORT-FOR-CRASH"><span class="term"><code class="varname">send_abort_for_crash</code> (<code class="type">boolean</code>)
     <a id="id-1.6.6.20.3.33.1.3" class="indexterm"></a>
     </span> <a href="#GUC-SEND-ABORT-FOR-CRASH" class="id_link">#</a></dt><dd><p>
       Par défaut, après un crash d'un backend, le postmaster terminera
       tous les processus enfants restant en leur envoyant un signal
       <span class="systemitem">SIGQUIT</span>, ce qui leur permettra de sortir plus ou
       moins gracieusement. Quand
       cette option est définie sur <code class="literal">on</code>,
       <span class="systemitem">SIGABRT</span> est envoyé à la place. Cela entraîne
       normalement la production d'un fichier de vidage mémoire pour chacun
       de ses enfants processus.
       Cela peut être pratique pour étudier les états d'autres processus
       après un accident. Cela peut également consommer beaucoup d'espace disque en cas
       de plantages répétés, n'activez cette option que sur des systèmes que
       vous surveillez attentivement.
       Attention, aucun support n'existe pour nettoyer les fichiers
       automatiquement.
       Ce paramètre ne peut être défini que dans
       le fichier <code class="filename">postgresql.conf</code> ou sur la ligne de
       commande du serveur.
      </p></dd><dt id="GUC-SEND-ABORT-FOR-KILL"><span class="term"><code class="varname">send_abort_for_kill</code> (<code class="type">boolean</code>)
     <a id="id-1.6.6.20.3.34.1.3" class="indexterm"></a>
     </span> <a href="#GUC-SEND-ABORT-FOR-KILL" class="id_link">#</a></dt><dd><p>
       Par défaut, après avoir tenté d'arrêter un processus enfant avec
       <span class="systemitem">SIGQUIT</span>, le postmaster attendra cinq
       secondes puis enverra <span class="systemitem">SIGKILL</span> pour forcer la
       terminaison immédiate. Lorsque cette option est définie
       à <code class="literal">on</code>, <span class="systemitem">SIGABRT</span> est envoyé
       au lieu de <span class="systemitem">SIGKILL</span>. Cela entraîne
       normalement la production d'un fichier de vidage mémoire pour chacun
       de ses enfants processus.
       Cela peut être pratique pour étudier les états d'autres processus
       après un accident. Cela peut également consommer beaucoup d'espace disque en cas
       de plantages répétés, n'activez cette option que sur des systèmes que
       vous surveillez attentivement.
       Attention, aucun support n'existe pour nettoyer les fichiers
       automatiquement.
       Ce paramètre ne peut être défini que dans
       le fichier <code class="filename">postgresql.conf</code> ou sur la ligne de
       commande du serveur.
      </p></dd><dt id="GUC-DEBUG-LOGICAL-REPLICATION-STREAMING"><span class="term"><code class="varname">debug_logical_replication_streaming</code> (<code class="type">enum</code>)
     <a id="id-1.6.6.20.3.35.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DEBUG-LOGICAL-REPLICATION-STREAMING" class="id_link">#</a></dt><dd><p>
      Les valeurs autorisées sont <code class="literal">buffered</code> et
       <code class="literal">immediate</code>. La valeur par défaut est <code class="literal">buffered</code>.
       Ce paramètre est destiné à être utilisé pour tester le décodage logique et
       la réplication de larges transactions. L'effet de
       <code class="varname">debug_logical_replication_streaming</code> est différent pour un
       publieur et un abonné :
      </p><p>
       Du côté du publieur, <code class="varname">debug_logical_replication_streaming</code>
       permet de diffuser ou de sérialiser les modifications immédiatement lors du décodage logique.
       Lorsqu'il est défini sur <code class="literal">immediate</code>, il diffuse chaque
       modification si l'option
       <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-STREAMING"><code class="literal">streaming</code></a>
       de <a class="link" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><code class="command">CREATE SUBSCRIPTION</code></a>
       est activée, sinon, il sérialisera chaque modification. Lorsqu'il est réglé sur
       <code class="literal">buffered</code>, le décodage ou la sérialisation
       sera faite lorsque <code class="varname">logical_decoding_work_mem</code> est atteint.
      </p><p>
       Côté abonné, si l'option <code class="literal">streaming</code> est définie sur
       <code class="literal">parallel</code>, <code class="varname">debug_logical_replication_streaming</code>
       peut être utilisé pour demander au worker maître d'envoyer les modifications
       dans les files d'attente de la mémoire partagée ou de sérialiser toutes
       les modifications apportées dans un fichier. Lorsqu'il est réglé sur
       <code class="literal">buffered</code>, le worker maître envoie les
       modifications aux workers parallèles via une file d'attente de la mémoire
       partagée.
       Lorsqu'il est réglé sur <code class="literal">immediate</code>, le worker maître sérialise
       toutes les modifications
       apportées aux fichiers et informe les workers parallèles de les lire et de les
       appliquer à la fin de la transaction.
      </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config-custom.html" title="19.16. Options personnalisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.16. Options personnalisées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/runtime-config-developer.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-short.html" title="19.18. Options courtes">19.18. Options courtes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/runtime-config-developer.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
