---
title: "17.7. Notes spécifiques à des plateformes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Notes spécifiques à des plateformes</span><div class="supported-versions">Supported Versions: <a href="../18/installation-platform-notes.html">18</a> / <a href="../17/installation-platform-notes.html">17</a> / <strong>16</strong> / <a href="../15/installation-platform-notes.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="supported-platforms.html" title="17.6. Plateformes supportées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 17.6. Plateformes supportées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/installation-platform-notes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur
  Windows">Chapitre 18. Installation à partir du code source sur
  Windows <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 17\.7\. Notes spécifiques à des plateformes { id="INSTALLATION-PLATFORM-NOTES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-AIX">17.7.1. AIX</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-CYGWIN">17.7.2. Cygwin</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-MACOS">17.7.3. macOS</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-MINGW">17.7.4. MinGW/Windows Natif</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-SOLARIS">17.7.5. Solaris</a></span></dt></dl></div><p>
   Cette section documente des problèmes spécifiques additionnels liés à des
   plateformes, en ce qui concerne l'installation et le paramétrage de PostgreSQL.
   Assurez-vous de lire aussi les instructions d'installation, et en particulier
   <a class="xref" href="install-requirements.html" title="17.1. Prérequis">Section 17.1</a>. Par ailleurs, consultez
   <a class="xref" href="regress.html" title="Chapitre 33. Tests de régression">Chapitre 33</a> à propos de l'interprétation
   des tests de régression.
  </p><p>
   Les plateformes qui ne sont pas traitées ici n'ont pas de problèmes d'installation
   spécifiques connus.
 </p></div>

### 17\.7\.1\. AIX { id="INSTALLATION-NOTES-AIX" }

<div class="pgContent"><a id="id-1.6.4.11.4.2" class="indexterm"></a><p>
    Pour construire <span class="productname">PostgreSQL</span> à partir des sources
    sur <span class="productname">macOS</span>, vous aurez besoin d'installer les
    outils développeur en ligne de commande d'Apple, ce qui se fait en
    exécutant
</p><pre class="programlisting">
xcode-select --install
</pre><p>
    (notez que cela affichera une fenêtre graphique pour confirmation). Vous
    pouvez aussi installer Xcode.
   </p><p>
    Vous pouvez utiliser GCC ou le compilateur natif d'IBM <code class="command">xlc</code>
    pour construire <span class="productname">PostgreSQL</span> sur
    <span class="productname">AIX</span>.
   </p><p>
    Les versions d'<span class="productname">AIX</span> avant la 7.1 ne sont plus
    testés et supportées par la communauté
    <span class="productname">PostgreSQL</span>.
   </p></div>

#### 17\.7\.1\.1\. Gestion de la mémoire { id="INSTALLATION-NOTES-AIX-MEM-MANAGEMENT" }

<div class="pgContent"><p>
   AIX est particulier dans la façon dont il gère la mémoire. Vous pouvez avoir
   un serveur avec des gigaoctets de mémoire libre, et malgré tout
   avoir des erreurs de mémoire insuffisante ou des erreurs d'espace
   d'adressage quand vous lancez des applications. Un exemple est
   le chargement d'extensions qui échoue avec des erreurs inhabituelles.
   Par exemple, en exécutant en tant que propriétaire de l'installation
   PostgreSQL :
   </p><pre class="screen">
=# CREATE EXTENSION plperl;
ERROR:  could not load library "/opt/dbs/pgsql/lib/plperl.so": A memory address is not in the address space for the process.
   </pre><p>
   En l'exécutant en tant que non-propriétaire, mais dans le groupe propriétaire de
   l'installation PostgreSQL :
   </p><pre class="screen">
=# CREATE EXTENSION plperl;
ERROR:  could not load library "/opt/dbs/pgsql/lib/plperl.so": Bad address
   </pre><p>
   On a un autre exemple avec les erreurs <span class="foreignphrase"><em class="foreignphrase">out of memory</em></span> dans les traces
   du serveur PostgreSQL, avec toutes les allocations de mémoire vers
   256 Mo ou plus qui échouent.
  </p><p>
   La cause générale de ces problèmes est le nombre de bits et le modèle mémoire
   utilisés par le processus serveur. Par défaut, tous les binaires compilés sur
   AIX sont 32 bits. Cela ne dépend pas du matériel ou du noyau en cours
   d'utilisation. Ces processus 32 bits sont limités à 4 Go de mémoire,
   présentée en segments de 256 Mo utilisant un modèle parmi quelques-uns.
   Le modèle par défaut permet moins de 256 Mo dans le tas, comme il partage
   un seul segment avec la pile.
  </p><p>
   Dans le cas de l'exemple <code class="literal">plperl</code> ci-dessus, vérifiez
   votre umask et les droits des binaires de l'installation PostgreSQL.
   Les binaires de l'exemple étaient en 32 bits et installés en mode 750 au lieu
   de 755. En raison de ces droits, seul le propriétaire ou un membre
   du groupe propriétaire peut charger la bibliothèque. Puisqu'il n'est pas
   lisible par tout le monde, le chargeur place l'objet dans le tas du
   processus au lieu d'un segment de mémoire de bibliothèque où il aurait
   été sinon placé.
  </p><p>
   La solution « idéale » est d'utiliser une version
   64-bits de PostgreSQL, mais ce n'est pas toujours pratique, parce
   que les systèmes équipés de processeurs 32 bits peuvent compiler, mais
   pas exécuter, des binaires 64 bits.
  </p><p>
   Si un binaire 32 bits est souhaité, positionnez <code class="symbol">LDR_CNTRL</code>
   à <code class="literal">MAXDATA=0x<em class="replaceable"><code>n</code></em>0000000</code>,
   où 1&lt;=n &lt;= 8 avant de démarrer le serveur PostgreSQL, et essayez
   différentes valeurs et paramètres de <code class="filename">postgresql.conf</code>
   pour trouver une configuration qui fonctionne de façon satisfaisante.
   Cette utilisation de <code class="symbol">LDR_CNTRL</code> notifie à AIX que vous voulez
   que le serveur réserve <code class="symbol">MAXDATA</code> octets pour le tas, alloués
   en segments de 256 Mo. Quand vous avez trouvé une configuration utilisable,
   <code class="command">ldedit</code> peut être utilisé pour modifier les binaires pour
   qu'ils utilisent par défaut la taille de tas désirée. PostgreSQL peut aussi
   être recompilé, en passant à <code class="literal">configure
    LDFLAGS="-Wl,-bmaxdata:0x<em class="replaceable"><code>n</code></em>0000000"</code>
   pour obtenir le même résultat.
  </p><p>
   Pour une compilation en 64 bits, positionnez <code class="envar">OBJECT_MODE</code> à
   64 et passez <code class="literal">CC="gcc -maix64"</code> et
   <code class="literal">LDFLAGS="-Wl,-bbigtoc"</code> à <code class="command">configure</code>.
   (Les options pour <code class="command">xlc</code> pourraient différer.) Si vous omettez
   les exports de <code class="envar">OBJECT_MODE</code>, votre compilation échouera avec
   des erreurs de l'éditeur de liens. Lorsque <code class="envar">OBJECT_MODE</code> est
   positionné, il indique aux outils de compilation d'AIX comme
   <code class="command">ar</code>, <code class="command">as</code> et
   <code class="command">ld</code> quel type de fichiers à manipuler par défaut.
  </p><p>
   Par défaut, de la surallocation d'espace de pagination
   peut se produire. Bien que nous ne l'ayons jamais constaté,
   AIX tuera des processus quand il se trouvera à court de mémoire et
   que la zone surallouée sera accédée. Le comportement le plus proche de
   ceci que nous ayons constaté est l'échec d'un <span class="foreignphrase"><em class="foreignphrase">fork</em></span>, parce que le système
   avait décidé qu'il n'y avait plus de suffisamment de mémoire disponible
   pour un nouveau processus. Comme beaucoup d'autres parties d'AIX,
   la méthode d'allocation de l'espace de pagination et l'arrêt suite à un
   « out-of-memory » sont configurables,
   soit pour le système, soit pour un processus, si cela devient un problème.
  </p></div>

### 17\.7\.2\. Cygwin { id="INSTALLATION-NOTES-CYGWIN" }

<div class="pgContent"><a id="id-1.6.4.11.5.2" class="indexterm"></a><p>
  PostgreSQL peut être compilé avec Cygwin, un environnement similaire à
  Linux pour Windows, mais cette méthode est inférieure à la version native
  Windows (voir <a class="xref" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur Windows">Chapitre 18</a>) et
  faire tourner un serveur sur Cygwin n'est plus recommandé.
 </p><p>
  Quand vous compilez à partir des sources, suivant la procédure
  d'installation de style Unix (c'est-à-dire
  <code class="literal">./configure; make;</code>, etc.),
  notez les différences suivantes spécifiques à Cygwin :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Positionnez le PATH pour utiliser le répertoire binaire Cygwin avant
     celui des utilitaires Windows. Cela évitera des problèmes à
     la compilation.
    </p></li><li class="listitem"><p>
     La  commande <code class="command">adduser</code> n'est pas supportée ; utilisez
     les outils appropriés de gestion d'utilisateurs sous Windows.
     Sinon, sautez cette étape.
    </p></li><li class="listitem"><p>
     La commande <code class="command">su</code> n'est pas supportée ; utilisez ssh
     pour simuler la commande <code class="command">su</code> sous Windows. Sinon, sautez
     cette étape.
    </p></li><li class="listitem"><p>
     <span class="productname">OpenSSL</span> n'est pas supporté.
    </p></li><li class="listitem"><p>
     Démarrez <code class="command">cygserver</code>  pour le support de la mémoire
     partagée.
     Pour cela, entrez la commande <code class="literal">/usr/sbin/cygserver
      &amp;</code>. Ce programme doit fonctionner à chaque fois que
     vous démarrez le serveur PostgreSQL ou que vous initialisez un cluster
     de bases de données (<code class="command">initdb</code>). La configuration par
     défaut de <code class="command">cygserver</code> pourrait nécessiter des changements
     (par exemple, augmenter <code class="symbol">SEMMNS</code>) pour éviter à PostgreSQL
     d'échouer en raison d'un manque de ressources système.
    </p></li><li class="listitem"><p>
     Il se peut que la compilation échoue sur certains systèmes quand
     une locale autre que C est utilisée. Pour résoudre ce problème,
     positionnez la locale à C avec la commande
     <code class="command">export LANG=C.utf8</code> avant de lancer la compilation,
     puis, une fois PostgreSQL installé, repositionnez-là à son ancienne valeur.
    </p></li><li class="listitem"><p>
     Les tests de régression en parallèle (<code class="literal">make check</code>)
     peuvent générer des échecs de tests de régression aléatoires en raison
     d'un dépassement de capacité de la file d'attente de <code class="function">listen()</code>
     qui cause des erreurs de connexion refusée ou des blocages. Vous pouvez
     limiter le nombre de connexions en utilisant la variable de make
     <code class="varname">MAX_CONNECTIONS</code> comme ceci :
     </p><pre class="programlisting">
make MAX_CONNECTIONS=5 check
     </pre><p>
     (Sur certains systèmes, vous pouvez avoir jusqu'à 10 connexions
     simultanées).
    </p></li></ul></div><p>
 </p><p>
  Il est possible d'installer <code class="command">cygserver</code> et le serveur
  PostgreSQL en tant que services Windows NT. Pour plus d'informations sur
  comment le faire, veuillez vous référer au document <code class="filename">README</code>
  inclus avec le paquets binaire PostgreSQL sur Cygwin.
  Il est installé dans le répertoire <code class="filename">/usr/share/doc/Cygwin</code>.
 </p></div>

### 17\.7\.3\. macOS { id="INSTALLATION-NOTES-MACOS" }

<div class="pgContent"><a id="id-1.6.4.11.6.2" class="indexterm"></a><p>
  Sur les versions récentes de <span class="productname">macOS</span>, il est
  nécessaire d'embarquer le chemin <span class="quote">« <span class="quote">sysroot</span> »</span> dans les options
  d'inclusion utilisées pour trouver les fichiers d'en-tête système. Ceci a
  pour résultat la génération d'un script
  <span class="application">configure</span> variant suivant la version du SDK
  utilisée durant <span class="application">configure</span>. Ceci ne devrait pas
  poser de problèmes dans les scénarios simples, mais si vous essayez de
  faire quelque chose comme compiler une extension sur une machine
  différente de celle sur laquelle le code serveur a été compilé, vous
  pouvez avoir besoin de forcer l'utilisation d'un chemin sysroot
  différent. Pour cela, configurez <code class="varname">PG_SYSROOT</code> ainsi
  </p><pre class="programlisting">
make PG_SYSROOT=<em class="replaceable"><code>/desired/path</code></em> all
  </pre><p>
  Pour trouver le chemin approprié sur votre machine, lancez
  </p><pre class="programlisting">
xcrun --show-sdk-path
  </pre><p>
  Notez que compiler une extension en utilisant une version sysroot
  différente de celle utilisée pour compiler le serveur n'est pas
  vraiment recommandée ; dans le pire des cas, cela peut entraîner des
  incohérences d'ABI difficiles à débugger.
 </p><p>
  Vous pouvez aussi sélectionner un chemin sysroot différent de celui par
  défaut lors du <span class="application">configure</span>
  en indiquant <code class="varname">PG_SYSROOT</code> à
  <span class="application">configure</span> :
  </p><pre class="programlisting">
./configure ... PG_SYSROOT=<em class="replaceable"><code>/desired/path</code></em>
  </pre><p>
    Ceci sera principalement utile pour faire de la cross-compilation pour
    d'autres versions de macOS. Il n'y a pas de garantie que les exécutables
    qui vont en résulter fonctionneront sur l'hôte actuel.
   </p><p>
    Pour supprimer les options <code class="option">-isysroot</code>, utilisez
</p><pre class="programlisting">
./configure ... PG_SYSROOT=none
</pre><p>
    (tout nom de chemin non existant fonctionnera). Ceci pourrait être utile
    si vous souhaitez compiler avec un compilateur autre que celui d'Apple,
    mais attention au fait que ce cas n'est ni testé ni supporté par les
    développeurs PostgreSQL.
 </p><p>
  La fonctionnalité <span class="quote">« <span class="quote">System Integrity Protection</span> »</span> (SIP) de
  <span class="productname">macOS</span> casse <code class="literal">make check</code>,
  car elle empêche de transmettre la configuration nécessaire de
  <code class="literal">DYLD_LIBRARY_PATH</code> vers les exécutables en cours de
  tests. Vous pouvez contourner cela en exécutant <code class="literal">make
   install</code> avant <code class="literal">make check</code>. Ceci étant dit, la
  plupart des développeurs Postgres désactivent simplement SIP.
 </p></div>

### 17\.7\.4\. MinGW/Windows Natif { id="INSTALLATION-NOTES-MINGW" }

<div class="pgContent"><a id="id-1.6.4.11.7.2" class="indexterm"></a><p>
  PostgreSQL pour Windows peut être compilé en utilisant MinGW, un environnement
  de compilation similaire à celui disponible sous Unix pour les systèmes d'exploitation
  Microsoft, ou en utilisant la suite de compilation
  <span class="productname">Visual C++</span> de Microsoft.
  La variante de compilation MinGW utilise le système de compilation normal
  décrit dans ce chapitre ; la compilation via Visual C++ fonctionne de
  façon totalement différente, et est décrite dans <a class="xref" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur Windows">Chapitre 18</a>.
 </p><p>
  Le port natif Windows requiert une version 32 ou 64 bits de Windows 2000 ou ultérieurs.
  Les systèmes d'exploitation antérieurs n'ont pas l'infrastructure
  nécessaire (mais Cygwin peut être utilisé pour ceux-ci). MinGW, le système
  de compilation similaire à Unix, et MSYS, une suite d'outils Unix nécessaires
  pour exécuter des scripts shell tels que <code class="command">configure</code>, peuvent
  être téléchargés à partir de <a class="ulink" href="http://www.mingw.org/" target="_top">http://www.mingw.org/</a>. Aucun
  de ces outils n'est nécessaire pour exécuter les binaires générés ;
  ils ne sont nécessaires que pour créer les binaires.
 </p><p>
  Pour compiler les binaires 64 bits avec MinGW, installez l'ensemble d'outils 64 bits à
  partir de <a class="ulink" href="https://mingw-w64.org/" target="_top">https://mingw-w64.org/</a>, ajoutez le répertoire des binaires de MinGW dans
  la variable d'environnement <code class="envar">PATH</code>, et lancez la commande
  <code class="command">configure</code> avec l'option
  <code class="command">--host=x86_64-w64-mingw32</code>.
 </p><p>
  Après que vous avez tout installé, il vous est conseillé de lancer
  <span class="application">psql</span> dans <code class="command">CMD.EXE</code>, car
  la console MSYS a des problèmes de tampons.
 </p></div>

#### 17\.7\.4\.1\. Récupérer des dumps suite aux plantages sous Windows { id="WINDOWS-CRASH-DUMPS" }

<div class="pgContent"><p>
   Si PostgreSQL sous Windows plante, il peut générer des
   <span class="productname">minidumps</span> qui peuvent être utilisés pour dépister la cause du plantage ;
   ils sont semblables aux <span class="foreignphrase"><em class="foreignphrase">core dumps</em></span> d'Unix.
   Vous pouvez lire ces dumps avec
   <span class="productname">Windows Debugger Tools</span> ou avec
   <span class="productname">Visual Studio</span>. Pour permettre la génération des dumps sous Windows, créez un
   sous-répertoire nommé <code class="filename">crashdumps</code>
   dans le répertoire des données du cluster. Ainsi les dumps seront écrits dans ce répertoire
   avec un nom unique généré à partir de l'identifiant du processus planté et du moment du plantage.
  </p></div>

### 17\.7\.5\. Solaris { id="INSTALLATION-NOTES-SOLARIS" }

<div class="pgContent"><a id="id-1.6.4.11.8.2" class="indexterm"></a><p>
  PostgreSQL est bien supporté sous Solaris. Plus le système d'exploitation
  est à jour, moins vous aurez de problèmes.
 </p></div>

#### 17\.7\.5\.1\. Outils requis { id="INSTALLATION-NOTES-SOLARIS-REQ-TOOLS" }

<div class="pgContent"><p>
   Vous pouvez compiler soit avec GCC, soit avec le compilateur de Sun.
   Pour une meilleure optimisation du code, le compilateur de Sun est
   fortement recommandé sur l'architecture SPARC. Si vous utilisez le compilateur de Sun,
   attention à ne pas sélectionner <code class="filename">/usr/ucb/cc</code> ;
   utilisez <code class="filename">/opt/SUNWspro/bin/cc</code>.
  </p><p>
   Vous pouvez télécharger Sun Studio sur <a class="ulink" href="https://www.oracle.com/technetwork/server-storage/solarisstudio/downloads/" target="_top">https://www.oracle.com/technetwork/server-storage/solarisstudio/downloads/</a>.
   De nombreux outils GNU sont intégrés dans Solaris 10, ou sont présents
   sur le Solaris companion CD. Si vous avez besoin des paquets pour des
   versions plus anciennes de Solaris, vous pouvez trouver ces outils sur
   <a class="ulink" href="http://www.sunfreeware.com" target="_top">http://www.sunfreeware.com</a>. Si vous préférez les
   sources, allez sur <a class="ulink" href="https://www.gnu.org/order/ftp.html" target="_top">https://www.gnu.org/order/ftp.html</a>.
  </p></div>

#### 17\.7\.5\.2\. configure se plaint d'un programme de test en échec { id="INSTALLATION-NOTES-SOLARIS-CONFIGURE-COMPLAINS" }

<div class="pgContent"><p>
   Si <code class="command">configure</code> se plaint d'un programme de test en échec,
   il s'agit probablement de l'éditeur de lien à l'exécution qui ne trouve
   pas une bibliothèque, probablement libz, libreadline ou une autre bibliothèque
   non standard telle que libssl. Pour lui indiquer le bon endroit, positionnez
   la variable d'environnement <code class="envar">LDFLAGS</code> sur la ligne de commande
   de <code class="command">configure</code>, par exemple,
   </p><pre class="programlisting">
configure ... LDFLAGS="-R /usr/sfw/lib:/opt/sfw/lib:/usr/local/lib"
   </pre><p>
   Voir la man page de
   <span class="citerefentry"><span class="refentrytitle">ld</span></span>
   pour plus d'informations.
  </p></div>

#### 17\.7\.5\.3\. Compiler pour des performances optimales { id="INSTALLATION-NOTES-SOLARIS-COMP-OPT-PERF" }

<div class="pgContent"><p>
   Sur l'architecture SPARC, Sun Studio est fortement recommandé pour
   la compilation. Essayez d'utiliser l'option d'optimisation
   <code class="option">-xO5</code> pour générer des binaires sensiblement
   plus rapides. N'utilisez pas d'options modifiant le comportement
   des opérations à virgule flottante ni le traitement de
   <code class="varname">errno</code> (par exemple, <code class="option">-fast</code>).
  </p><p>
   Si vous n'avez pas de raison d'utiliser des binaires 64 bits sur SPARC,
   préférez la version 32 bits. Les opérations et
   les binaires 64 bits sont plus lents que les variantes 32 bits. D'un autre
   côté, le code 32 bits sur un processeur de la famille AMD64 n'est pas natif,
   donc le code 32 bits est significativement plus lent sur cette
   famille de processeurs.
  </p></div>

#### 17\.7\.5\.4\. Utiliser DTrace pour tracer PostgreSQL { id="INSTALLATION-NOTES-SOLARIS-USING-DTRACE" }

<div class="pgContent"><p>
   Oui, l'utilisation de DTrace est possible. Voir <a class="xref" href="dynamic-trace.html" title="28.5. Traces dynamiques">Section 28.5</a> pour davantage d'informations.
  </p><p>
   Si vous voyez l'édition de liens de l'exécutable <code class="command">postgres</code>
   échouer avec un message d'erreur similaire à :
   </p><pre class="screen">
Undefined                       first referenced
 symbol                             in file
AbortTransaction                    utils/probes.o
CommitTransaction                   utils/probes.o
ld: fatal: Symbol referencing errors. No output written to postgres
collect2: ld returned 1 exit status
make: *** [postgres] Error 1
   </pre><p>
   l'installation DTrace est trop ancienne pour gérer les sondes dans les
   fonctions statiques. Solaris 10u4 ou plus récent est nécessaire pour
   utiliser DTrace.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="supported-platforms.html" title="17.6. Plateformes supportées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 17.6. Plateformes supportées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/installation-platform-notes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur
  Windows">Chapitre 18. Installation à partir du code source sur
  Windows <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/installation-platform-notes.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/installation.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
