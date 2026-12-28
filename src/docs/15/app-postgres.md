---
title: "postgres"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">postgres</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-postgres.html">18</a> / <a href="../17/app-postgres.html">17</a> / <a href="../16/app-postgres.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgwaldump.html" title="pg_waldump"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_waldump</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/app-postgres.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-postmaster.html" title="postmaster">postmaster <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-POSTGRES"></a><div class="titlepage"></div><a id="id-1.9.5.14.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">postgres</span></span>

<div class="pgContent"><p>postgres — Serveur de bases de données <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.14.4.1"><code class="command">postgres</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="id-1.9.5.14.5" }

<div class="pgContent"><p>
   <code class="command">postgres</code> est le serveur de bases de données
   <span class="productname">PostgreSQL</span>. Pour qu'une application cliente puisse
   accéder à une base de données, elle se connecte (soit via le réseau soit
   localement) à un processus <code class="command">postgres</code> en cours d'exécution.
   L'instance <code class="command">postgres</code> démarre ensuite un processus serveur
   séparé pour gérer la connexion.
  </p><p>
   Une instance <code class="command">postgres</code> gère toujours les données d'un
   seul cluster. Un cluster est un ensemble de bases de données stocké à un même
   emplacement dans le système de fichiers (le <span class="quote">« <span class="quote">répertoire des
    données</span> »</span>).
   Plus d'un processus <code class="command">postgres</code> peut être en cours
   d'exécution sur un système à un moment donné, s'ils utilisent des répertoires
   différents et des ports de communication différents (voir ci-dessous). Quand
   <code class="command">postgres</code> se lance, il a besoin de connaître l'emplacement
   du répertoire des données. Cet emplacement doit être indiquée par l'option
   <code class="option">-D</code> ou par la variable d'environnement <code class="envar">PGDATA</code> ;
   il n'y a pas de valeur par défaut. Typiquement, <code class="option">-D</code> ou
   <code class="envar">PGDATA</code> pointe directement vers le répertoire des données créé
   par <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a>. D'autres dispositions de fichiers
   possibles sont discutés dans <a class="xref" href="runtime-config-file-locations.html" title="20.2. Emplacement des fichiers">Section 20.2</a>.
   Un répertoire de données est créé avec <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a>.
  </p><p>
   Par défaut, <code class="command">postgres</code> s'exécute en avant-plan et affiche
   ses messages dans le flux standard des erreurs. En pratique,
   <code class="command">postgres</code> devrait être exécuté en tant que processus en
   arrière-plan, par exemple au lancement.
  </p><p>
   La commande <code class="command">postgres</code> peut aussi être appelé en mode
   mono-utilisateur. L'utilisation principal de ce mode est lors du
   <span class="quote">« <span class="quote">bootstrap</span> »</span> utilisé par <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a>.
   Quelque fois, il est utilisé pour du débogage et de la récupération suite à
   un problème (mais noter qu'exécuter un serveur en mode mono-utilisateur
   n'est pas vraiment convenable pour déboguer le serveur car aucune
   communication inter-processus réaliste et aucun verrouillage n'interviennent.)
   Quand il est appelé en mode interactif à partir du shell,
   l'utilisateur peut saisir des requêtes et le résultat sera affiché à l'écran
   mais dans une forme qui est plus utile aux développeurs qu'aux utilisateurs.
   Dans le mode mono-utilisateur, la session ouverte par l'utilisateur sera
   configurée avec l'utilisateur d'identifiant 1 et les droits
   implicites du superutilisateur lui sont donnés. Cet utilisateur n'a pas besoin
   d'exister, donc le mode mono-utilisateur peut être utilisé pour récupérer
   manuellement après certains types de dommages accidentels dans les catalogues
   systèmes.
  </p></div>

## Options { id="APP-POSTGRES-OPTIONS" }

<div class="pgContent"><p>
   <code class="command">postgres</code> accepte les arguments suivants en ligne de
   commande. Pour une discussion détaillée des options, consultez <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a>. Vous pouvez éviter de saisir la plupart
   de ces options en les initialisant dans le fichier de configuration.
   Certaines options (sûres) peuvent aussi être configurées à partir du
   client en cours de connexion d'une façon dépendante de l'application,
   configuration qui ne sera appliquée qu'à cette session. Par exemple
   si la variable d'environnement <code class="envar">PGOPTIONS</code> est
   configurée, alors les clients basés sur <span class="application">libpq</span>
   passeront cette chaîne au serveur qui les interprétera comme les options
   en ligne de commande de <code class="command">postgres</code>.
  </p></div>

### Général { id="id-1.9.5.14.6.3" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-B <em class="replaceable"><code>ntampons</code></em></code></span></dt><dd><p>
       Configure le nombre de tampons partagés utilisés par les processus
       serveur. La valeur par défaut de ce paramètre est choisi automatiquement
       par <span class="application">initdb</span>. Indiquer cette option est
       équivalent à configurer le paramètre <a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a>.
      </p></dd><dt><span class="term"><code class="option">-c <em class="replaceable"><code>nom</code></em>=<em class="replaceable"><code>valeur</code></em></code></span></dt><dd><p>
       Configure un parammètre d'exécution nommé. Les paramètres de configuration
       supportés par <span class="productname">PostgreSQL</span> sont décrits dans
       <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a>. La plupart des autres options en ligne
       de commande sont en fait des formes courtes d'une affectation de
       paramètres. <code class="option">-c</code> peut apparaître plusieurs fois pour
       configurer différents paramètres.
      </p></dd><dt><span class="term"><code class="option">-C <em class="replaceable"><code>nom</code></em></code></span></dt><dd><p>
       Affiche la valeur d'un paramètre d'exécution nommé, ouis quitte.
       (Voir l'option <code class="option">-c</code> ci-dessus pour les détails.) Cela
       renvoie les
       valeurs du <code class="filename">postgresql.conf</code>, modifiées par tout
       paramètre fourni lors de cet appel. Cela ne reflète pas les paramètres
       fournis lors de la création de l'instance.
      </p><p>
       Ceci peut être utilisé sur un serveur en cours d'exécutio pour la plupart des paramètres.
       Néanmoins, le serveur doit être arrêté pour certains paramètres calculés à l'exécution
       (par exemple <a class="xref" href="runtime-config-preset.html#GUC-SHARED-MEMORY-SIZE">shared_memory_size</a>,
       <a class="xref" href="runtime-config-preset.html#GUC-SHARED-MEMORY-SIZE-IN-HUGE-PAGES">shared_memory_size_in_huge_pages</a> et
       <a class="xref" href="runtime-config-preset.html#GUC-WAL-SEGMENT-SIZE">wal_segment_size</a>).
      </p><p>
       Cette option a pour but de permettre aux autres programmes d'interagir
       avec un outil comme <a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a> pour récupérer des
       valeurs de configuration. Les applications utilisateurs devraient
       plutôt utiliser la commande <a class="link" href="sql-show.html" title="SHOW"><code class="command">SHOW</code></a> ou la vue
       <code class="structname">pg_settings</code>.
      </p></dd><dt><span class="term"><code class="option">-d <em class="replaceable"><code>niveau-débogage</code></em></code></span></dt><dd><p>
       Configure le niveau de débogage. Plus haute est sa valeur, plus importante
       seront les traces écrites dans les journaux. Les valeurs vont de 1 à 5.
       Il est aussi possible de passer <code class="literal">-d 0</code> pour une session
       spécifique qui empêchera le niveau des traces serveur du processus
       <code class="command">postgres</code> parent d'être propagé jusqu'à cette session.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>repdonnées</code></em></code></span></dt><dd><p>
       Indique le répertoire des fichier(s) de configuration. Voir <a class="xref" href="runtime-config-file-locations.html" title="20.2. Emplacement des fichiers">Section 20.2</a> pour les détails.
      </p></dd><dt><span class="term"><code class="option">-e</code></span></dt><dd><p>
       Configure le style de date par défaut à <span class="quote">« <span class="quote">European</span> »</span>,
       c'est-à-dire l'ordre <code class="literal">DMY</code> pour les champs en entrée.
       Ceci cause aussi l'affichage de la date avant le mois dans certains
       formats de sortie de date. Voir <a class="xref" href="datatype-datetime.html" title="8.5. Types date/heure">Section 8.5</a> pour
       plus d'informations.
      </p></dd><dt><span class="term"><code class="option">-F</code></span></dt><dd><p>
       Désactive les appels <code class="function">fsync</code> pour améliorer les
       performances au risque de corrompre des données dans l'idée d'un
       arrêt brutal du système. Spécifier cette option est équivalent à
       désactiver le paramètre de configuration <a class="xref" href="runtime-config-wal.html#GUC-FSYNC">fsync</a>. Lisez la documentation détaillée avant d'utiliser
       ceci !
      </p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Indique le nom d'hôte ou l'adresse IP sur lequel
       <code class="command">postgres</code> attend les connexions TCP/IP d'applications
       clientes. La valeur peut aussi être une liste d'adresses séparées par
       des virgules ou <code class="literal">*</code> pour indiquer l'attente sur toutes
       les interfaces disponibles. Une valeur vide indique qu'il n'attend
       sur aucune adresse IP, auquel cas seuls les sockets de domaine Unix
       peuvent être utilisés pour se connecter au serveur.
       Par défaut, attend les connexions seulement
       sur <span class="systemitem">localhost</span>. Spécifier
       cette option est équivalent à la configurer dans le paramètre <a class="xref" href="runtime-config-connection.html#GUC-LISTEN-ADDRESSES">listen_addresses</a>.
      </p></dd><dt><span class="term"><code class="option">-i</code></span></dt><dd><p>
       Autorise les clients distants à se connecter via TCP/IP (domaine
       Internet). Sans cette option, seules les connexions locales sont
       autorisées. Cette option est équivalent à la configuration du
       paramètre <code class="varname">listen_addresses</code> à <code class="literal">*</code>
       dans <code class="filename">postgresql.conf</code> ou via <code class="option">-h</code>.
      </p><p>
       Cette option est obsolète car il ne permet plus l'accès à toutes les
       fonctionnalités de <a class="xref" href="runtime-config-connection.html#GUC-LISTEN-ADDRESSES">listen_addresses</a>. Il est
       généralement mieux de configurer directement
       <code class="varname">listen_addresses</code>.
      </p></dd><dt><span class="term"><code class="option">-k <em class="replaceable"><code>directory</code></em></code></span></dt><dd><p>
       Indique le répertoire de la socket de domaine Unix sur laquelle
       <code class="command">postgres</code> est en attente des connexions des
       applications clients. Ce paramètre peut aussi contenir une liste
       de répertoires séparés par des virgules. Une valeur vide précise
       que le serveur ne doit pas écouter à des sockets de domaine Unix,
       auquel cas seul les sockets TCP/IP pourront être utilisés pour se
       connecter. La valeur par défaut est habituellement
       <code class="filename">/tmp</code>, mais cela peut être changé au moment de
       la compilation. Spécifier cette option est équivalent à configurer
       le paramètre <a class="xref" href="runtime-config-connection.html#GUC-UNIX-SOCKET-DIRECTORIES">unix_socket_directories</a>.
      </p></dd><dt><span class="term"><code class="option">-l</code></span></dt><dd><p>
       Active les connexions sécurisées utilisant <acronym class="acronym">SSL</acronym>.
       <span class="productname">PostgreSQL</span> doit avoir été compilé avec
       <acronym class="acronym">SSL</acronym> pour que cette option soit disponible.
       Pour plus d'informations sur <acronym class="acronym">SSL</acronym>, référez-vous à
       <a class="xref" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL">Section 19.9</a>.
      </p></dd><dt><span class="term"><code class="option">-N <em class="replaceable"><code>max-connections</code></em></code></span></dt><dd><p>
       Initialise le nombre maximum de connexions clientes que le serveur
       acceptera. La valeur par défaut de ce paramètre est choisi
       automatiquement par <span class="application">initdb</span>. Indiquer
       cette option est équivalent à configurer le paramètre
       <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a>.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Indique le port TCP/IP ou l'extension du fichier socket de domaine Unix
       sur lequel <code class="command">postgres</code> attend les connexions des
       applications clientes. Par défaut, la valeur de la variable
       d'environnement <code class="envar">PGPORT</code> environment ou, si cette variable
       n'est pas configurer, la valeur connue à la compilation (habituellement
       5432). Si vous indiquez un port autre que celui par défaut, alors toutes
       les applications clientes doivent indiquer le même numéro de port soit
       dans les options en ligne de commande soit avec <code class="envar">PGPORT</code>.
      </p></dd><dt><span class="term"><code class="option">-s</code></span></dt><dd><p>
       Affiche une information de temps et d'autres statistiques à la fin de
       chaque commande. Ceci est utile pour créer des rapports de performance
       ou pour configurer finement le nombre de tampons.
      </p></dd><dt><span class="term"><code class="option">-S</code> <em class="replaceable"><code>work-mem</code></em></span></dt><dd><p>
       Indique la quantité de mémoire à utiliser par les tris internes et par
       les hachages avant d'utiliser des fichiers disque temporaires. Voir la
       description du paramètre <code class="varname">work_mem</code> dans <a class="xref" href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-MEMORY" title="20.4.1. Mémoire">Section 20.4.1</a>.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">postgres</span>, puis quitte.
      </p></dd><dt><span class="term"><code class="option">--<em class="replaceable"><code>nom</code></em>=<em class="replaceable"><code>valeur</code></em></code></span></dt><dd><p>
       Configure un paramètre à l'exécution ; c'est une version courte de
       <code class="option">-c</code>.
      </p></dd><dt><span class="term"><code class="option">--describe-config</code></span></dt><dd><p>
       Cette option affiche les variables de configuration internes du serveur,
       leurs descriptions et leurs valeurs par défaut dans un format
       <code class="command">COPY</code> délimité par des tabulations. Elle est conçue
       principalement pour les outils d'administration.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide des arguments en ligne de commande sur
       <span class="application">postgres</span>, puis quitte.
      </p></dd></dl></div></div>

### Options semi\-internes { id="id-1.9.5.14.6.4" }

<div class="pgContent"><p>
    Les options décrites ici sont utilisées principalement dans un but
    de débogage et pouvant quelque fois aider à la récupération de bases de
    données très endommagées/ Il n'y a aucune raison pour les utiliser dans
    la configuration d'un système en production. Elles sont listées ici à
    l'intention des développeurs <span class="productname">PostgreSQL</span>. De
    plus, une de ces options pourrait disparaître ou changer dans le futur
    sans avertissement.
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-f</code> <code class="literal">{ s | i | o | b | t | n | m | h }</code></span></dt><dd><p>
       Interdit l'utilisation de parcours et de méthode de jointure
       particulières. <code class="literal">s</code> et <code class="literal">i</code>
       désactivent respectivement les parcours séquentiels et d'index,
       <code class="literal">o</code>, <code class="literal">b</code> et <code class="literal">t</code>
       désactivent respectivement les parcours d'index seul, les parcours
       d'index bitmap et les parcours de TID alors que <code class="literal">n</code>,
       <code class="literal">m</code> et <code class="literal">h</code> désactivent respectivement
       les jointures de boucles imbriquées, jointures de fusion et de hachage.
      </p><p>
       Ni les parcours séquentiels ni les jointures de boucles imbriquées ne
       peuvent être désactivés complètement ; les options
       <code class="literal">-fs</code> et <code class="literal">-fn</code> ne font que décourager
       l'optimiseur d'utiliser ce type de plans.
      </p></dd><dt><span class="term"><code class="option">-n</code></span></dt><dd><p>
       Cette option est présente pour les problèmes de débogage du genre
       mort brutal d'un processus serveur. La stratégie habituelle dans cette
       situation est de notifier tous les autres processus serveur qu'ils
       doivent se terminer, puis réinitialiser la mémoire partagée et les
       sémaphores. Tout ceci parce qu'un processus serveur errant peut avoir
       corrompu certains états partagés avant de terminer. Cette option
       spécifie seulement que <code class="command">postgres</code> ne réinitialisera
       pas les structures de données partagées. Un développeur système avec
       quelques connaissances peut utiliser un débogueur pour examiner l'état
       de la mémoire partagée et des sémaphores.
      </p></dd><dt><span class="term"><code class="option">-O</code></span></dt><dd><p>
       Autorise la modification de la structure des tables système. C'est
       utilisé par <code class="command">initdb</code>.
      </p></dd><dt><span class="term"><code class="option">-P</code></span></dt><dd><p>
       Ignore les index système lors de la lecture des tables système (mais
       les met à jour lors de la modification des tables). Ceci est utile
       lors de la récupération d'index système endommagés.
      </p></dd><dt><span class="term"><code class="option">-t</code> <code class="literal">pa[rser] | pl[anner] | e[xecutor]</code></span></dt><dd><p>
       Affiche les statistiques en temps pour chaque requête en relation avec
       un des modules majeurs du système. Cette option ne peut pas être utilisée
       avec l'option <code class="option">-s</code>.
      </p></dd><dt><span class="term"><code class="option">-T</code></span></dt><dd><p>
       Cette option est présente pour les problèmes de débogage du genre
       mort brutal d'un processus serveur. La stratégie habituelle dans cette
       situation est de notifier tous les autres processus serveur qu'ils
       doivent se terminer, puis réinitialiser la mémoire partagée et les
       sémaphores. Tout ceci parce qu'un processus serveur errant peut avoir
       corrompu certains états partagés avant de terminer. Cette option
       spécifie seulement que <code class="command">postgres</code> arrêtera tous les
       autres processus serveur en leur envoyant le signal
       <code class="literal">SIGSTOP</code> mais ne les arrêtera pas. Ceci permet aux
       développeurs système de récupérer manuellement des <span class="quote">« <span class="quote">core dumps</span> »</span>
       de tous les processus serveur.
      </p></dd><dt><span class="term"><code class="option">-v</code> <em class="replaceable"><code>protocole</code></em></span></dt><dd><p>
       Indique le numéro de version utilisé par le protocole interface/moteur
       pour une session particulière. Cette option est uniquement utilisée en
       interne.
      </p></dd><dt><span class="term"><code class="option">-W</code> <em class="replaceable"><code>secondes</code></em></span></dt><dd><p>
       Un délai de ce nombre de secondes survient quand un nouveau processus
       serveur est lancé, une fois la procédure d'authentification terminée.
       Ceci a pour but de permettre au développeur d'attacher un débogueur au
       processus serveur.
      </p></dd></dl></div></div>

### Options en mode mono\-utilisateur { id="id-1.9.5.14.6.5" }

<div class="pgContent"><a id="id-1.9.5.14.6.5.2" class="indexterm"></a><p>
    Les options suivantes s'appliquent uniquement en mode mono-utilisateur
    (voir <a class="xref" href="app-postgres.html#APP-POSTGRES-SINGLE-USER" title="Mode simple utilisateur">Mode simple utilisateur</a> ci-dessous).
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--single</code></span></dt><dd><p>
       Sélectionne le mode mono-utilisateur. Cette option doit être la première
       sur la ligne de commande.
      </p></dd><dt><span class="term"><em class="replaceable"><code>base</code></em></span></dt><dd><p>
       Indique le nom de la base à accèder. Il doit être le dernier argument.
       Si elle est omise, le nom de l'utilisateur est utilisé par défaut.
      </p></dd><dt><span class="term"><code class="option">-E</code></span></dt><dd><p>
       Affiche toutes les commandes sur la sortie standard avant de les
       exécuter.
      </p></dd><dt><span class="term"><code class="option">-j</code></span></dt><dd><p>
       Utilise un point-virgule suivi par deux retours à la ligne, plutôt qu'une
       seule comme marqueur de fin de commande.
      </p></dd><dt><span class="term"><code class="option">-r</code> <em class="replaceable"><code>fichier</code></em></span></dt><dd><p>
       Envoie toute la sortie des traces du serveur dans <em class="replaceable"><code>fichier</code></em>. Cette option est seulement
       honorée quand elle est fournie en tant qu'option de ligne de
       commande.
      </p></dd></dl></div></div>

## Environnement { id="id-1.9.5.14.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGCLIENTENCODING</code></span></dt><dd><p>
      Jeu de caractères utilisé par défaut par tous les clients. (Les clients
      peuvent surcharger ce paramètre individuellement.) Cette valeur est aussi
      configurable dans le fichier de configuration.
     </p></dd><dt><span class="term"><code class="envar">PGDATA</code></span></dt><dd><p>
      Emplacement du répertoire des données par défaut
     </p></dd><dt><span class="term"><code class="envar">PGDATESTYLE</code></span></dt><dd><p>
      Valeur par défaut du paramètre en exécution <a class="xref" href="runtime-config-client.html#GUC-DATESTYLE">datestyle</a>.
      (Cette variable d'environnement est obsolète.)
     </p></dd><dt><span class="term"><code class="envar">PGPORT</code></span></dt><dd><p>
      Numéro de port par défaut (à configurer de préférence dans le fichier de configuration)
     </p></dd></dl></div></div>

## Diagnostics { id="id-1.9.5.14.8" }

<div class="pgContent"><p>
   Un message d'erreur mentionnant <code class="literal">semget</code> ou
   <code class="literal">shmget</code> indique probablement que vous devez configurer
   votre noyau pour fournir la mémoire partagée et les sémaphores adéquates.
   Pour plus de discussion, voir <a class="xref" href="kernel-resources.html" title="19.4. Gérer les ressources du noyau">Section 19.4</a>. Vous
   pouvez aussi repousser la configuration du noyau en diminuant <a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a> pour réduire la consommation de la
   mémoire partagée utilisée par <span class="productname">PostgreSQL</span>, et/ou
   en diminuant <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> pour réduire la
   consommation de sémaphores.
  </p><p>
   Un message d'erreur suggérant qu'un autre serveur est déjà en cours
   d'exécution devra vous demander une vérification attentive, par
   exemple en utilisant ls commandes
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>ps ax | grep postgres</code></strong>
   </pre><p>
   ou
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>ps -ef | grep postgres</code></strong>
   </pre><p>
   suivant votre système. Si vous êtes certain qu'il n'y a aucun serveur
   en conflit, vous pouvez supprimer le fichier verrou mentionné dans le
   message et tenter de nouveau.
  </p><p>
   Un message d'erreur indiquant une incapacité à se lier à un port indique
   que ce port est déjà utilisé par des processus autres que
   <span class="productname">PostgreSQL</span>. Vous pouvez aussi obtenir cette
   erreur si vous quittez <code class="command">postgres</code> et le relancez
   immédiatement en utilisant le même port ; dans ce cas, vous
   devez tout simplement attendre quelques secondes pour que le système
   d'exploitation ferme bien le port avant de tenter de nouveau. Enfin,
   vous pouvez obtenir cette erreur si vous indiquez un numéro de port
   que le système considère comme réservé. Par exemple, beaucoup de
   versions d'Unix considèrent les numéros de port sous 1024 comme
   de <span class="quote">« <span class="quote">confiance</span> »</span> et permettent seulement leur accès par le
   superutilisateur Unix.
  </p></div>

## Notes { id="id-1.9.5.14.9" }

<div class="pgContent"><p>
   L'outil <a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a> est utilisable pour lancer et
   arrêter le serveur <code class="command">postgres</code> de façon sûre et confortable.
  </p><p>
   Si possible, <span class="emphasis"><em>ne pas</em></span> utiliser
   <code class="literal">SIGKILL</code> pour tuer le serveur
   <code class="command">postgres</code> principal. Le fait empêchera
   <code class="command">postgres</code> de libérer les ressources système
   (c'est-à-dire mémoire partagée et sémaphores) qu'il détient avant de
   s'arrêter. Ceci peut poser problèmes lors du lancement d'un
   <code class="command">postgres</code> frais.
  </p><p>
   Pour terminer le serveur <code class="command">postgres</code> normalement, les signaux
   <code class="literal">SIGTERM</code>, <code class="literal">SIGINT</code> ou
   <code class="literal">SIGQUIT</code> peuvent être utilisés. Le premier attendra que
   tous les clients terminent avant de quitter, le second forcera la déconnexion
   de tous les clients et le troisième quittera immédiatement sans arrêt propre.
   Ce dernier amènera une récupération lors du redémarrage.
  </p><p>
   Le signal <code class="literal">SIGHUP</code> rechargera les fichiers de configuration
   du serveur. Il est aussi possible d'envoyer <code class="literal">SIGHUP</code> à un
   processus serveur individuel mais ce n'est pas perceptible.
  </p><p>
   Pour annuler une requête en cours d'exécution, envoyez le signal
   <code class="literal">SIGINT</code> au processus exécutant cette commande. Pour
   tuer un processus serveur de façon propre, envoyez le signal
   <code class="literal">SIGTERM</code> à ce processus. Voir aussi
   <code class="function">pg_cancel_backend</code> et <code class="function">pg_terminate_backend</code>
   dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL" title="9.27.2. Fonctions d'envoi de signaux">Section 9.27.2</a> pour leur équivalents appelables
   avec une requête SQL.
  </p><p>
   Le serveur <code class="command">postgres</code> utilise aussi <code class="literal">SIGQUIT</code>
   pour dire à ses processus-fils de terminer sans le nettoyage habituel.
   Ce signal <span class="emphasis"><em>ne doit pas</em></span> être envoyé par les utilisateurs.
   Il est aussi déconseillé d'envoyer <code class="literal">SIGKILL</code>
   à un processus serveur  --  le serveur <code class="command">postgres</code>
   principal interprétera ceci comme un arrêt brutal et forcera tous les
   autres processus serveur à quitter dans le cas d'une procédure standard
   de récupération après arrêt brutal.
  </p></div>

## Bogues { id="APP-POSTGRES-BUGS" }

<div class="pgContent"><p>
   Les options <code class="option">--</code> ne fonctionneront pas sous <span class="systemitem">FreeBSD</span> et <span class="systemitem">OpenBSD</span>.
   Utilisez <code class="option">-c</code> à la place. C'est un bogue dans les systèmes
   d'exploitation affectés ; une prochaine version de
   <span class="productname">PostgreSQL</span> fournira un contournement si ce n'est
   pas corrigé.
  </p></div>

## Mode simple utilisateur { id="APP-POSTGRES-SINGLE-USER" }

<div class="pgContent"><p>
   Pour démarrer un serveur en mode mono-utilisateur, utilisez une commande
   comme
   </p><pre class="screen"><strong class="userinput"><code>postgres --single -D /usr/local/pgsql/data <em class="replaceable"><code>autres-options</code></em> ma_base</code></strong>
   </pre><p>
   Fournissez le bon chemin vers le répertoire des bases avec l'option
   <code class="option">-D</code> ou assurez-vous que la variable d'environnement
   <code class="envar">PGDATA</code> est configurée. De plus, spécifiez le nom de la base
   particulière avec laquelle vous souhaitez travailler.
  </p><p>
   Habituellement, le serveur en mode mono-utilisateur traite le retour chariot
   comme le terminateur d'une saisie ; il n'y a pas le concept du
   point-virgule contraitement à <span class="application">psql</span>. Pour saisir
   une commande sur plusieurs lignes, vous devez saisir un antislash juste avant
   un retour chariot, sauf pour le dernier. L'antislash et le retour à la ligne
   qui suit sont supprimés de la saisie en entrée. Notez que ceci survient
   même à l'intérieur d'un chaîne litérale ou d'un commentaire.
  </p><p>
   Si vous utilisez l'option en ligne de commande <code class="option">-j</code>, un seul
   retour à la ligne ne suffira pas à terminer la saisie. Dans
   ce cas, il faut utiliser la séquence point-virgule - retour à la ligne -
   retour à la ligne. Autrement dit, saisir un point-virgule suivi d'une ligne
   entièrement vide. La séquence antislash - retour à la ligne n'est pas traitée
   spécialement dans ce mode. Encore une fois, il n'y a aucune intelligence sur
   une séquence apparaissant à l'intérieur d'une chaîne litérale ou d'un
   commentaire.
  </p><p>
   Dans les modes de saisie, si vous saisissez un point-virgule qui ne se trouve
   ni avant ni partie prenant d'une fin de saisie, il est considéré comme un
   séparateur de commande. Quand vous saisissez une fin de commande, les différentes
   requêtes saisies seront exécutées dans la même transaction.
  </p><p>
   Pour quitter la session, saisissez <acronym class="acronym">EOF</acronym>
   (habituellement, <span class="keycap"><strong>Control</strong></span>+<span class="keycap"><strong>D</strong></span>).
   Si vous avez saisi du texte depuis la fin de la commande précédente,
   alors <acronym class="acronym">EOF</acronym> sera pris comme une fin de commande et un autre
   <acronym class="acronym">EOF</acronym> sera nécessaire pour quitter.
  </p><p>
   Notez que le serveur en mode mono-utilisateur ne fournit pas de fonctionnalités
   avancées sur l'édition de lignes (par exemple, pas d'historique des commandes).
   De plus, le mode mono-utilisateur ne lance pas de processus en tâche de
   fond, comme par exemple les checkpoints automatiques ou la réplication.
  </p></div>

## Exemples { id="APP-POSTGRES-EXAMPLES" }

<div class="pgContent"><p>
   Pour lancer <code class="command">postgres</code> en tâche de fond avec les valeurs
   par défaut, saisissez :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>nohup postgres &gt;logfile 2&gt;&amp;1 &lt;/dev/null &amp;</code></strong>
   </pre><p>
  </p><p>
   Pour lancer <code class="command">postgres</code> avec un port spécifique, e.g. 1234 :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>postgres -p 1234</code></strong>
   </pre><p>
   Pour se connecter à ce serveur avec <span class="application">psql</span>,
   indiquez le numéro de port avec l'option -p :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>psql -p 1234</code></strong>
   </pre><p>
   ou de configurer la variable d'environnement <code class="envar">PGPORT</code> :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>export PGPORT=1234</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>psql</code></strong>
   </pre><p>
  </p><p>
   Les paramètres nommés peuvent être configurés suivant deux façons :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>postgres -c work_mem=1234</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>postgres --work-mem=1234</code></strong>
   </pre><p>
   Ces deux formes surchargent le paramétrage qui pourrait exister pour
   <code class="varname">work_mem</code> dans <code class="filename">postgresql.conf</code>. Notez
   que les tirets bas dans les noms de paramètres sont écrits avec soir des
   tirets bas soit des tirets sur la ligne de commande. Sauf pour les expériences
   à court terme, il est probablement mieux de modifier le paramétrage dans
   <code class="filename">postgresql.conf</code> que de se baser sur une option en ligne
   de commande.
  </p></div>

## Voir aussi { id="id-1.9.5.14.13" }

<div class="pgContent"><p>
   <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a>,
   <a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgwaldump.html" title="pg_waldump"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_waldump</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/app-postgres.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-postmaster.html" title="postmaster">postmaster <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/app-postgres.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/postgres-ref.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
