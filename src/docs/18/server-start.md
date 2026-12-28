---
title: "18.3. Lancer le serveur de bases de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Lancer le serveur de bases de données</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/server-start.html">17</a> / <a href="../16/server-start.html">16</a> / <a href="../15/server-start.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="creating-cluster.html" title="18.2. Créer un groupe de base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.2. Créer un groupe de base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/server-start.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="kernel-resources.html" title="18.4. Gérer les ressources du noyau">18.4. Gérer les ressources du noyau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 18\.3\. Lancer le serveur de bases de données { id="SERVER-START" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="server-start.html#SERVER-START-FAILURES">18.3.1. Échecs de lancement</a></span></dt><dt><span class="sect2"><a href="server-start.html#CLIENT-CONNECTION-PROBLEMS">18.3.2. Problèmes de connexion du client</a></span></dt></dl></div><p>
   Avant qu'une personne ait accès à la base de données, vous devez démarrer
   le serveur de bases de données. Le programme serveur est appelé
<code class="command">postgres</code><a id="id-1.6.5.6.2.2" class="indexterm"></a>.
  </p><p>
   Si vous utilisez une version pré-packagé de
   <span class="productname">PostgreSQL</span>, il inclut pratiquement à coup sûr de
   quoi exécuter le serveur en tâche de fond suivant les conventions de votre
   système d'exploitation. Utiliser l'infrastructure du paquet pour démarrer
   le serveur demande beaucoup moins d'efforts qu'essayer de le faire
   soi-même. Consultez la documentation du paquet pour les détails.
  </p><p>
   La façon brute pour démarrer le serveur manuellement est d'invoquer
   <code class="command">postgres</code> directement, en précisant l'emplacement du
   répertoire des données avec l'option <code class="option">-D</code>, par
   exemple :
</p><pre class="screen">$ <strong class="userinput"><code>postgres -D /usr/local/pgsql/data</code></strong></pre><p>
   qui laissera le serveur s'exécuter en avant plan. Pour cela, vous devez
   être connecté en utilisant le compte de l'utilisateur
   <span class="productname">PostgreSQL</span>. Sans l'option <code class="option">-d</code>,
   le serveur essaiera d'utiliser le répertoire de données nommé par la
   variable d'environnement <code class="envar">pgdata</code>. Si cette variable ne le
   fournit pas non plus, le lancement échouera.
  </p><p>
   Habituellement, il est préférable de lancer <code class="command">postgres</code> en tâche
   de fond. Pour cela, utilisez la syntaxe shell Unix habituelle :
</p><pre class="screen">$ <strong class="userinput"><code>postgres -D /usr/local/pgsql/data &gt;journaux_trace 2&gt;&amp;1 &amp;</code></strong></pre><p>
   Il est important de sauvegarder les sorties <span class="systemitem">stdout</span> et
   <span class="systemitem">stderr</span> du serveur quelque part, comme montré ci-dessus. Cela
   vous aidera dans des buts d'audits ou pour diagnostiquer des problèmes (voir
   la <a class="xref" href="logfile-maintenance.html" title="24.3. Maintenance du fichier de traces">Section 24.3</a> pour une discussion plus détaillée
   de la gestion de journaux de trace).
  </p><p>
   Le programme <code class="command">postgres</code> prend aussi un certain nombre d'autres
   options en ligne de commande. Pour plus d'informations, voir la page de
   référence <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a> ainsi que le <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> ci-dessous.
  </p><p>
   Cette syntaxe shell peut rapidement devenir ennuyante. Donc, le programme
   d'emballage <a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a><a id="id-1.6.5.6.7.2" class="indexterm"></a>
   est fourni pour simplifier certaines tâches. Par exemple :
</p><pre class="programlisting">pg_ctl start -l journaux_trace</pre><p>
   lancera le serveur en tâche de fond et placera les sorties dans le journal
   de trace indiqué. L'option <code class="option">-d</code> a la même signification ici
   que pour <code class="command">postgres</code>. <code class="command">pg_ctl</code> est aussi
   capable d'arrêter le serveur.
  </p><p>
   Normalement, vous lancerez le serveur de bases de données lors du démarrage
   de l'ordinateur <a id="id-1.6.5.6.8.1" class="indexterm"></a>. Les scripts de lancement
   automatique sont spécifiques au système d'exploitation. Quelques scripts
   d'exemple sont distribués avec <span class="productname">PostgreSQL</span> dans
   le répertoire <code class="filename">contrib/start-scripts</code>. En installer un
   nécessitera les droits de root.
  </p><p>
   Différents systèmes ont différentes conventions pour lancer les démons au
   démarrage. La plupart des systèmes ont un fichier
   <code class="filename">/etc/rc.local</code> ou
   <code class="filename">/etc/rc.d/rc.local</code>. D'autres utilisent les répertoires
   <code class="filename">init.d</code> ou <code class="filename">rc.d</code>. Quoi que
   vous fassiez, le serveur doit être exécuté par le
   compte utilisateur <span class="productname">PostgreSQL</span> <span class="emphasis"><em>et non pas
   par root</em></span> ou tout autre utilisateur. Donc, vous devriez
   probablement former vos commandes en utilisant <code class="literal">su postgres -c '...' </code>.
   Par exemple :
</p><pre class="programlisting">su postgres -c 'pg_ctl start -D /usr/local/pgsql/data -l serverlog'</pre><p>
  </p><p>
   Voici quelques suggestions supplémentaires par système d'exploitation
   (dans chaque cas, assurez-vous d'utiliser le bon répertoire d'installation et
   le bon nom de l'utilisateur où nous montrons des valeurs génériques).

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Pour <span class="productname">freebsd</span>, regardez le fichier
      <code class="filename">contrib/start-scripts/freebsd</code> du répertoire des
      sources de <span class="productname">PostgreSQL</span>.
      <a id="id-1.6.5.6.10.1.1.1.4" class="indexterm"></a>
     </p></li><li class="listitem"><p>
      Sur <span class="productname">openbsd</span>, ajoutez les lignes suivantes à
      votre fichier <code class="filename">/etc/rc.local</code> :
      <a id="id-1.6.5.6.10.1.2.1.3" class="indexterm"></a>
</p><pre class="programlisting">if [ -x /usr/local/pgsql/bin/pg_ctl -a -x /usr/local/pgsql/bin/postgres ]; then
    su -l postgres -c '/usr/local/pgsql/bin/pg_ctl start -s -l /var/postgresql/log -D /usr/local/pgsql/data'
    echo -n ' PostgreSQL'
fi</pre><p>
     </p></li><li class="listitem"><p>
      Sur les systèmes <span class="productname">linux</span>, soit vous ajoutez
      <a id="id-1.6.5.6.10.1.3.1.2" class="indexterm"></a>
</p><pre class="programlisting">/usr/local/pgsql/bin/pg_ctl start -l journaux_trace -D /usr/local/pgsql/data</pre><p>
      à <code class="filename">/etc/rc.d/rc.local</code> ou
      <code class="filename">/etc/rc.local</code> soit vous jetez un œil à
      <code class="filename">contrib/start-scripts/linux</code> dans le répertoire des
      sources de <span class="productname">PostgreSQL</span>.
     </p><p>
      Si vous utilisez <span class="application">systemd</span>, vous pouvez utiliser
      le fichier de service (par exemple dans
      <code class="filename">/etc/systemd/system/postgresql.service</code>) :
      <a id="id-1.6.5.6.10.1.3.2.3" class="indexterm"></a>
</p><pre class="programlisting">
[Unit]
Description=PostgreSQL database server
Documentation=man:postgres(1)
After=network-online.target
Wants=network-online.target

[Service]
Type=notify
User=postgres
ExecStart=/usr/local/pgsql/bin/postgres -D /usr/local/pgsql/data
ExecReload=/bin/kill -HUP $MAINPID
KillMode=mixed
KillSignal=SIGINT
TimeoutSec=infinity

[Install]
WantedBy=multi-user.target
   </pre><p>
   Utiliser <code class="literal">Type=notify</code> nécessite que le binaire du
   serveur soit construit avec <code class="literal">configure --with-systemd</code>.
  </p><p>
   Faites bien attention au paramètre de délai.
   <span class="application">systemd</span> a un délai par défaut de 90 secondes
   (au moment de l'écriture de cette documentation) et tuera un processus
   qui n'indique pas sa disponibilité après ce délai. Cependant, un serveur
   <span class="productname">PostgreSQL</span> qui aurait à réaliser une
   restauration suite à un crash pourrait prendre beaucoup plus de temps à
   démarrer. La valeur suggérée, <code class="literal">infinity</code>, désactive ce
   comportement.
  </p></li><li class="listitem"><p>
   Sur <span class="productname">netbsd</span>, vous pouvez utiliser les scripts
   de lancement de <span class="productname">freebsd</span> ou de
   <span class="productname">linux</span> suivant vos préférences.
   <a id="id-1.6.5.6.10.1.4.1.4" class="indexterm"></a>
  </p></li><li class="listitem"><p>
   Sur <span class="productname">solaris</span>, créez un fichier appelé
   <code class="filename">/etc/init.d/PostgreSQL</code> et contenant la ligne
   suivante :
   <a id="id-1.6.5.6.10.1.5.1.3" class="indexterm"></a>
   </p><pre class="programlisting">su - postgres -c "/usr/local/pgsql/bin/pg_ctl start -l journaux_trace -D /usr/local/pgsql/data"</pre><p>
      Puis, créez un lien symbolique vers lui dans <code class="filename">/etc/rc3.d</code> de
      nom <code class="filename">s99PostgreSQL</code>.
     </p></li></ul></div><p>

  </p><p>
    Tant que le serveur est lancé, son
    <acronym class="acronym">pid</acronym> est stocké dans le fichier
    <code class="filename">postmaster.pid</code> du répertoire de données. C'est utilisé
    pour empêcher plusieurs instances du serveur d'être exécutées dans le même
    répertoire de données et peut aussi être utilisé pour arrêter le processus
    le serveur.
   </p></div>

### 18\.3\.1\. Échecs de lancement { id="SERVER-START-FAILURES" }

<div class="pgContent"><p>
     Il existe de nombreuses raisons habituelles pour lesquelles le serveur
     échouerait au lancement. Vérifiez le journal des traces du serveur ou
     lancez-le manuellement (sans redirection des sorties standard et d'erreur)
     et regardez les messages d'erreurs qui apparaissent. Nous en expliquons
     certains ci-dessous parmi les messages d'erreurs les plus communs.
    </p><p>
</p><pre class="screen">LOG:  could not bind IPv4 address "127.0.0.1": Address already in use
HINT:  Is another postmaster already running on port 5432? If not, wait a few seconds and retry.
FATAL:  could not create any TCP/IP sockets</pre><p>
     Ceci signifie seulement ce que cela suggère : vous avez essayé de lancer
     un autre serveur sur le même port où un autre est en
     cours d'exécution. Néanmoins, si le message d'erreur du noyau
     n'est pas <code class="computeroutput">address already in use</code> ou une
     quelconque variante, il pourrait y avoir un autre problème. Par
     exemple, essayer de lancer un serveur sur un numéro
     de port réservé pourrait avoir ce résultat :
</p><pre class="screen">$ <strong class="userinput"><code>postgres -p 666</code></strong>
LOG:  could not bind IPv4 address "127.0.0.1": Permission denied
HINT:  Is another postmaster already running on port 666? If not, wait a few seconds and retry.
FATAL:  could not create any TCP/IP sockets</pre><p>
    </p><p>
     Un message du type
</p><pre class="screen">FATAL:  could not create shared memory segment: Invalid argument
DETAIL:  Failed system call was shmget(key=5440001, size=4011376640, 03600).</pre><p>
     signifie probablement que les limites de votre noyau sur la taille de
     la mémoire partagée est plus petite que l'aire de fonctionnement que
     <span class="productname">PostgreSQL</span> essaie de créer (4011376640 octets
     dans cet exemple). Ceci n'est susceptible de se produire uniquement si
     <code class="literal">shared_memory_type</code> a été affecté à <code class="literal">sysv</code>. Dans ce
     cas, vous pouvez essayer de lancer le serveur avec un nombre de tampons
     plus petit que la normale
     (<a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a>) ou vous pouvez
     reconfigurer votre noyau pour accroître la taille de mémoire partagée
     autorisée. Vous pourriez voir aussi ce message en essayant d'exécuter
     plusieurs serveurs sur la même machine si le total de l'espace qu'ils
     requièrent dépasse la limite du noyau.
    </p><p>
     Une erreur du type
</p><pre class="screen">FATAL:  could not create semaphores: No space left on device
DETAIL:  Failed system call was semget(5440126, 17, 03600).</pre><p>
     ne signifie <span class="emphasis"><em>pas</em></span> qu'il vous manque de l'espace disque.
     Elle signifie que la limite de votre noyau sur le nombre de sémaphores
     <span class="systemitem">system v</span> est inférieure au nombre que
     <span class="productname">PostgreSQL</span> veut créer. Comme ci-dessus, vous
     pouvez contourner le problème en lançant le serveur avec un nombre
     réduit de connexions autorisées (<a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a>)
     mais vous voudrez éventuellement augmenter la limite du noyau.
    </p><p>
     Des détails sur la configuration des capacités <acronym class="acronym">IPC</acronym> <span class="systemitem">System V</span> sont donnés dans la <a class="xref" href="kernel-resources.html#SYSVIPC" title="18.4.1. Mémoire partagée et sémaphore">Section 18.4.1</a>.
    </p></div>

### 18\.3\.2\. Problèmes de connexion du client { id="CLIENT-CONNECTION-PROBLEMS" }

<div class="pgContent"><p>
     Bien que les conditions d'erreurs possibles du côté client sont assez
     variées et dépendantes de l'application, certaines pourraient être en
     relation directe avec la façon dont le serveur a été lancé. Les conditions
     autres que celles montrées ici devraient être documentées avec
     l'application client respective.
    </p><p>
</p><pre class="screen">psql: error: connection to server at "server.joe.com" (123.123.123.123), port 5432 failed: Connection refused
        Is the server running on that host and accepting TCP/IP connections?
</pre><p>
     Ceci est l'échec générique <span class="quote">« <span class="quote">je n'ai pas trouvé de serveur à qui
     parler</span> »</span>. Cela ressemble au message ci-dessus lorsqu'une connexion
     TCP/IP est tentée. Une erreur commune est d'oublier de configurer
     <a class="xref" href="runtime-config-connection.html#GUC-LISTEN-ADDRESSES">listen_addresses</a> pour que le serveur accepte les
     connexions TCP distantes.
    </p><p>
     Autrement, vous obtiendrez ceci en essayant une communication de type
     socket de domaine Unix vers un serveur local :
</p><pre class="screen">psql: error: connection to server on socket "/tmp/.s.PGSQL.5432" failed: No such file or directory
        Is the server running locally and accepting connections on that socket?</pre><p>
     Si le serveur est vraiment en cours d'exécution, vérifiez que le chemin
     du socket pour le client (ici <code class="literal">/tmp</code>) est en accord
     avec le paramètre <a class="xref" href="runtime-config-connection.html#GUC-UNIX-SOCKET-DIRECTORIES">unix_socket_directories</a> du
     serveur.
    </p><p>
     Un message d'échec de connexion affiche toujours l'adresse du serveur ou
     le chemin du socket, ce qui est utile pour vérifier que le client est
     en train de se connecter au bon endroit. Si aucun serveur n'est en
     écoute ici, le message d'erreur du noyau sera typiquement soit
     <code class="computeroutput">connection refused</code> soit
     <code class="computeroutput">no such file or directory</code>, comme ce qui
     est illustré (il est important de réaliser que
     <code class="computeroutput">connection refused</code>, dans ce contexte,
     ne signifie <span class="emphasis"><em>pas</em></span> que le serveur a obtenu une demande
     de connexion et l'a refusé. Ce cas produira un message différent comme
     indiqué dans la <a class="xref" href="client-authentication-problems.html" title="20.16. Problèmes d'authentification">Section 20.16</a>).
     D'autres messages d'erreurs tels que <code class="computeroutput">connection timed
     out</code> pourraient indiquer des problèmes plus fondamentaux
     comme un manque de connexion réseau, ou un pare-feu bloquant la
     connexion.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="creating-cluster.html" title="18.2. Créer un groupe de base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.2. Créer un groupe de base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/server-start.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="kernel-resources.html" title="18.4. Gérer les ressources du noyau">18.4. Gérer les ressources du noyau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/server-start.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
