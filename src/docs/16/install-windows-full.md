---
title: "18.1. Construire avec Visual C++ ou le Microsoft Windows SDK"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="install-windows.html">Installation à partir du code source sur
  <span class="productname">Windows</span></a></span> » <span class="breadcrumb-node">Construire avec <span class="productname">Visual C++</span> ou le
   <span class="productname">Microsoft Windows SDK</span></span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/install-windows-full.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur
  Windows"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 18. Installation à partir du code source sur
  Windows</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur
  Windows"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/install-windows-full.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Chapitre 19. Configuration du serveur et mise en place <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 18\.1\. Construire avec <span class="productname">Visual C\+\+</span> ou le <span class="productname">Microsoft Windows SDK</span> { id="INSTALL-WINDOWS-FULL" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-REQUIREMENTS">18.1.1. Prérequis</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-64-BIT">18.1.2. Considérations spéciales pour Windows 64 bits</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-BUILD">18.1.3. Construction</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-CLEAN-INST">18.1.4. Nettoyage et installation</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-REG-TESTS">18.1.5. Exécuter les tests de régression</a></span></dt></dl></div><p>
   PostgreSQL peut être compilés avec la suite de compilation Visual
   C++ de Microsoft. Les compilateurs peuvent être soit <span class="productname">Visual
    Studio</span>, soit <span class="productname">Visual Studio Express</span>
   soit certaines versions du <span class="productname">Microsoft Windows
    SDK</span>. Si vous n'avez pas déjà un environnement
   <span class="productname">Visual Studio</span> en place, le plus simple est
   d'utiliser les compilateurs de <span class="productname">Visual Studio 2026</span>
   ou ceux du <span class="productname">Windows SDK 10</span>,
   tous les deux disponibles en téléchargement libre sur le site de Microsoft.
  </p><p>
   Compiler en 32 bits et 64 bits est possible avec la suite Microsoft
   Compiler. Compiler en 32 bits est possible à l'aide de
   <span class="productname">Visual Studio 2015</span> jusqu'à
   <span class="productname">Visual Studio 2026</span>, ainsi qu'avec les versions
   autonomes Windows SDK, à partir de la version 10.
   Les compilations 64 bits sont supportées avec
   <span class="productname">Microsoft Windows SDK</span> à partir de la
   version 10 ou à partir de <span class="productname">Visual Studio 2015</span>.
   
  </p><p>
   Les outils pour compiler avec <span class="productname">Visual C++</span> ou
   <span class="productname">Platform SDK</span> sont dans le répertoire
   <code class="filename">src\tools\msvc</code>. Lors de la compilation, assurez-vous
   qu'il n'y a pas d'outils de <span class="productname">MinGW</span> ou
   <span class="productname">Cygwin</span> présents dans votre <code class="literal">PATH</code>
   système. Assurez-vous aussi que vous avez tous les outils Visual C++
   requis disponibles dans le <code class="literal">PATH</code>.
   Dans <span class="productname">Visual Studio</span>, lancez le
   <span class="application">Visual Studio Command Prompt</span>. Pour compiler
   une version 64 bits, vous devez utiliser la version 64 bits, et inversement.
   À partir de <span class="productname">Visual Studio 2017</span>,
   ceci peut se faire à partir de la ligne de
   commande en utilisant <code class="command">VsDevCmd.bat</code> (voir
   <code class="command">-help</code> pour les options disponibles et leur valeurs par
   défaut). <code class="command">vsvars32.bat</code> est disponible dans
   <span class="productname">Visual Studio 2015</span> et les versions antérieures
   dans le même but. À partir du <span class="application">Visual Studio Command
    Prompt</span>, vous pouvez modifier l'architecture CPU ciblée, le
   type de compilation, et le système d'exploitation cible grâce à la
   commande <code class="command">vcvarsall.bat</code>. Par exemple,
   <code class="command">vcvarsall.bat x64 10.0.10240.0</code> ciblera Windows 10
   en 64 bits. Voir <code class="command">-help</code> pour les
   autres options de <code class="command">vcvarsall.bat</code>. Toutes les commandes
   doivent être exécutées à partir du répertoire
   <code class="filename">src\tools\msvc</code>.
  </p><p>
   Avant de compiler, vous pouvez créer le fichier
   <code class="filename">config.pl</code> pour y modifier toutes les options de
   configuration nécessaires, ainsi que les chemins utilisés par les
   bibliothèques tierces. La configuration complète est déterminée
   tout d'abord en lisant et en analysant le fichier
   <code class="filename">config_default.pl</code>, puis en appliquant les
   modifications provenant du fichier <code class="filename">config.pl</code>. Par
   exemple, pour indiquer l'emplacement de votre installation de
   <span class="productname">Python</span>, placez la ligne suivante dans
   <code class="filename">config.pl</code> :
   </p><pre class="programlisting">
   $config-&gt;{python} = 'c:\python310';
   </pre><p>
   Vous n'avez besoin de spécifier que les paramètres différents
   de ceux définis dans <code class="filename">config_default.pl</code>.
  </p><p>
   Si vous avez besoin de configurer d'autres variables d'environnement, créez
   un fichier <code class="filename">buildenv.pl</code>, et placez-y les
   commandes souhaitées. Par exemple, pour ajouter le chemin vers bison s'il
   ne se trouve pas dans le <code class="literal">PATH</code>, créez un fichier contenant :
   </p><pre class="programlisting">
   $ENV{PATH}=$ENV{PATH} . ';c:\chemin\vers\bison\bin';
   </pre><p>
  </p><p>
   Pour passer d'autres arguments en ligne de commande à la commande
   de compilation de Visual Studio (msbuild or vcbuild) :
   </p><pre class="programlisting">
$ENV{MSBFLAGS}="/m";
   </pre><p>
  </p></div>

### 18\.1\.1\. Prérequis { id="INSTALL-WINDOWS-FULL-REQUIREMENTS" }

<div class="pgContent"><p>
    Les outils suivants sont requis pour compiler
    <span class="productname">PostgreSQL</span>. Utilisez le fichier
    <code class="filename">config.pl</code> pour indiquer les chemins
    des bibliothèques.

    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><span class="productname">Microsoft Windows SDK</span></span></dt><dd><p>
        Si votre environnement de compilation ne contient pas une version
        supportée du <span class="productname">Microsoft Windows SDK</span>, il est
        recommandé de mettre à jour vers la dernière version supportée
        (actuellement la 10), téléchargeable sur le <a class="ulink" href="https://www.microsoft.com/download/" target="_top">site de Microsoft</a>.
       </p><p>
        Vous devez toujours inclure la partie <span class="application">Windows Headers and
         Libraries</span> du SDK. Si vous installez un
        <span class="productname">Windows SDK</span> incluant les
        <span class="application">Visual C++ Compilers</span>, vous n'avez pas besoin de
        <span class="productname">Visual Studio</span>. Notez que la version 8.0a du
        Windows SDK ne contient plus d'environnement complet de compilation en
        ligne de commande.
       </p></dd><dt><span class="term"><span class="productname">Strawberry Perl</span></span></dt><dd><p>
        Strawberry Perl est requis pour exécuter les scripts de compilation.
        La commande Perl de MinGW et de Cygwin ne fonctionnera pas. Strawberry Perl
        doit aussi être présent dans le <code class="literal">PATH</code>. Ses binaires
        sont téléchargeables à partir du <a class="ulink" href="https://strawberryperl.com" target="_top">site officiel</a> (il faut
        une version 5.14, la distribution standard libre est
        suffisante).
       </p></dd></dl></div><p>
   </p><p>
    Les produits suivants ne sont pas nécessaires pour démarrer, mais sont
    nécessaires pour construire la distribution complète. Utilisez le fichier
    <code class="filename">config.pl</code> pour indiquer les chemins
    des bibliothèques.

    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><span class="productname">Magicsplat TCL</span></span></dt><dd><p>
        Nécessaire pour construire <span class="application">PL/Tcl</span>. Les
        binaires peuvent être téléchargés à partir du <a class="ulink" href="https://www.magicsplat.com/tcl-installer/index.html" target="_top">site
        officiel</a>.
       </p></dd><dt><span class="term"><span class="productname">Bison</span> et
       <span class="productname">Flex</span></span></dt><dd><p>
        <span class="productname">Bison</span> et <span class="productname">Flex</span>
        sont nécessaires pour compiler à partir de Git, mais pas pour
        compiler à partir d'une version distribuée. Seul
        <span class="productname">Bison</span> 2.3 et
        ultérieures fonctionneront. <span class="productname">Flex</span> doit être
        en version 2.5.35 ou supérieure.
       </p><p>
        <span class="productname">Bison</span> et <span class="productname">Flex</span>
        sont inclus dans la suite d'outils <span class="productname">msys</span>,
        disponible à partir de son <a class="ulink" href="http://www.mingw.org/wiki/MSYS" target="_top">site officiel</a>, comme
        partie de la suite de compilation <span class="productname">MinGW</span>.
       </p><p>
        Le répertoire contenant
        <code class="filename">flex.exe</code> et <code class="filename">bison.exe</code>
        devra être ajouté à la
        variable d'environnement <code class="literal">PATH</code> dans <code class="filename">buildenv.pl</code>
        s'il n'y est pas déjà. Dans le cas de MinGW, le répertoire est le
        sous-répertoire <code class="filename">\msys\1.0\bin</code> de votre répertoire
        d'installation de MinGW.
       </p><div class="note"><h3 class="title">Note</h3><p>
         La distribution Bison de GnuWin32 a apparemment un bug menant à un
         dysfonctionnement de Bison s'il est installé dans un répertoire
         dont le nom contient des espaces, tel que l'emplacement par défaut
         dans les installations en anglais : <code class="filename">C:\Program
          Files\GnuWin32</code>. Installez-le donc plutôt dans
         <code class="filename">C:\GnuWin32</code>, ou utilisez le chemin court NTFS de
         GnuWin32 dans votre variable d'environnement PATH (par exemple
         <code class="filename">C:\PROGRA~1\GnuWin32</code>).
        </p></div></dd><dt><span class="term"><span class="productname">Diff</span></span></dt><dd><p>
        Diff est nécessaire pour exécuter les tests de régression, et peut
        être téléchargé à partir de la <a class="ulink" href="http://gnuwin32.sourceforge.net" target="_top">page du projet gnuwin32 sur
         Sourceforge</a>.
       </p></dd><dt><span class="term"><span class="productname">Gettext</span></span></dt><dd><p>
        Gettext est requis pour construire le support des langues (NLS), et
        peut être téléchargé à partir de la <a class="ulink" href="http://gnuwin32.sourceforge.net" target="_top">page du projet gnuwin32 sur
         Sourceforge</a>. Notez que les binaires, dépendances et
        fichiers d'en-tête sont tous nécessaires.
       </p></dd><dt><span class="term"><span class="productname">MIT Kerberos</span></span></dt><dd><p>
        Requis pour le support de l'authentification GSSAPI. MIT Kerberos est
        téléchargeable sur le <a class="ulink" href="https://web.mit.edu/Kerberos/dist/index.html" target="_top">site du MIT</a>.
       </p></dd><dt><span class="term"><span class="productname">libxml2</span> et
       <span class="productname">libxslt</span></span></dt><dd><p>
        Nécessaire pour le support du XML. Les binaires sont disponibles sur
        <a class="ulink" href="https://zlatkovic.com/pub/libxml" target="_top">
         zlatkovic.com</a> et les sources sur le <a class="ulink" href="http://xmlsoft.org" target="_top">xmlsoft.org</a>. Notez que libxml2
        nécessite iconv, disponible sur le même site.
       </p></dd><dt><span class="term"><span class="productname">LZ4</span></span></dt><dd><p>
       Nécessaire pour la méthode de compression <span class="productname">LZ4</span>.
       Binaires et sources peuvent être téléchargés depuis
       <a class="ulink" href="https://github.com/lz4/lz4/releases" target="_top">https://github.com/lz4/lz4/releases</a>.
      </p></dd><dt><span class="term"><span class="productname">Zstandard</span></span></dt><dd><p>
       Requis pour la méthode de compression <span class="productname">Zstandard</span>.
       Binaires et sources peuvent être téléchargés depuis
       <a class="ulink" href="https://github.com/facebook/zstd/releases" target="_top">https://github.com/facebook/zstd/releases</a>.
      </p></dd><dt><span class="term"><span class="productname">OpenSSL</span></span></dt><dd><p>
        Nécessaire pour le support de SSL. Les binaires peuvent être téléchargés à
        partir de <a class="ulink" href="https://slproweb.com/products/Win32OpenSSL.html" target="_top">slproweb.com</a>,
        ou les sources à partir de <a class="ulink" href="https://www.openssl.org" target="_top">openssl.org</a>.
       </p></dd><dt><span class="term"><span class="productname">ossp-uuid</span></span></dt><dd><p>
        Nécessaire pour le support d'UUID-OSSP (seulement en contrib). Les sources
        peuvent être récupérées sur <a class="ulink" href="http://www.ossp.org/pkg/lib/uuid/" target="_top">ossp.org</a>.
       </p></dd><dt><span class="term"><span class="productname">Python</span></span></dt><dd><p>
        Nécessaire pour la compilation de <span class="application">PL/Python</span>.
        Les binaires sont téléchargeables sur <a class="ulink" href="https://www.python.org" target="_top">python.org</a>.
       </p></dd><dt><span class="term"><span class="productname">zlib</span></span></dt><dd><p>
        Nécessaire pour le support de la compression dans
        <span class="application">pg_dump</span> et
        <span class="application">pg_restore</span>. Les binaires sont disponibles sur
        le <a class="ulink" href="https://www.zlib.net" target="_top">site officiel</a>.
       </p></dd></dl></div><p>
   </p></div>

### 18\.1\.2\. Considérations spéciales pour Windows 64 bits { id="INSTALL-WINDOWS-FULL-64-BIT" }

<div class="pgContent"><p>
    PostgreSQL ne peut être compilé pour l'architecture x64 que sur un Windows 64
    bits.
   </p><p>
    Le mélange de versions 32 bits et de versions 64 bits dans le même répertoire
    de compilation n'est pas supporté. Le système de compilation détecte
    automatiquement si l'environnement est 32 bits ou 64 bits, et compile
    PostgreSQL en accord. Pour cette raison, il est important de démarrer
    la  bonne invite de commande avant de lancer la compilation.
   </p><p>
    Pour utiliser une bibliothèque tierce côté serveur, comme
    <span class="productname">Python</span> ou <span class="productname">OpenSSL</span>,
    cette bibliothèque <span class="emphasis"><em>doit</em></span> aussi être en 64 bits. Il n'y
    a pas de support pour le chargement d'une bibliothèque 32 bits sur un
    serveur 64 bits. Plusieurs bibliothèques de tierce partie que PostgreSQL
    supporte ne sont disponibles qu'en version 32 bits, auquel cas elles ne
    peuvent pas être utilisées avec un serveur PostgreSQL 64 bits.
   </p></div>

### 18\.1\.3\. Construction { id="INSTALL-WINDOWS-FULL-BUILD" }

<div class="pgContent"><p>
    Pour compiler tout PostgreSQL dans la configuration publiée (par défaut), exécutez
    la commande :
    </p><pre class="screen"><strong class="userinput"><code>build</code></strong></pre><p>
    Pour construire tout PostgreSQL dans la configuration de débogage,
    exécutez :
    </p><pre class="screen"><strong class="userinput"><code>build DEBUG</code></strong></pre><p>
    Pour construire un seul projet, par exemple psql, exécutez l'une des deux
    commandes ci-dessous, suivant que vous souhaitez la configuration par
    défaut ou celle de débogage :
    </p><pre class="screen">
     <strong class="userinput"><code>build psql</code></strong>
     <strong class="userinput"><code>build DEBUG psql</code></strong>
    </pre><p>
    Pour modifier la configuration de compilation par défaut, placez ce qui
    suit dans le fichier <code class="filename">buildenv.pl</code> :
    </p><pre class="programlisting">
$ENV{CONFIG}="Debug";
    </pre><p>
   </p><p>
    Il est aussi possible de compiler à partir de l'interface graphique de Visual
    Studio. Dans ce cas, vous devez exécuter :
    </p><pre class="screen"><strong class="userinput"><code>perl mkvcbuild.pl</code></strong></pre><p>
    à partir de l'invite, puis ouvrir le fichier
    <code class="filename">pgsql.sln</code> généré (dans le répertoire racine des
    sources) dans Visual Studio.
   </p></div>

### 18\.1\.4\. Nettoyage et installation { id="INSTALL-WINDOWS-FULL-CLEAN-INST" }

<div class="pgContent"><p>
    La plupart du temps, la récupération automatique des dépendances dans
    Visual Studio prendra en charge les fichiers modifiés. Mais, s'il y a eu
    trop de modifications, il peut y avoir besoin de nettoyer
    l'installation. Pour cela, exécutez simplement la commande
    <code class="filename">clean.bat</code>, qui nettoiera automatiquement tous les fichiers
    générés. Vous pouvez aussi l'exécuter avec le paramètre
    <em class="parameter"><code>dist</code></em>, auquel cas elle se comporte comme
    <strong class="userinput"><code>make distclean</code></strong>, et supprime aussi les fichiers flex/bison.
   </p><p>
    Par défaut, tous les fichiers sont écrits dans un sous-répertoire de
    <code class="filename">debug</code> ou <code class="filename">release</code>. Pour installer
    ces fichiers en utilisant les emplacements standards, et pour générer aussi
    les fichiers nécessaire à l'installation et l'utilisation de la base de données,
    exécutez la commande :
    </p><pre class="screen"><strong class="userinput"><code>install c:\destination\directory</code></strong></pre><p>
   </p><p>
    Si vous voulez seulement installer les applications clientes et les
    bibliothèques, vous pouvez utiliser ces commandes :
    </p><pre class="screen"><strong class="userinput"><code>install c:\destination\directory client</code></strong></pre><p>
   </p></div>

### 18\.1\.5\. Exécuter les tests de régression { id="INSTALL-WINDOWS-FULL-REG-TESTS" }

<div class="pgContent"><p>
    Pour exécuter les tests de régression, assurez-vous que vous avez terminé
    la construction de toutes les parties requises. Ensuite, assurez-vous que
    les DLL nécessaires au chargement de toutes les parties du système (comme
    les DLL Perl et Python pour les langages de procédure) sont présentes dans
    le chemin système. Dans le cas contraire, configurez-les dans le fichier
    <code class="filename">buildenv.pl</code>. Pour lancer les tests, exécutez une des
    commandes suivantes à partir du répertoire
    <code class="filename">src\tools\msvc</code> :
    </p><pre class="screen">
     <strong class="userinput"><code>vcregress check</code></strong>
     <strong class="userinput"><code>vcregress installcheck</code></strong>
     <strong class="userinput"><code>vcregress plcheck</code></strong>
     <strong class="userinput"><code>vcregress contribcheck</code></strong>
     <strong class="userinput"><code>vcregress modulescheck</code></strong>
     <strong class="userinput"><code>vcregress ecpgcheck</code></strong>
     <strong class="userinput"><code>vcregress isolationcheck</code></strong>
     <strong class="userinput"><code>vcregress bincheck</code></strong>
     <strong class="userinput"><code>vcregress recoverycheck</code></strong>
     <strong class="userinput"><code>vcregress taptest</code></strong>
    </pre><p>
    Pour modifier la planification utilisée (en parallèle par défaut),
    ajoutez-la à la ligne de commande, comme :
    </p><pre class="screen"><strong class="userinput"><code>vcregress check serial</code></strong></pre><p>

    <code class="command">vcregress taptest</code> peut être utilisé pour exécuter les
    tests TAP d'un répertoire cible comme :

    </p><pre class="screen"><strong class="userinput"><code>vcregress taptest src\bin\initdb\</code></strong></pre><p>

    Pour plus d'informations sur les tests de régression, voir <a class="xref" href="regress.html" title="Chapitre 33. Tests de régression">Chapitre 33</a>.
   </p><p>
    Les tests de régression des programmes clients, avec
    <code class="command">vcregress bincheck</code>, sur les tests de restauration,
    avec <code class="command">vcregress recoverycheck</code> ou sur les tests TAP
    avec <code class="command">vcregress taptest</code>,
    nécessitent l'installation d'un module Perl supplémentaire :
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><span class="productname">IPC::Run</span></span></dt><dd><p>
        Au moment où ces lignes sont écrites, <code class="literal">IPC::Run</code>
        n'est pas inclus dans l'installation de ActiveState Perl,
        ni dans la bibliothèque ActiveState Perl Package Manager (PPM). Pour
        l'installer, téléchargez l'archive source
        <code class="filename">IPC-Run-&lt;version&gt;.tar.gz</code> à partir du
        <acronym class="acronym">CPAN</acronym>, et
        décompressez-la. Modifiez le fichier <code class="filename">buildenv.pl</code> en
        ajoutant une variable PERL5LIB pointant vers le sous-répertoire
        <code class="filename">lib</code> des fichiers extraits de l'archive. Par
        exemple :
</p><pre class="programlisting">$ENV{PERL5LIB}=$ENV{PERL5LIB} . ';c:\IPC-Run-0.94\lib';</pre><p>
     </p></dd></dl></div><p>
  </p><p>
   Les tests TAP lancés par <code class="command">vcregress</code>) supportent les
   variables d'environnement <code class="varname">PROVE_TESTS</code>, étendues
   automatiquement selon le modèle donné, et <code class="varname">PROVE_FLAGS</code>.
   Elles peuvent être mises en place dans un terminal Windows,
   avant de lancer <code class="command">vcregress</code> :
</p></div>

```sql
set PROVE_FLAGS=--timer --jobs 2
set PROVE_TESTS=t/020*.pl t/010*.pl
```

<div class="pgContent"><p>
   Il est possible de placer ces paramètres dans
   <code class="filename">buildenv.pl</code> :
</p><pre class="programlisting">
$ENV{PROVE_FLAGS}='--timer --jobs 2'
$ENV{PROVE_TESTS}='t/020*.pl t/010*.pl'
</pre><p>
  </p><p>
   De plus, le comportement des tests TAP peut être contrôlé par un ensemble
   de variables d'environnement, voir <a class="xref" href="regress-tap.html#REGRESS-TAP-VARS" title="33.4.1. Variables d'environnement">Section 33.4.1</a>.
  </p><p>
   Certains des tests TAP dépendent d'un ensemble de commandes externes qui
   pourraient, en option, déclencher des tests de trigger en relation.  Chacune
   de ces variables peuvent être initialisées ou désinitialisées dans le fichier
   <code class="filename">buildenv.pl</code> :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="varname">GZIP_PROGRAM</code></span></dt><dd><p>
      Chemin vers une commande <span class="application">gzip</span>. La valeur par
      défaut est <code class="literal">gzip</code>, qui cherchera une commande de ce nom
      dans le <code class="varname">PATH</code> configuré.
     </p></dd><dt><span class="term"><code class="varname">LZ4</code></span></dt><dd><p>
      Chemin vers une commande <span class="application">lz4</span>. La valeur par
      défaut est <code class="literal">lz4</code>, qui cherchera une commande de ce nom
      dans le <code class="varname">PATH</code> configuré.
     </p></dd><dt><span class="term"><code class="varname">OPENSSL</code></span></dt><dd><p>
      Chemin vers une commande <span class="application">openssl</span>. La valeur
      par défaut est <code class="literal">openssl</code>, qui recherchera une commande
      de ce nom dans le <code class="envar">PATH</code> configuré.
     </p></dd><dt><span class="term"><code class="varname">TAR</code></span></dt><dd><p>
      Chemin vers une commande <span class="application">tar</span>. La valeur par
      défaut est <code class="literal">tar</code>, qui cherchera une commande de ce nom
      dans le <code class="varname">PATH</code> configuré.
     </p></dd><dt><span class="term"><code class="varname">ZSTD</code></span></dt><dd><p>
      Chemin vers une commande <span class="application">zstd</span>. La valeur par
      défaut est <code class="literal">zstd</code>, qui cherchera une commande de ce nom
      dans <code class="envar">PATH</code> configuré.
     </p></dd></dl></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur
  Windows"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 18. Installation à partir du code source sur
  Windows</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="install-windows.html" title="Chapitre 18. Installation à partir du code source sur
  Windows"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/install-windows-full.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Chapitre 19. Configuration du serveur et mise en place <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/install-windows-full.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li></ul></div></div>
