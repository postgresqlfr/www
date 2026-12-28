---
title: "17.7. Notes spécifiques à des plateformes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Notes spécifiques à des plateformes</span><div class="supported-versions">Supported Versions: <a href="../18/installation-platform-notes.html">18</a> / <strong>17</strong> / <a href="../16/installation-platform-notes.html">16</a> / <a href="../15/installation-platform-notes.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="supported-platforms.html" title="17.6. Plateformes supportées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 17.6. Plateformes supportées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/installation-platform-notes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place">Chapitre 18. Configuration du serveur et mise en place <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 17\.7\. Notes spécifiques à des plateformes { id="INSTALLATION-PLATFORM-NOTES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-CYGWIN">17.7.1. Cygwin</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-MACOS">17.7.2. macOS</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-MINGW">17.7.3. MinGW</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-SOLARIS">17.7.4. Solaris</a></span></dt><dt><span class="sect2"><a href="installation-platform-notes.html#INSTALLATION-NOTES-VISUAL-STUDIO">17.7.5. Visual Studio</a></span></dt></dl></div><p>
   Cette section documente des problèmes spécifiques additionnels liés à des
   plateformes, en ce qui concerne l'installation et le paramétrage de PostgreSQL.
   Assurez-vous de lire aussi les instructions d'installation, et en particulier
   <a class="xref" href="install-requirements.html" title="17.1. Prérequis">Section 17.1</a>. Par ailleurs, consultez
   <a class="xref" href="regress.html" title="Chapitre 31. Tests de régression">Chapitre 31</a> à propos de l'interprétation
   des tests de régression.
  </p><p>
   Les plateformes qui ne sont pas traitées ici n'ont pas de problèmes d'installation
   spécifiques connus.
 </p></div>

### 17\.7\.1\. Cygwin { id="INSTALLATION-NOTES-CYGWIN" }

<div class="pgContent"><a id="id-1.6.4.10.4.2" class="indexterm"></a><p>
  PostgreSQL peut être compilé avec Cygwin, un environnement similaire à
  Linux pour Windows, mais cette méthode est inférieure à la version native
  Windows et exécuter un serveur sur Cygwin n'est plus recommandé.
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

### 17\.7\.2\. macOS { id="INSTALLATION-NOTES-MACOS" }

<div class="pgContent"><a id="id-1.6.4.10.5.2" class="indexterm"></a><p>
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

### 17\.7\.3\. MinGW { id="INSTALLATION-NOTES-MINGW" }

<div class="pgContent"><a id="id-1.6.4.10.6.2" class="indexterm"></a><p>
  PostgreSQL pour Windows peut être compilé en utilisant MinGW, un environnement
  de compilation similaire à celui disponible sous Unix pour les systèmes d'exploitation
  Microsoft.
  La variante de compilation MinGW utilise le système de compilation normal
  décrit dans ce chapitre.
 </p><p>
  MinGW, le système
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

#### 17\.7\.3\.1\. Récupérer des dumps suite aux plantages { id="MINGW-CRASH-DUMPS" }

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

### 17\.7\.4\. Solaris { id="INSTALLATION-NOTES-SOLARIS" }

<div class="pgContent"><a id="id-1.6.4.10.7.2" class="indexterm"></a><p>
  PostgreSQL est bien supporté sous Solaris. Plus le système d'exploitation
  est à jour, moins vous aurez de problèmes.
 </p></div>

#### 17\.7\.4\.1\. Outils requis { id="INSTALLATION-NOTES-SOLARIS-REQ-TOOLS" }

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

#### 17\.7\.4\.2\. configure se plaint d'un programme de test en échec { id="INSTALLATION-NOTES-SOLARIS-CONFIGURE-COMPLAINS" }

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

#### 17\.7\.4\.3\. Compiler pour des performances optimales { id="INSTALLATION-NOTES-SOLARIS-COMP-OPT-PERF" }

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

#### 17\.7\.4\.4\. Utiliser DTrace pour tracer PostgreSQL { id="INSTALLATION-NOTES-SOLARIS-USING-DTRACE" }

<div class="pgContent"><p>
   Oui, l'utilisation de DTrace est possible. Voir <a class="xref" href="dynamic-trace.html" title="27.5. Traces dynamiques">Section 27.5</a> pour davantage d'informations.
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
  </p></div>

### 17\.7\.5\. Visual Studio { id="INSTALLATION-NOTES-VISUAL-STUDIO" }

<div class="pgContent"><a id="id-1.6.4.10.8.2" class="indexterm"></a><p>
    Il est recommandé que les utilisateurs téléchargent la version binaire pour
    Windows, disponible sous la forme d'un installeur graphique à partir du
    site <span class="productname">PostgreSQL</span> sur
    <a class="ulink" href="https://www.postgresql.org/download/" target="_top">https://www.postgresql.org/download/</a>. Construire à
    partir des sources est principalement utilisé par les personnes développant
    le moteur <span class="productname">PostgreSQL</span> ou des extensions.
   </p><p>
    PostgreSQL pour Windows avec Visual Studio peut être construit avec meson,
    comme décrit dans <a class="xref" href="install-meson.html" title="17.4. Compilation et installation avec Meson">Section 17.4</a>. Le port natif nécessite
    une version 32 ou 64 bits de Windows 10 (ou une version ultérieure).
   </p><p>
    Les constructions natives de <span class="application">psql</span> n'acceptent
    pas l'édition de la ligne de commande. La construction
    <span class="productname">Cygwin</span> accepte l'édition en ligne de commande,
    donc elle doit être utilisée quand psql est nécessaire pour une utilisation
    interactive sur <span class="productname">Windows</span>.
   </p><p>
    PostgreSQL peut être construit avec la suite de compilateur Visual C++ de
    Microsoft. Ces compilateurs peuvent venir de These compilers can be either
    from <span class="productname">Visual Studio</span>, <span class="productname">Visual Studio
    Express</span> ou certaines versions du <span class="productname">Microsoft
    Windows SDK</span>. Si vous n'avez pas déjà un environnement
    <span class="productname">Visual Studio</span> de configuré, le plus simple
    revient à utiliser les compilateurs de <span class="productname">Visual Studio
    2022</span> ou ceux du <span class="productname">Windows SDK 10</span>,
    qui sont tous les deux disponibles sous la forme de téléchargement gratuit
    sur le site de Microsoft.
   </p><p>
    Des constructions 32 bits et 64 bits sont possibles avec la suite Microsoft
    Compiler. Les constructions 32 bits de PostgreSQL sont possibles de
    <span class="productname">Visual Studio 2015</span> à <span class="productname">Visual Studio
    2022</span>, ainsi qu'avec la version autonome du Windows SDK,
    versions 10 et supérieures. Les constructions 64 bits sont possibles avec
    <span class="productname">Microsoft Windows SDK</span> version 10 et ultérieur ou
    <span class="productname">Visual Studio 2015</span> et ultérieur.
    
   </p><p>
    Si votre environnement de construction ne vient pas avec une version
    supportée du <span class="productname">Microsoft Windows SDK</span>, il est
    recommendé de metre à jour vers la dernière version (actuellement la 10),
    disponible en téléchargement à partir de <a class="ulink" href="https://www.microsoft.com/download" target="_top">https://www.microsoft.com/download</a>.
   </p><p>
    Vous devez toujours inclure la partie <span class="application">Windows Headers and
    Libraries</span> du SDK. Si vous installez un <span class="productname">Windows
    SDK</span> incluant <span class="application">Visual C++ Compilers</span>,
    vous n'avez pas besoin de <span class="productname">Visual Studio</span> pour le
    construire. Notez qu'à partir de la version 8.0a, le Windows SDK n'apporte
    plus un environnement complet en ligne de commande.
   </p></div>

#### 17\.7\.5\.1\. Prérequis { id="WINDOWS-REQUIREMENTS" }

<div class="pgContent"><p>
     Les produits supplémentaires suivants sont requis pour construire
     <span class="productname">PostgreSQL</span> sur Windows.

     </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><span class="productname">Strawberry Perl</span></span></dt><dd><p>
        Strawberry Perl est requis pour exécuter les scripts de génération de
        la construction. MinGW ou Cygwin Perl ne fonctionneront pas. Il doit
        être en plus présent dans le PATH. Les binaires sont téléchargeables à
        partir de
        <a class="ulink" href="https://strawberryperl.com" target="_top">https://strawberryperl.com</a>.
       </p></dd><dt><span class="term"><span class="productname">Bison</span> et
        <span class="productname">Flex</span></span></dt><dd><p>
        <span class="productname">Bison</span> et <span class="productname">Flex</span> sont
        requis. Seules les versions 2.3 et ultérieures de
        <span class="productname">Bison</span> fonctionneront.
        <span class="productname">Flex</span> doit être en version 2.5.35 ou ultérieur.
       </p><p>
        <span class="productname">Bison</span> et <span class="productname">Flex</span> sont
        inclus dans la suite d'outils <span class="productname">msys</span>, disponible
        à partir de <a class="ulink" href="http://www.mingw.org/wiki/MSYS" target="_top">http://www.mingw.org/wiki/MSYS</a> dans
        la suite de compilation <span class="productname">MinGW</span>.
       </p><p>
        Vous aurez besoin d'ajouter le répertoire contenant
        <code class="filename">flex.exe</code> et <code class="filename">bison.exe</code> à la
        variable d'environnement. Dans le cas de MinGW, ce répertoire correspond
        au sous-répertoire <code class="filename">\msys\1.0\bin</code> de votre répertoire
        d'installation MinGW.
       </p><div class="note"><h3 class="title">Note</h3><p>
          La distribution Bison de GnuWin32 semble avoir un bug qui ne permet
          pas à Bison de fonctionner correctement quand il est installé dans
          un répertoire dont le nom contient des espaces, par exemple avec
          l'emplacement par défaut sur les installations en anglais
          <code class="filename">C:\Program Files\GnuWin32</code>. Pensez à l'installer
          dans <code class="filename">C:\GnuWin32</code> ou utilisez le chemin court
          NTFS dans la configuration de votre variable d'environnement PATH
          (c'est-à-dire <code class="filename">C:\PROGRA~1\GnuWin32</code>).
         </p></div></dd></dl></div><p>
    </p><p>
     Les produits supplémentaires suivants ne sont pas requis pour commencer
     mais ils sont requis pour construire le paquet complet.

     </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><span class="productname">Magicsplat Tcl</span></span></dt><dd><p>
        Requis pour construire <span class="application">PL/Tcl</span>.
        Les binaires peuvent être téléchargés à partir du
        <a class="ulink" href="https://www.magicsplat.com/tcl-installer/index.html" target="_top">site
        officiel</a>.
       </p></dd><dt><span class="term"><span class="productname">Diff</span></span></dt><dd><p>
        Diff est requis pour exécuter les tests de régression et peut être
        téléchargé à partir de <a class="ulink" href="http://gnuwin32.sourceforge.net" target="_top">http://gnuwin32.sourceforge.net</a>.
       </p></dd><dt><span class="term"><span class="productname">Gettext</span></span></dt><dd><p>
        Gettext est requis pour construire avec le support de NLS, et
        peut être téléchargé à partir de <a class="ulink" href="http://gnuwin32.sourceforge.net" target="_top">http://gnuwin32.sourceforge.net</a>. Notez que les binaires,
        dépendances et fichiers développeur sont tous nécessaires.
       </p></dd><dt><span class="term"><span class="productname">MIT Kerberos</span></span></dt><dd><p>
        Requis pour le support de l'authentification GSSAPI. MIT Kerberos peut
        être téléchargé à partir de
        <a class="ulink" href="https://web.mit.edu/Kerberos/dist/index.html" target="_top">https://web.mit.edu/Kerberos/dist/index.html</a>.
       </p></dd><dt><span class="term"><span class="productname">libxml2</span> et
        <span class="productname">libxslt</span></span></dt><dd><p>
        Requis pour le support de XML. Les binaires peuvent être téléchargées
        à partir de <a class="ulink" href="https://zlatkovic.com/pub/libxml" target="_top">https://zlatkovic.com/pub/libxml</a> et les sources à partir
        de <a class="ulink" href="http://xmlsoft.org" target="_top">http://xmlsoft.org</a>. Notez que libxml2 requiert
        iconv, qui est disponible à partir du même emplacement de téléchargement.
       </p></dd><dt><span class="term"><span class="productname">LZ4</span></span></dt><dd><p>
        Requis pour accepter la compression <span class="productname">LZ4</span>.
        Les binaires et les sources peuvent être téléchargés à partir de
        <a class="ulink" href="https://github.com/lz4/lz4/releases" target="_top">https://github.com/lz4/lz4/releases</a>.
       </p></dd><dt><span class="term"><span class="productname">Zstandard</span></span></dt><dd><p>
        Requis pour accepter la compression <span class="productname">Zstandard</span>.
        Les binaires et les sources peuvent être téléchargés à partir de
        <a class="ulink" href="https://github.com/facebook/zstd/releases" target="_top">https://github.com/facebook/zstd/releases</a>.
       </p></dd><dt><span class="term"><span class="productname">OpenSSL</span></span></dt><dd><p>
        Requis pour le support de SSL. Les binaires et peuvent être téléchargés
        à partir de <a class="ulink" href="https://slproweb.com/products/Win32OpenSSL.html" target="_top">https://slproweb.com/products/Win32OpenSSL.html</a> alors que
        les sources sont disponibles sur <a class="ulink" href="https://www.openssl.org" target="_top">https://www.openssl.org</a>.
       </p></dd><dt><span class="term"><span class="productname">ossp-uuid</span></span></dt><dd><p>
        Requis pour le support de UUID-OSSP (uniquement pour le module contrib).
        Les sources peuvent être téléchargés à partir de
        <a class="ulink" href="http://www.ossp.org/pkg/lib/uuid/" target="_top">http://www.ossp.org/pkg/lib/uuid/</a>.
       </p></dd><dt><span class="term"><span class="productname">Python</span></span></dt><dd><p>
        Requis pour construire <span class="application">PL/Python</span>. Les
        binaires peuvent être téléchargés à partir de <a class="ulink" href="https://www.python.org" target="_top">https://www.python.org</a>.
       </p></dd><dt><span class="term"><span class="productname">zlib</span></span></dt><dd><p>
        Requis pour le support de la compression dans
        <span class="application">pg_dump</span> et
        <span class="application">pg_restore</span>. Les binaires peuvent être
        téléchargés à partir de <a class="ulink" href="https://www.zlib.net" target="_top">https://www.zlib.net</a>.
       </p></dd></dl></div><p>
    </p></div>

#### 17\.7\.5\.2\. Considérations spéciales pour Windows 64 bits { id="INSTALL-WINDOWS-FULL-64-BIT" }

<div class="pgContent"><p>
     PostgreSQL pourra seulement être construit pour l'architecture x64 sur un
     Windows 64 bits.
    </p><p>
     Mixer les versions 32 et 64 bits dans le même arbre de construction n'est
     pas supporté. Le système de construction détectera automatiquement s'il
     fonctionne sur un environnement 32 ou 64 bits, et construira PostgreSQL
     suivant cela. Pour cette raison, il est important de lancer la bonne invite
     de commande avant de lancer la construction.
    </p><p>
     Pour utiliser une bibliothèque tierce côté serveur, comme
     <span class="productname">Python</span> ou
     <span class="productname">OpenSSL</span>, cette bibliothèque
     <span class="emphasis"><em>doit</em></span> aussi être en 64 bits. Il n'est pas possible de
     charger une bibliothèque 32 bits sur un serveur 64 bits. Certaines
     bibliothèquestierces pourraient être uniquement disponibles en version 32
     bits, auquel cas elles ne pourront pas être utilisées avec un PostgreSQL
     64 bits.
    </p></div>

#### 17\.7\.5\.3\. Récupérer les dumps de crash { id="WINDOWS-CRASH-DUMPS" }

<div class="pgContent"><p>
     Si PostgreSQL sur Windows s'arrête brutalement, il peut générer des
     <span class="productname">minidumps</span> qui peuvent être utilisés pour
     trouver la cause du crash, tout comme les <span class="foreignphrase"><em class="foreignphrase">core
     dumps</em></span> sous Unix. Ces <span class="foreignphrase"><em class="foreignphrase">dumps</em></span>
     peuvent être lus en utilisant <span class="productname">Windows Debugger
     Tools</span> ou <span class="productname">Visual Studio</span>. Pour
     activer la génération de <span class="foreignphrase"><em class="foreignphrase">dumps</em></span> sous
     Windows, créez un sous-répertoire nommé <code class="filename">crashdumps</code>
     dans le répertoire de données principal de l'instance. Les
     <span class="foreignphrase"><em class="foreignphrase">dumps</em></span> seront alors écrits dans ce
     répertoire avec un nom unique basé sur l'identifiant du processus qui
     s'est arrếté brutalement et l'heure de l'arrêt.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="supported-platforms.html" title="17.6. Plateformes supportées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 17.6. Plateformes supportées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/installation-platform-notes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place">Chapitre 18. Configuration du serveur et mise en place <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/installation-platform-notes.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/installation.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
