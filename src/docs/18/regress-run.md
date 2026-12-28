---
title: "31.1. Lancer les tests"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Lancer les tests</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/regress-run.html">17</a> / <a href="../16/regress-run.html">16</a> / <a href="../15/regress-run.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 31. Tests de régression</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/regress-run.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-evaluation.html" title="31.2. Évaluation des tests">31.2. Évaluation des tests <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 31\.1\. Lancer les tests { id="REGRESS-RUN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="regress-run.html#REGRESS-RUN-TEMP-INST">31.1.1. Exécuter les tests sur une installation temporaire</a></span></dt><dt><span class="sect2"><a href="regress-run.html#REGRESS-RUN-EXISTING-INST">31.1.2. Exécuter les tests sur une installation existante</a></span></dt><dt><span class="sect2"><a href="regress-run.html#REGRESS-ADDITIONAL">31.1.3. Suites supplémentaires de tests</a></span></dt><dt><span class="sect2"><a href="regress-run.html#REGRESS-RUN-LOCALE">31.1.4. Locale et encodage</a></span></dt><dt><span class="sect2"><a href="regress-run.html#REGRESS-RUN-CUSTOM-SETTINGS">31.1.5. Paramétrages personnalisés du serveur</a></span></dt><dt><span class="sect2"><a href="regress-run.html#REGRESS-RUN-EXTRA-TESTS">31.1.6. Tests supplémentaires</a></span></dt></dl></div><p>
   Les tests de régression peuvent être lancés sur un serveur déjà installé et
   fonctionnel ou en utilisant une installation temporaire à l'intérieur du
   répertoire de construction. De plus, ils peuvent être lancés en mode
   <span class="quote">« <span class="quote">parallèle</span> »</span> ou en mode <span class="quote">« <span class="quote">séquentiel</span> »</span>. Le mode
   séquentiel lance les scripts de test en série, alors que le mode
   parallèle lance plusieurs processus serveur pour paralléliser l'exécution des
   groupes de tests. Les tests parallèles permettent de s'assurer du
   bon fonctionnement des communications interprocessus et du verrouillage.
   Certains tests peuvent être exécutés séquentiellement même dans le mode
   <span class="quote">« <span class="quote">parallel</span> »</span> dans le cas où c'est nécessaire pour le test.
  </p></div>

### 31\.1\.1\. Exécuter les tests sur une installation temporaire { id="REGRESS-RUN-TEMP-INST" }

<div class="pgContent"><p>
    Pour lancer les tests de régression en parallèle après la construction, mais avant l'installation,
    il suffit de saisir
    </p><pre class="screen">make check</pre><p>
    dans le répertoire de premier niveau (on peut aussi se placer dans le
    répertoire <code class="filename">src/test/regress</code> et y lancer la commande).
    Les tests exécutés en parallèle sont préfixés avec <span class="quote">« <span class="quote">+</span> »</span>, et les
    tests exécutés séquentiellement sont préfixés avec <span class="quote">« <span class="quote">-</span> »</span>.
    Au final, la sortie devrait ressembler à quelque chose comme
</p><pre class="screen"><code class="computeroutput">======================
 All 213 tests passed.
======================</code></pre><p>
   ou une note indiquant l'échec des tests.  Voir la <a class="xref" href="regress-evaluation.html" title="31.2. Évaluation des tests">Section 31.2</a> avant de supposer qu'un <span class="quote">« <span class="quote">échec</span> »</span>
   représente un problème sérieux.
  </p><p>
    Comme cette méthode de tests exécute un serveur temporaire, cela ne
    fonctionnera pas si vous avez construit le serveur en tant que root, étant
    donné que le serveur ne démarre pas en tant que root. La procédure
    recommandée est de ne pas construire en tant que root ou de réaliser les
    tests après avoir terminé l'installation.
   </p><p>
    Si vous avez configuré <span class="productname">PostgreSQL</span> pour qu'il
    s'installe dans un emplacement où existe déjà une ancienne installation de
    <span class="productname">PostgreSQL</span> et que vous lancez <code class="literal">make
    check</code> avant d'installer la nouvelle version, vous pourriez trouver que
    les tests échouent parce que les nouveaux programmes essaient d'utiliser les
    bibliothèques partagées déjà installées (les symptômes typiques sont des
    plaintes concernant des symboles non définis). Si vous souhaitez lancer les
    tests avant d'écraser l'ancienne installation, vous devrez construire avec
    <code class="literal">configure --disable-rpath</code>. Néanmoins, il n'est pas recommandé
    d'utiliser cette option pour l'installation finale.
   </p><p>
    Les tests de régression en parallèle lancent quelques processus avec
    votre utilisateur. Actuellement, le nombre maximum est de vingt scripts de
    tests en parallèle, ce qui signifie 40 processus : il existe un
    processus serveur, un <span class="application">psql</span> et habituellement un processus
    parent pour le <span class="application">psql</span> de chaque script de tests. Si votre
    système force une limite par utilisateur sur le nombre de processus,
    assurez-vous que cette limite est d'au moins 50, sinon vous pourriez obtenir
    des échecs hasardeux dans les tests en parallèle. Si vous ne pouvez pas
    augmenter cette limite, vous pouvez diminuer le degré de parallélisme en
    initialisant le paramètre <code class="literal">MAX_CONNECTIONS</code>. Par
exemple,
</p><pre class="screen">make MAX_CONNECTIONS=10 check</pre><p>
    ne lance pas plus de dix tests en même temps.
   </p></div>

### 31\.1\.2\. Exécuter les tests sur une installation existante { id="REGRESS-RUN-EXISTING-INST" }

<div class="pgContent"><p>
   Pour lancer les tests après l'installation<span class="phrase"> (voir le <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>)</span>, initialisez un répertoire de données et lancez le
   serveur<span class="phrase"> comme expliqué dans le <a class="xref" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place">Chapitre 18</a></span>,
   puis lancez
</p><pre class="screen">make installcheck</pre><p>
ou pour un test parallèle
</p><pre class="screen">make installcheck-parallel</pre><p>
   Les tests s'attendront à contacter le serveur sur l'hôte local et avec le
   numéro de port par défaut, sauf en cas d'indication contraire avec les
   variables d'environnement <code class="envar">PGHOST</code> et <code class="envar">PGPORT</code>.
   Les tests seront exécutés dans une base de données nommée
   <code class="literal">regression</code> ; toute base de données existante de
   même nom sera supprimée.
  </p><p>
   Les tests créent aussi de façon temporaire des objets globaux, comme les
   rôles, les tablespaces et les abonnements. Ces objets auront des noms commençant avec
   <code class="literal">regress_</code>. Attention à l'utilisation du mode
   <code class="literal">installcheck</code> dans une installation qui a de vrais
   objets globaux nommés de cette manière.
  </p></div>

### 31\.1\.3\. Suites supplémentaires de tests { id="REGRESS-ADDITIONAL" }

<div class="pgContent"><p>
   Les commandes <code class="literal">make check</code> et <code class="literal">make
   installcheck</code> exécutent seulement les tests de régression
   internes qui testent des fonctionnalités internes du serveur
   <span class="productname">PostgreSQL</span>. Les sources contiennent aussi
   des suites supplémentaires de tests, la plupart ayant à voir avec
   des fonctionnalités supplémentaires comme les langages optionnels de
   procédures.
   </p><p>
   Pour exécuter toutes les suites de tests applicables aux modules qui ont
   été sélectionnés à la construction, en incluant les tests internes, tapez
   une des commandes suivantes dans le répertoire principal de
   construction :
 </p><pre class="screen">
make check-world
make installcheck-world
    </pre><p>
    Ces commandes exécutent les tests en utilisant, respectivement, un serveur
    temporaire ou un serveur déjà installé, comme expliqué précédemment pour
    <code class="literal">make check</code> et <code class="literal">make installcheck</code>.
    Les autres considérations sont identiques à celles expliquées précédemment
    pour chaque méthode. Notez que <code class="literal">make check-world</code> construit
    une instance séparée (répertoire de données temporaire) pour chaque module
    testé, donc cela réclame plus de temps et d'espace disque que
    <code class="literal">make installcheck-world</code>.
   </p><p>
    Sur une machine moderne avec plusieurs CPU et sans limites au niveau du
    système d'exploitation, il est possible d'aller bien plus vite avec le
    parallélisme. La solution utilisée par de nombreux développeurs de
    PostgreSQL revient en fait à exécuter tous les tests ainsi :
    </p><pre class="screen">
make check-world -j8 &gt;/dev/null
    </pre><p>
    avec une limite au niveau de la valeur de l'option <code class="option">-j</code> proche
    du nombre de CPU disponibles. Supprimer <span class="systemitem">stdout</span>
    élimine une sortie verbeuse qui n'est pas particulièrement intéressante
    quand on veut simplement vérifier le succès de l'opération. (En cas d'échec,
    les messages sur <span class="systemitem">stderr</span> sont généralement
    suffisant pour déterminer ce qu'il faut vérifier avec précision.)
   </p><p>
    Autrement, vous pouvez exécuter les suites individuelles de tests en tapant
    <code class="literal">make check</code> ou <code class="literal">make installcheck</code> dans
    le sous-répertoire approprié du répertoire de construction. Gardez en tête
    que <code class="literal">make installcheck</code> suppose que vous avez installé les
    modules adéquats, pas seulement le serveur de base.
   </p><p>
    Les tests supplémentaires pouvant être demandés de cette façon incluent :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les tests de régression pour les langages optionnels de procédures
      stockées. Ils sont situés dans <code class="filename">src/pl</code>.
     </p></li><li class="listitem"><p>
      Les tests de régression pour les modules <code class="filename">contrib</code>,
      situés dans <code class="filename">contrib</code>. Tous les modules
      <code class="filename">contrib</code> n'ont pas forcément des suites de tests.
     </p></li><li class="listitem"><p>
      Les tests de régression pour les bibliothèques d'interface,
      situés dans <code class="filename">src/interfaces/libpq/test</code> et
      <code class="filename">src/interfaces/ecpg/test</code>.
     </p></li><li class="listitem"><p>
      Les tests pour les méthodes d'authentification supportés
      nativement, situés dans <code class="filename">src/test/authentication</code>.
      (Voir ci-dessous pour des tests supplémentaires relatifs à
      l'authentification.)
     </p></li><li class="listitem"><p>
      Les tests simulant le comportement de sessions concurrentes, situés dans
      <code class="filename">src/test/isolation</code>.
     </p></li><li class="listitem"><p>
      Les tests de la restauration après crash et de la réplication
      physique, situés dans <code class="filename">src/test/recovery</code>.
     </p></li><li class="listitem"><p>
      Les tests pour la réplication logique, situés dans
      <code class="filename">src/test/subscription</code>.
     </p></li><li class="listitem"><p>
      Les tests des programmes clients, situés dans <code class="filename">src/bin</code>.
     </p></li></ul></div><p>
    Lors de l'utilisation du mode <code class="literal">installcheck</code>, ces tests
    créeront et supprimeront des bases de données de test dont les noms
    contiennent <code class="literal">regression</code>, par exemple
    <code class="literal">pl_regression</code> ou <code class="literal">contrib_regression</code>.
    Il faut faire bien attention à ne pas utiliser le mode
    <code class="literal">installcheck</code> avec une installation qui contient des bases
    de données importantes nommées de cette façon.
   </p><p>
    Certaines des suites de tests supplémentaires utilisent l'infrastructure TAP
    expliquée dans <a class="xref" href="regress-tap.html" title="31.4. Tests TAP">Section 31.4</a>.
    Les tests TAP sont seulement exécutés si PostgreSQL a été configuré
    avec l'option <code class="option">--enable-tap-tests</code>. Cela est recommandé
    pour le développement, mais peut être omis s'il n'y a pas d'installation
    Perl appropriée.
   </p><p>
    Certains tests ne sont pas exécutés par défaut, soit parce qu'ils ne sont
    pas sécurisés pour fonctionner sur un système multi-utilisateurs
    parce qu'ils nécessitent un logiciel spécifique, soit parce qu'elles
    consomment beaucoup de ressources. Vous pouvez décider quels
    seront les suites de test à exécuter lors de l'execution de
    <code class="command">make</code> par son paramètrage ou par l'affectation d'une
    configuration à la variable d'environnement <code class="varname">PG_TEST_EXTRA</code>
    dans une liste séparée par des espaces, par exemple :
    </p><pre class="programlisting">
make check-world PG_TEST_EXTRA='kerberos ldap ssl load_balance libpq_encryption'
    </pre><p>
    Les valeurs suivantes sont actuellement prises en charge :
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">kerberos</code></span></dt><dd><p>
        Exécute la suite de tests présent dans
        <code class="filename">src/test/kerberos</code>. Cela nécessite une installation
        de MIT Kerberos et ouvre les sockets d'écoute TCP/IP.
       </p></dd><dt><span class="term"><code class="literal">ldap</code></span></dt><dd><p>
        Exécute la suite de tests présent dans
        <code class="filename">src/test/ldap</code>. Cela nécessite une installation de
        <span class="productname">OpenLDAP</span> et ouvre les sockets d'écoute TCP/IP.
       </p></dd><dt><span class="term"><code class="literal">libpq_encryption</code></span></dt><dd><p>
        Exécute le test <code class="filename">src/interfaces/libpq/t/005_negotiate_encryption.pl</code>.
        Ceci ouvre des sockets TCP/IP en écoute. Si
        <code class="varname">PG_TEST_EXTRA</code> inclut aussi
        <code class="literal">kerberos</code>, des tests supplémentaires nécessitant
        une installation MIT Kerberos sont activés.
       </p></dd><dt><span class="term"><code class="literal">load_balance</code></span></dt><dd><p>
        Exécute le test <code class="filename">src/interfaces/libpq/t/004_load_balance_dns.pl</code>.
        Ceci requiert l'édition du fichier système <code class="filename">hosts</code>
        et ouvre les sockets TCP/IP en écoute.
       </p></dd><dt><span class="term"><code class="literal">oauth</code></span></dt><dd><p>
        Exécute la suite de tests sous
        <code class="filename">src/test/modules/oauth_validator</code>.
        Ceci ouvre les sockets TCP/IP en écoute pour un serveur de tests
        exécutant HTTPS.
       </p></dd><dt><span class="term"><code class="literal">regress_dump_restore</code></span></dt><dd><p>
        Exécute une suite de tests supplémentaire dans
       <code class="filename">src/bin/pg_upgrade/t/002_pg_upgrade.pl</code> qui utilise
        la base de données de régression avec <code class="command">pg_dump</code>/
        <code class="command">pg_restore</code>. Non activé par défaut car elle est
        coûteuse en ressource.
       </p></dd><dt><span class="term"><code class="literal">sepgsql</code></span></dt><dd><p>
        Exécute la suite de tests sous <code class="filename">contrib/sepgsql</code>.
        Ceci requiert un environnement SELinux qui est configuré d'une façon
        spécifique ; voir <a class="xref" href="sepgsql.html#SEPGSQL-REGRESSION" title="F.40.3. Tests de régression">Section F.40.3</a>.
       </p></dd><dt><span class="term"><code class="literal">ssl</code></span></dt><dd><p>
        Exécute la suite de tests sous <code class="filename">src/test/ssl</code>. Ceci
        ouvre des sockets TCP/IP en écoute.
       </p></dd><dt><span class="term"><code class="literal">wal_consistency_checking</code></span></dt><dd><p>
        Utilise <code class="literal">wal_consistency_checking=all</code> lors de
        l'exécution de certains tests sous
        <code class="filename">src/test/recovery</code>. Non activé par défaut car elle
        est coûteuse en ressources.
       </p></dd><dt><span class="term"><code class="literal">xid_wraparound</code></span></dt><dd><p>
        Exécute la suite de tests sous
        <code class="filename">src/test/modules/xid_wraparound</code>. Non activé par
        défaut car elle est coûteuse en ressources.
       </p></dd></dl></div><p>

    Les tests pour les fonctionnalités qui ne sont pas prises en charge par la
    configuration de construction actuelle ne sont pas exécutés même si elles
    sont mentionnées dans <code class="varname">PG_TEST_EXTRA</code>.
   </p><p>
    De plus, il existe des tests dans <code class="filename">src/test/modules</code>
    qui seront exécutés par <code class="literal">make check-world</code> mais pas par
    <code class="literal">make installcheck-world</code>. Ceci est dû au fait qu'ils
    installent des extensions qui ne sont pas de production ou qui ont des
    effets de bord considérés non désirables pour une installation en
    production. Vous pouvez utiliser <code class="literal">make install</code> et
    <code class="literal">make installcheck</code> dans un de ces sous-répertoires si
    vous le souhaitez mais il n'est pas recommandé de la faire sur un serveur
    autre qu'un serveur de tests.
   </p></div>

### 31\.1\.4\. Locale et encodage { id="REGRESS-RUN-LOCALE" }

<div class="pgContent"><p>
    Par défaut, les tests sur une installation temporaire utilisent la locale
    définie dans l'environnement et l'encodage de la base de données
    correspondante est déterminé par <code class="command">initdb</code>. Il peut être
    utile de tester différentes locales en configurant les variables
    d'environnement appropriées. Par exemple :
    </p><pre class="screen">
make check LANG=C
make check LC_COLLATE=en_US.utf8 LC_CTYPE=fr_CA.utf8
    </pre><p>
    Pour des raisons d'implémentation, configurer <code class="envar">LC_ALL</code> ne
    fonctionne pas dans ce cas. Toutes les autres variables d'environnement
    liées à la locale fonctionnent.
   </p><p>
    Lors d'un test sur une installation existante, la locale est déterminée
    par l'instance existante et ne peut pas être configurée séparément pour un
    test.
   </p><p>
    Vous pouvez aussi choisir l'encodage de la base explicitement en
    configurant la variable <code class="envar">ENCODING</code>. Par exemple :
    </p><pre class="screen">
make check LANG=C ENCODING=EUC_JP
    </pre><p>
    Configurer l'encodage de la base de cette façon n'a un sens que si la
    locale est C. Dans les autres cas, l'encodage est choisi automatiquement à
    partir de la locale. Spécifier un encodage qui ne correspond pas à la
    locale donnera une erreur.
   </p><p>
    L'encodage de la base de données peut être configuré pour des tests sur
    une installation temporaire ou existante, bien que, dans ce dernier cas,
    il doit être compatible avec la locale d'installation.
   </p></div>

### 31\.1\.5\. Paramétrages personnalisés du serveur { id="REGRESS-RUN-CUSTOM-SETTINGS" }

<div class="pgContent"><p>
    Il existe différentes façons d'utiliser les paramètres personnalisés
    du serveur lors de l'exécution d'une suite de tests. Cela peut être
    utile pour activer des traces supplémentaires, ajuster les limites de
    consommation des ressources, ou activer des vérifications supplémentaires
    telles que <a class="xref" href="runtime-config-developer.html#GUC-DEBUG-DISCARD-CACHES">debug_discard_caches</a>. Cependant, notez qu'il ne faut pas
    s'attendre à ce que tous les tests réussissent avec un paramétrage
    arbitraire.
   </p><p>
    Des options supplémentaires peuvent être passées aux différentes commandes
    <code class="command">initdb</code> qui sont exécutées lors de la configuration
    du test en utilisant la variable d'environnement
    <code class="envar">PG_TEST_INITDB_EXTRA_OPTS</code>. Par exemple, pour lancer un
    test avec les sommes de contrôle activées et configuration spécifique
    de la taille d'un segment WAL et de <code class="varname">work_mem</code>,
    utilisez :
</p><pre class="screen">
make check PG_TEST_INITDB_EXTRA_OPTS='-k --wal-segsize=4 -c work_mem=50MB'
</pre><p>
   </p><p>
    Pour la suite de tests de régression du cœur et pour d'autres tests
    conduits par <code class="command">pg_regress</code>, des paramètres d'exécution
    peuvent aussi être configurés dans la variable d'environnement
    <code class="varname">PGOPTIONS</code> (pour les paramètres qui le permettent), par
    exemple :
</p><pre class="screen">
make check PGOPTIONS="-c debug_parallel_query=regress -c work_mem=50MB"
</pre><p>
    (Ceci utilise la fonctionnalité fournie par libpq ; voir <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-OPTIONS">options</a> pour plus de détails.)
   </p><p>
    Lors de l'exécution sur une installation temporaire, un paramétrage
    personnalisé peut aussi être configuré en fournissant un fichier
    <code class="filename">postgresql.conf</code> déjà configuré :
</p><pre class="screen">
echo 'log_checkpoints = on' &gt; test_postgresql.conf
echo 'work_mem = 50MB' &gt;&gt; test_postgresql.conf
make check EXTRA_REGRESS_OPTS="--temp-config=test_postgresql.conf"
</pre><p>
   </p></div>

### 31\.1\.6\. Tests supplémentaires { id="REGRESS-RUN-EXTRA-TESTS" }

<div class="pgContent"><p>
    La suite interne de tests de régression contient quelques fichiers de tests qui ne
    sont pas exécutés par défaut, car ils pourraient dépendre de la plateforme
    ou prendre trop de temps pour s'exécuter. Vous pouvez les exécuter ou en
    exécuter d'autres en configurant la variable <code class="envar">EXTRA_TESTS</code>.
    Par exemple, pour exécuter le test <code class="literal">numeric_big</code> :
    </p><pre class="screen">
make check EXTRA_TESTS=numeric_big
    </pre><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 31. Tests de régression</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/regress-run.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-evaluation.html" title="31.2. Évaluation des tests">31.2. Évaluation des tests <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/regress-run.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/regress.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
