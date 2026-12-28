---
title: "pg_ctl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_ctl</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pg-ctl.html">18</a> / <strong>17</strong> / <a href="../16/app-pg-ctl.html">16</a> / <a href="../15/app-pg-ctl.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgcreatesubscriber.html" title="pg_createsubscriber"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_createsubscriber</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pg-ctl.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgresetwal.html" title="pg_resetwal">pg_resetwal <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PG-CTL"></a><div class="titlepage"></div><a id="id-1.9.5.8.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_ctl</span></span>

<div class="pgContent"><p>pg_ctl — initialiser, démarrer, arrêter ou contrôler le serveur
   <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.8.4.1"><code class="command">pg_ctl</code>  <code class="option">init[db]</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-s</code>] [<code class="option">-o</code> <em class="replaceable"><code>options-initdb</code></em>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.2"><code class="command">pg_ctl</code>  <code class="option">start</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-l</code> <em class="replaceable"><code>nomfichier</code></em>] [<code class="option">-W</code>] [<code class="option">-t</code> <em class="replaceable"><code>secondes</code></em>] [<code class="option">-s</code>] [<code class="option">-o</code> <em class="replaceable"><code>options</code></em>] [<code class="option">-p</code> <em class="replaceable"><code>chemin</code></em>] [<code class="option">-c</code>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.3"><code class="command">pg_ctl</code>  <code class="option">stop</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-m</code>
       <code class="option">s[mart]</code>  |   <code class="option">f[ast]</code>  |   <code class="option">i[mmediate]</code>  
   ] [<code class="option">-W</code>] [<code class="option">-t</code> <em class="replaceable"><code>secondes</code></em>] [<code class="option">-s</code>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.4"><code class="command">pg_ctl</code>  <code class="option">logrotate</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-s</code>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.5"><code class="command">pg_ctl</code>  <code class="option">restart</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-m</code>
       <code class="option">s[mart]</code>  |   <code class="option">f[ast]</code>  |   <code class="option">i[mmediate]</code>  
   ] [<code class="option">-W</code>] [<code class="option">-t</code> <em class="replaceable"><code>secondes</code></em>] [<code class="option">-s</code>] [<code class="option">-o</code> <em class="replaceable"><code>options</code></em>] [<code class="option">-c</code>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.6"><code class="command">pg_ctl</code>  <code class="option">reload</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-s</code>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.7"><code class="command">pg_ctl</code>  <code class="option">status</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.8"><code class="command">pg_ctl</code>  <code class="option">promote</code>  [<code class="option">-s</code>] [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-W</code>] [<code class="option">-t</code> <em class="replaceable"><code>secondes</code></em>] [<code class="option">-s</code>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.9"><code class="command">pg_ctl</code>  <code class="option">kill</code>   <em class="replaceable"><code>nom_signal</code></em>   <em class="replaceable"><code>id_processus</code></em> </p></div><p>Sur Microsoft Windows, également :</p><div class="cmdsynopsis"><p id="id-1.9.5.8.4.11"><code class="command">pg_ctl</code>  <code class="option">register</code>  [<code class="option">-D</code> <em class="replaceable"><code>répertoire_données</code></em>] [<code class="option">-N</code> <em class="replaceable"><code>nom_service</code></em>] [<code class="option">-U</code> <em class="replaceable"><code>nom_utilisateur</code></em>] [<code class="option">-P</code> <em class="replaceable"><code>mot_de_passe</code></em>] [<code class="option">-S</code>
       <code class="option">a[uto]</code>  |   <code class="option">d[emand]</code>  
   ] [<code class="option">-e</code> <em class="replaceable"><code>source</code></em>] [<code class="option">-W</code>] [<code class="option">-t</code> <em class="replaceable"><code>secondes</code></em>] [<code class="option">-s</code>] [<code class="option">-o</code> <em class="replaceable"><code>options</code></em>]</p></div><div class="cmdsynopsis"><p id="id-1.9.5.8.4.12"><code class="command">pg_ctl</code>  <code class="option">unregister</code>  [<code class="option">-N</code> <em class="replaceable"><code>nom_service</code></em>]</p></div></div>

## Description { id="APP-PG-CTL-DESCRIPTION" }

<div class="pgContent"><p>
   <span class="application">pg_ctl</span> est un outil qui permet d'initialiser une
   instance, de démarrer, d'arrêter, ou de redémarrer une instance
   <span class="productname">PostgreSQL</span> (<a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a>). Il
   permet également d'afficher le statut d'une instance en cours d'exécution.
  </p><p>
   Bien que le serveur puisse être démarré manuellement,
   <span class="application">pg_ctl</span> encapsule les tâches comme la redirection
   des traces ou le détachement du terminal et du groupe de processus. Il
   fournit également des options intéressantes pour contrôler l'arrêt.
  </p><p>
   Le mode <code class="option">init</code> ou <code class="option">initdb</code> crée une nouvelle
   instance <span class="productname">PostgreSQL</span>. Une instance est un
   ensemble de bases contrôlées par une même instance du serveur. Ce mode
   invoque la commande <code class="command">initdb</code>. Voir <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a> pour les détails.
  </p><p>
   Le mode <code class="option">start</code> lance une nouvelle instance. Le serveur est
   démarré en tâche de fond et l'entrée standard est attachée à
   <code class="filename">/dev/null</code> (sur <code class="literal">nul</code> sur Windows).
   Sur les systèmes Unix, par défaut, la sortie standard et la sortie des
   erreurs du serveur sont envoyées sur la sortie standard de
   <span class="application">pg_ctl</span> (pas la sortie des erreurs). La sortie
   standard de <span class="application">pg_ctl</span> devrait ensuite être
   redirigée dans un fichier standard ou dans un fichier pipe vers un autre
   processus comme un outil de rotation de fichiers de trace comme
   <span class="application">rotatelogs</span>. Dans le cas contraire,
   <code class="command">postgres</code> écrira sa sortie sur le terminal de contrôle.
   Sur Windows, par défaut, la sortie standard et la sortie des erreurs du
   serveur sont envoyées au terminal. Les comportements par défaut peuvent
   être changés en utilisant l'option <code class="option">-l</code> pour rediriger la
   sortie du serveur dans un fichier de trace. L'utilisation de l'option
   <code class="option">-l</code> ou d'une redirection de la sortie est recommandée.
  </p><p>
   Le mode <code class="option">stop</code> arrête le serveur en cours d'exécution dans le
   répertoire indiqué. Trois méthodes différentes d'arrêt peuvent être choisies
   avec l'option <code class="option">-m</code> : le mode <span class="quote">« <span class="quote">smart</span> »</span>
   désactive les nouvelles connexions, puis attend la déconnexion de tous les
   clients.  Si le serveur est en mode hot standby, la récupération et la
   réplication en continu sont arrêtées dès que tous les clients se sont
   déconnectés. Le mode <span class="quote">« <span class="quote">fast</span> »</span> (la valeur par défaut) n'attend pas
   la déconnexion des clients. Toutes les transactions actives sont annulées et
   les clients sont déconnectés. Le serveur est ensuite arrêté. Le mode
   <span class="quote">« <span class="quote">immediate</span> »</span> tue tous les processus serveur immédiatement, sans
   leur laisser la possibilité de s'arrêter proprement. Ce choix conduit à une
   phase de récupération au redémarrage.
  </p><p>
   Le mode <code class="option">restart</code> exécute un arrêt suivi d'un démarrage.
   Ceci permet de modifier les options en ligne de commande de
   <code class="command">postgres</code>, ou de changer des options du fichier de
   configuration qui ne peuvent pas être modifiées sans un redémarrage du
   serveur. Si des chemins relatifs sont utilisés sur la ligne de commande
   durant le redémarrage du serveur, <code class="option">restart</code> pourrait échouer
   à moins que <span class="application">pg_ctl</span> ne soit exécuté depuis le
   même répertoire courant que celui durant le démarrage du serveur.
  </p><p>
   Le mode <code class="option">reload</code> envoie simplement au processus
   <code class="command">postgres</code> un signal <span class="systemitem">SIGHUP</span>. Le
   processus relit alors ses fichiers de configuration
   (<code class="filename">postgresql.conf</code>, <code class="filename">pg_hba.conf</code>,
   etc.). Cela permet de modifier les options des fichiers de configuration
   qui ne requièrent pas un redémarrage complet pour être prises en compte.
  </p><p>
   Le mode <code class="option">status</code> vérifie si un serveur est toujours en cours
   d'exécution sur le répertoire de données indiqué. Si c'est le cas, le
   <acronym class="acronym">PID</acronym> du serveur et les options en ligne de commande
   utilisées lors de son démarrage sont affichés. Si le serveur n'est pas en
   cours d'exécution, <span class="application">pg_ctl</span> retourne une valeur de
   sortie de 3. Si un répertoire de données accessible n'est pas indiqué,
   <span class="application">pg_ctl</span> retourne une valeur de sortie de 4.
  </p><p>
   Le mode <code class="option">promote</code> commande au serveur secondaire en cours
   d'exécution dans le répertoire de données spécifié d'arrêter le mode de
   secours et de commencer des opérations en lecture / écriture.
  </p><p>
   Le mode <code class="option">logrotate</code> effectue une rotation du fichier de
   traces du serveur. Pour les détails de l'utilisation de ce mode avec les
   outils externes de rotation de traces, voir <a class="xref" href="logfile-maintenance.html" title="24.3. Maintenance du fichier de traces">Section 24.3</a>.
  </p><p>
   Le mode <code class="option">kill</code> envoie un signal à un processus spécifique.
   Ceci est particulièrement utile pour <span class="productname">Microsoft
    Windows</span>, qui ne possède pas de commande
   <span class="application">kill</span>. <code class="literal">--help</code> permet
   d'afficher la liste des noms de signaux supportés.
  </p><p>
   Le mode <code class="option">register</code> enregistre le serveur
   <span class="productname">PostgreSQL</span> comme service système sur
   <span class="productname">Microsoft Windows</span>. L'option <code class="option">-S</code>
   permet la sélection du type de démarrage du service, soit
   <span class="quote">« <span class="quote">auto</span> »</span> (lance le service automatiquement lors du démarrage du
   serveur) soit <span class="quote">« <span class="quote">demand</span> »</span> (lance le service à la demande).
  </p><p>
   Le mode <code class="option">unregister</code> supprime l'enregistrement du service
   système sur <span class="productname">Microsoft Windows</span>. Ceci annule les
   effets de la commande <code class="option">register</code>.
  </p></div>

## Options { id="APP-PG-CTL-OPTIONS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-c</code><br /></span><span class="term"><code class="option">--core-files</code></span></dt><dd><p>
      Tente d'autoriser la création de fichiers core suite à un arrêt brutal
      du serveur, sur les plateformes où cette fonctionnalité est disponible,
      en augmentant la limite logicielle qui en dépend. C'est utile pour le
      déboguage et pour diagnostiquer des problèmes en permettant la
      récupération d'une trace de la pile d'un processus serveur en échec.
     </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>répertoire_données</code></em></code><br /></span><span class="term"><code class="option">--pgdata=<em class="replaceable"><code>datadir</code></em></code></span></dt><dd><p>
      Indique l'emplacement des fichiers de configuration de la base de
      données sur le système de fichiers. Si cette option est omise, la
      variable d'environnement <code class="envar">PGDATA</code> est utilisée.
     </p></dd><dt><span class="term"><code class="option">-l <em class="replaceable"><code>nom_fichier</code></em></code><br /></span><span class="term"><code class="option">--log=<em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
      Ajoute la sortie des traces du serveur dans
      <em class="replaceable"><code>nom_fichier</code></em>. Si le fichier n'existe pas, il
      est créé. Par défaut, seul le propriétaire de l'instance peut accéder au
      fichier de trace. Si l'accès au groupe est activé dans l'instance, les
      utilisateurs du même groupe que celui du propriétaire de l'instance peuvent
      aussi le lire.
     </p></dd><dt><span class="term"><code class="option">-m <em class="replaceable"><code>mode</code></em></code><br /></span><span class="term"><code class="option">--mode=<em class="replaceable"><code>mode</code></em></code></span></dt><dd><p>
      Précise le mode d'arrêt. <em class="replaceable"><code>mode</code></em> peut valoir
      <code class="literal">smart</code>, <code class="literal">fast</code> ou
      <code class="literal">immediate</code>, ou la première lettre d'un de ces trois
      mots. Si cette option est omise, <code class="literal">fast</code> est utilisé.
     </p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>options_initdb</code></em></code><br /></span><span class="term"><code class="option">--options=<em class="replaceable"><code>options_initdb</code></em></code></span></dt><dd><p>
      Indique les options à passer directement à la commande
      <code class="command">postgres</code>. <code class="option">-o</code> peut être utilisé
      plusieurs fois, et toutes les options spécifiées seront transférées.
     </p><p>
      Les <em class="replaceable"><code>options_initdb</code></em> doivent habituellement
      être entourées de guillemets simples ou doubles pour s'assurer qu'elles
      sont bien passées comme un groupe.
     </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>chemin</code></em></code></span></dt><dd><p>
      Indique l'emplacement de l'exécutable <code class="filename">postgres</code>. Par
      défaut, l'exécutable <code class="filename">postgres</code> est pris à partir du
      même répertoire que <code class="command">pg_ctl</code> ou, si cela échoue, à
      partir du répertoire d'installation codé en dur. Il n'est pas nécessaire
      d'utiliser cette option sauf cas inhabituel, comme lorsque des erreurs
      concernant l'impossibilité de trouver l'exécutable
      <code class="filename">postgres</code> apparaissent.
     </p><p>
      Dans le mode <code class="literal">init</code>, cette option indique de manière
      analogue la localisation de l'exécutable <code class="filename">initdb</code>.
     </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--silent</code></span></dt><dd><p>
      Affichage des seules erreurs, pas de messages d'information.
     </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>secondes</code></em></code><br /></span><span class="term"><code class="option">--timeout=<em class="replaceable"><code>secondes</code></em></code></span></dt><dd><p>
      Spécifie le nombre maximal de secondes à attendre lors de l'attente de
      la fin d'une opération (voir l'option <code class="option">-w</code>). La valeur
      par défaut est la valeur de la variable d'environnement
      <code class="envar">PGCTLTIMEOUT</code>, ou 60 secondes si cette variable n'est pas
      positionnée.
     </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
      Affiche la version de <span class="application">pg_ctl</span>, puis quitte.
     </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--wait</code></span></dt><dd><p>
      Attend la fin de l'opération.  Cela est supporté pour les modes
      <code class="literal">start</code>, <code class="literal">stop</code>,
      <code class="literal">restart</code>, <code class="literal">promote</code>, et
      <code class="literal">register</code>, et il s'agit de la valeur par défaut pour
      ces modes.
     </p><p>
      Lors d'une attente, <code class="command">pg_ctl</code> tente de façon répétée de
      vérifier le fichier <acronym class="acronym">PID</acronym> du serveur, s'endormant pour
      un court instant entre chaque test. Le démarrage est considéré réalisé
      quand le fichier <acronym class="acronym">PID</acronym> indique que le serveur est prêt
      à accepter des connexions. L'arrêt est considéré réalisé quand le
      serveur a supprimé le fichier <acronym class="acronym">PID</acronym>. Cette option
      permet d'entrer une passphrase <acronym class="acronym">SSL</acronym> au démarrage.
      <code class="command">pg_ctl</code> renvoie un code d'erreur basé sur le succès du
      démarrage ou de l'arrêt.
     </p><p>
      Si l'opération ne se termine pas dans le délai configuré (voir l'option
      option <code class="option">-t</code>), alors <code class="command">pg_ctl</code> quitte avec
      un code de sortie différent de zéro. Mais notez que l'opération pourrait
      continuer en tâche de fond et finalement réussir.
     </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--no-wait</code></span></dt><dd><p>
      N'attend pas la fin de l'opération. Il s'agit de l'opposé de l'option
      <code class="option">-w</code>.
     </p><p>
      Si l'attente est désactivée, l'action demandée est déclenchée, mais il
      n'y a aucun retour sur son succès.  Dans ce cas, le fichier de trace du
      serveur ou un système de supervision extérieur devra être utilisé pour
      vérifier le progrès et le succès de l'opération.
     </p><p>
      Dans les précédentes versions de PostgreSQL, c'était le comportement par
      défaut, sauf pour le mode <code class="literal">stop</code>.
     </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
      Affiche de l'aide sur les arguments en ligne de commande de
      <span class="application">pg_ctl</span>, puis quitte.
     </p></dd></dl></div><p>
   Si une option spécifiée est valide mais n'est pas applicable pour le mode
   d'opération sélectionné, <span class="application">pg_ctl</span> l'ignore.
  </p></div>

### Options Windows { id="APP-PG-CTL-WINDOWS-OPTIONS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-e <em class="replaceable"><code>source</code></em></code></span></dt><dd><p>
       Nom de la source d'événement à utiliser par
       <span class="application">pg_ctl</span> pour tracer dans le journal des
       événements lors de l'utilisation d'un service Windows. La valeur par
       défaut est <code class="literal">PostgreSQL</code>. Notez que ceci ne contrôle
       que les messages envoyés par <span class="application">pg_ctl</span> ;
       une fois démarré, le serveur utilise la source d'événement spécifiée
       par son paramètre <a class="xref" href="runtime-config-logging.html#GUC-EVENT-SOURCE">event_source</a>.  Si le serveur
       échoue très tôt durant le démarrage, avant que ce paramètre n'ait été
       positionné, il pourrait également envoyer une trace avec le nom de la
       source d'événement par défaut <code class="literal">PostgreSQL</code>.
      </p></dd><dt><span class="term"><code class="option">-N <em class="replaceable"><code>nom_service</code></em></code></span></dt><dd><p>
       Nom du service système à enregistrer. Ce nom est utilisé à la fois
       comme nom de service et comme nom affiché. La valeur par défaut est
       <code class="literal">PostgreSQL</code>.
      </p></dd><dt><span class="term"><code class="option">-P <em class="replaceable"><code>mot_de_passe</code></em></code></span></dt><dd><p>
       Mot de passe de l'utilisateur qui exécute le service.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>start-type</code></em></code></span></dt><dd><p>
       Type de démarrage du service système à enregistrer.
       <em class="replaceable"><code>start-type</code></em> peut valoir
       <code class="literal">auto</code> ou <code class="literal">demand</code> ou la première
       lettre de ces deux possibilités. Si cette option est omise, la valeur
       par défaut est <code class="literal">auto</code>.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Nom de l'utilisateur qui exécute le service. Pour les utilisateurs
       identifiés sur un domaine, on utilise le format
       <code class="literal">DOMAINE\nom_utilisateur</code>.
      </p></dd></dl></div></div>

## Environnement { id="id-1.9.5.8.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGCTLTIMEOUT</code></span></dt><dd><p>
      Limite par défaut du nombre de secondes à attendre pour la fin de
      l'opération de démarrage ou d'arrêt. Si elle n'est pas configurée,
      l'attente est de 60 secondes.
     </p></dd><dt><span class="term"><code class="envar">PGDATA</code></span></dt><dd><p>
      Emplacement par défaut du répertoire des données.
     </p></dd></dl></div><p>
   La plupart des mode <code class="command">pg_ctl</code> requièrent de connaitre
   l'emplacement du répertoire de donnée ; par conséquence, l'option
   <code class="option">-D</code> est nécessaire à moins que <code class="envar">PGDATA</code> ne
   soit positionné.
  </p><p>
   Pour des variables serveurs supplémentaires qui affectent le serveur, voir
   <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a>.
  </p></div>

## Fichiers { id="id-1.9.5.8.8" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="filename">postmaster.pid</code></span></dt><dd><p>
      <span class="application">pg_ctl</span> examine ce fichier dans le répertoire
      de données pour déterminer si le serveur est actuellement en cours
      d'exécution.
     </p></dd><dt><span class="term"><code class="filename">postmaster.opts</code></span></dt><dd><p>
      Si ce fichier existe dans le répertoire des données,
      <span class="application">pg_ctl</span> (en mode <code class="option">restart</code>)
      passe le contenu du fichier comme options de
      <span class="application">postgres</span>, sauf en cas de surcharge par
      l'option <code class="option">-o</code>. Le contenu de ce fichier est aussi affiché
      en mode <code class="option">status</code>.
     </p></dd></dl></div></div>

## Exemples { id="R1-APP-PGCTL-2" }

### Lancer le serveur { id="R2-APP-PGCTL-3" }

<div class="pgContent"><p>
    Démarrer un serveur, avec blocage tant que le serveur n'est pas
    complètement démarré :
    </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_ctl start</code></strong>
    </pre><p>
   </p><p>
    Pour exécuter le serveur en utilisant le port 5433, et en s'exécutant sans
    <code class="function">fsync</code> :
    </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_ctl -o "-F -p 5433" start</code></strong>
    </pre><p>
   </p></div>

### Arrêt du serveur { id="R2-APP-PGCTL-4" }

<div class="pgContent"><p>
    Pour arrêter le serveur, utilisez :
    </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_ctl stop</code></strong>
    </pre><p>
    L'option <code class="option">-m</code> autorise le contrôle sur la façon dont le
    serveur est arrêté :
    </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_ctl stop -m smart</code></strong>
    </pre><p>
   </p></div>

### Redémarrage du serveur { id="R2-APP-PGCTL-5" }

<div class="pgContent"><p>
    Redémarrer le serveur est pratiquement équivalent à l'arrêter puis à le
    démarrer à nouveau si ce n'est que, par défaut, <code class="command">pg_ctl</code>
    sauvegarde et réutilise les options en ligne de commande qui étaient
    passées à l'instance précédente. Pour redémarrer le serveur de la façon la
    plus simple, on utilise :
    </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_ctl restart</code></strong>
    </pre><p>
   </p><p>
    Mais si <code class="option">-o</code> est spécifié, cela remplace toute option
    précédente. Redémarrer en utilisant le port 5433 et en désactivant
    <code class="function">fsync</code> après redémarrage :
    </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_ctl -o "-F -p 5433" restart</code></strong>
    </pre><p>
   </p></div>

### Affichage de l'état du serveur { id="R2-APP-PGCTL-6" }

<div class="pgContent"><p>
    Exemple de statut affiché à partir de
    <span class="application">pg_ctl</span> :
    </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_ctl status</code></strong>
<code class="computeroutput">
pg_ctl: server is running (PID: 13718)
/usr/local/pgsql/bin/postgres "-D" "/usr/local/pgsql/data" "-p" "5433" "-B" "128"</code></pre><p>
    La deuxième ligne est la ligne de commande qui sera appelée en mode redémarrage.
   </p></div>

## Voir aussi { id="id-1.9.5.8.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a>, <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgcreatesubscriber.html" title="pg_createsubscriber"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_createsubscriber</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pg-ctl.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgresetwal.html" title="pg_resetwal">pg_resetwal <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/app-pg-ctl.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_ctl-ref.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
