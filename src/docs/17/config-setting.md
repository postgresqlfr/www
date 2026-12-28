---
title: "19.1. Paramètres de configuration"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Paramètres de configuration</span><div class="supported-versions">Supported Versions: <a href="../18/config-setting.html">18</a> / <strong>17</strong> / <a href="../16/config-setting.html">16</a> / <a href="../15/config-setting.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 19. Configuration du serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/config-setting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-file-locations.html" title="19.2. Emplacement des fichiers">19.2. Emplacement des fichiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.1\. Paramètres de configuration { id="CONFIG-SETTING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="config-setting.html#CONFIG-SETTING-NAMES-VALUES">19.1.1. Noms et valeurs des paramètres</a></span></dt><dt><span class="sect2"><a href="config-setting.html#CONFIG-SETTING-CONFIGURATION-FILE">19.1.2. Interaction avec les paramètres via le fichier de configuration</a></span></dt><dt><span class="sect2"><a href="config-setting.html#CONFIG-SETTING-SQL">19.1.3. Interaction avec les paramètres via SQL</a></span></dt><dt><span class="sect2"><a href="config-setting.html#CONFIG-SETTING-SHELL">19.1.4. Interaction avec les paramètre via le shell</a></span></dt><dt><span class="sect2"><a href="config-setting.html#CONFIG-INCLUDES">19.1.5. Gestion du contenu des fichiers de configuration</a></span></dt></dl></div></div>

### 19\.1\.1\. Noms et valeurs des paramètres { id="CONFIG-SETTING-NAMES-VALUES" }

<div class="pgContent"><p>
    Tous les noms de paramètres sont insensibles à la casse. Chaque
    paramètre prend une valeur d'un de ces cinq types : booléen, chaîne
    de caractères, entier, nombre à virgule flottante ou énumération(enum).
    Le type détermine la syntaxe pour configurer le paramètre :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <span class="emphasis"><em>Booléen</em></span> : les valeurs peuvent être écrites
      sous les formes
      <code class="literal">on</code>,
      <code class="literal">off</code>,
      <code class="literal">true</code>,
      <code class="literal">false</code>,
      <code class="literal">yes</code>,
      <code class="literal">no</code>,
      <code class="literal">1</code>,
      <code class="literal">0</code>
      (toutes insensibles à la casse) ou tout préfixe non ambigu basé sur un
      d'entre eux.
     </p></li><li class="listitem"><p>
      <span class="emphasis"><em>Chaîne de caractères</em></span> : En général, entoure la
      valeur de guillemets simples, doublant tout guillemet simple compris
      dans la valeur. Les guillemets peuvent habituellement être omis si la
      valeur est un nombre ou un identifiant simple. (Les valeurs qui
      correspondent à un mot clé SQL nécessitent d'être mises (entre
      guillemets dans certains contextes.)
     </p></li><li class="listitem"><p>
      <span class="emphasis"><em>Numérique (entier ou nombre à virgule
       flottante)</em></span> : les paramètres numériques peuvent être
      indiqués au format entier ou virgule flottante ; dans ce dernier
      cas, la valeur est arrondie à l'entier le plus proche si le paramètre
      est de type entier. Les paramètres de type entier acceptent en plus une
      valeur hexadécimale (commençant par <code class="literal">0x</code>) et une valeur
      octale (commençant par <code class="literal">0</code>), mais ces formats n'ont pas
      de virgule flottante. Ne pas utiliser de séparateurs pour les milliers.
      Les guillemets ne sont pas requis en dehors du format hexadécimal.

     </p></li><li class="listitem"><p>
      <span class="emphasis"><em>Numérique avec unité</em></span> :
      Quelques paramètres numériques ont une unité implicite car elles
      décrivent des quantités de mémoire ou de temps. L'unité pourra être
      des octets, des kilo-octets, des blocs (généralement 8 ko), des millisecondes,
      des secondes ou des minutes. Une valeur numérique sans unité pour
      un de ces paramètres utilisera l'unité par défaut du paramètre, qui
      est disponible dans le champ
      <code class="structname">pg_settings</code>.<code class="structfield">unit</code>.
      Pour plus de facilité, les valeurs de certains paramètres peuvent se
      voir ajouter une unité explicitement, par exemple <code class="literal">'120
       ms'</code> pour une valeur d'intervalle, et elles seront
      automatiquement converties suivant l'unité par défaut du paramètre.
      Notez que la valeur doit être écrite comme une chaîne de caractères
      (avec des guillemets) pour utiliser cette fonctionnalité. Le nom de
      l'unité est sensible à la casse, et il peut y avoir des espaces blancs
      entre la valeur numérique et l'unité.

      </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
         Les unités valides de mémoire sont <code class="literal">B</code> (octets), <code class="literal">kB</code> (kilo-octets),
         <code class="literal">MB</code> (méga-octets), <code class="literal">GB</code>
         (giga-octets) et <code class="literal">TB</code> (téra-octets).
         Le multiplieur pour les unités de mémoire est 1024, et non pas 1000.
        </p></li><li class="listitem"><p>
         Les unités valides d'intervalle sont <code class="literal">us</code> (microsecondes),
         <code class="literal">ms</code> (millisecondes),
         <code class="literal">s</code> (secondes), <code class="literal">min</code> (minutes),
         <code class="literal">h</code> (heures) et <code class="literal">d</code> (jours).
        </p></li></ul></div><p>

      Si une valeur à virgule flottante est indiquée avec une unité, elle sera
      arrondie au multiple de la prochaine unité la plus petite. Par exemple,
      <code class="literal">30.1 GB</code> sera convertie en <code class="literal">30822
       MB</code>, et non pas <code class="literal">32319628902 B</code>. Si le
      paramètre est de type entier, un arrondissement final en entier survient
      après toute conversion d'unité.
     </p></li><li class="listitem"><p>
      <span class="emphasis"><em>Énuméré</em></span> :
      Les valeurs des paramètres de type énuméré sont écrits de la même façon
      que les valeurs des paramètres de type chaînes de caractères mais sont
      restreintes à un ensemble limité de valeurs. Les valeurs autorisées d'un
      paramètre spécifique sont disponibles dans le champ
      <code class="structname">pg_settings</code>.<code class="structfield">enumvals</code>.
      Les valeurs des paramètres de type énuméré ne sont pas sensibles à la
      casse.
     </p></li></ul></div></div>

### 19\.1\.2\. Interaction avec les paramètres via le fichier de configuration { id="CONFIG-SETTING-CONFIGURATION-FILE" }

<div class="pgContent"><p>
    La façon fondamentale de configurer les paramètres est d'éditer le fichier
    <code class="filename">postgresql.conf</code><a id="id-1.6.6.4.3.2.2" class="indexterm"></a>,
    qui est normalement conservé dans le répertoire des données. Une copie par
    défaut est installé dans le répertoire de l'instance lors de
    l'initialisation. Un exemple de contenu peut être :
    </p><pre class="programlisting"># Ceci est un commentaire
log_connections = yes
log_destination = 'syslog'
search_path = '"$user", public'
shared_buffers = 128MB</pre><p>
    Un paramètre est indiqué par ligne. Le signe égal entre le nom et la
    valeur est optionnel. Les espaces n'ont pas de signification (sauf à
    l'intérieur d'une valeur entre guillemets) et les lignes vides sont
    ignorées. Les symboles dièse (<code class="literal">#</code>) désignent le reste de
    la ligne comme un commentaire. Les valeurs des paramètres qui ne sont pas
    des identificateurs simples ou des nombres doivent être placées entre
    guillemets simples. Pour intégrer un guillemet simple dans la valeur d'un
    paramètre, on écrit soit deux guillemets (c'est la méthode préférée) soit
    un antislash suivi du guillemet. Si le fichier contient plusieurs entrées
    pour le même paramètre, elles sont toutes ignorées sauf la dernière.
   </p><p>
    Les paramètres configurés de cette façon fournissent des valeurs par défaut
    pour l'instance. Le paramétrage considéré par les sessions actives sera
    ces valeurs sauf si elles sont surchargées. Les sections suivantes décrivent
    les différentes façons dont bénéficient l'administrateur et l'utilisateur
    pour surcharger les valeurs par défaut.
   </p><p>
    <a id="id-1.6.6.4.3.4.1" class="indexterm"></a>
     Il existe aussi une directive <code class="literal">include_if_exists</code>, qui
     agit de la même façon que la directive <code class="literal">include</code>, sauf
     si le fichier n'existe pas ou ne peut pas être lu. La directive
     <code class="literal">include</code> traitera cela comme une erreur, mais la directive
     <code class="literal">include_if_exists</code> tracera cet événement et continuera le
     traitement du fichier de configuration.
   </p><p>
    <a id="id-1.6.6.4.3.5.1" class="indexterm"></a>
     Le fichier de configuration est relu à chaque fois que le processus
     principal du serveur reçoit un signal <span class="systemitem">SIGHUP</span> ;
     ce signal est facilement envoyé en exécutant <code class="literal">pg_ctl
     reload</code> sur la ligne de commande shell ou en appelant la fonction
     SQL <code class="function">pg_reload_conf()</code>. Le processus principal propage
     aussi ce signal aux processus serveurs en cours d'exécution, pour que les
     sessions existantes récupèrent aussi les nouvelles valeurs (ceci survient
     après qu'elles aient terminées d'exécuter la commande en cours
     d'exécution pour le client). Il est aussi possible d'envoyer le signal à
     un processus serveur directement. Certains paramètres ne sont pris en
     compte qu'au démarrage du serveur ; tout changement de ces
     paramètres dans le fichier de configuration sera ignoré jusqu'au
     redémarrage du serveur. Les configurations invalides de paramètres
     sont aussi ignorées (mais tracées) lors du traitement du signal
     <span class="systemitem">SIGHUP</span>.
    </p><p>
     En plus du fichier <code class="filename">postgresql.conf</code>, un répertoire
     des données d'un serveur <span class="productname">PostgreSQL</span> contient
     un fichier <code class="filename">postgresql.auto.conf</code>
     <a id="id-1.6.6.4.3.6.4" class="indexterm"></a>, qui a le
     même format que le fichier <code class="filename">postgresql.conf</code>.
     Cependant, il a pour but d'être édité automatiquement et non pas
     manuellement. Ce fichier contient les configurations réalisées avec la
     commande <a class="link" href="sql-altersystem.html" title="ALTER SYSTEM"><code class="command">ALTER SYSTEM</code></a>.
     Ce fichier est lu quand le
     fichier <code class="filename">postgresql.conf</code> et lu, et son contenu prend
     effet de la même façon. Les paramètres configurés dans
     <code class="filename">postgresql.auto.conf</code> surchargent ceux configurés
     dans <code class="filename">postgresql.conf</code>.
    </p><p>
     Des outils externes peuvent aussi modifier
     <code class="filename">postgresql.auto.conf</code>. Il n'est pas recommandé de le
     faire alors que le serveur est en cours d'exécution sauf si <a class="xref" href="runtime-config-compatible.html#GUC-ALLOW-ALTER-SYSTEM">allow_alter_system</a> est configuré à <code class="literal">off</code>
     car une commande
     <code class="command">ALTER SYSTEM</code> exécutée en même temps pourrait écraser
     d'autres modifications. De tels outils devraient simplement ajouter les
     nouveaux paramètres à la fin ou ils pourraient choisir de supprimer les
     paramètres dupliqués et/ou supprimer les commentaires (comme le fait
     <code class="command">ALTER SYSTEM</code>).
    </p><p>
     La vue système
     <a class="link" href="view-pg-file-settings.html" title="52.7. pg_file_settings"><code class="structname">pg_file_settings</code></a>
     peut être utile pour tester par avance des modifications dans les
     fichiers de configuration, ou pour diagnostiquer des problèmes si
     un signal <span class="systemitem">SIGHUP</span> n'a pas eu les effets
     désirés.
    </p></div>

### 19\.1\.3\. Interaction avec les paramètres via SQL { id="CONFIG-SETTING-SQL" }

<div class="pgContent"><p>
      <span class="productname">PostgreSQL</span> fournit trois commandes SQL pour
      établir les valeurs par défaut de la configuration. La première, déjà
      mentionnée, est la commande <code class="command">ALTER SYSTEM</code>. Elle
      fournit un moyen accessible via le SQL pour modifier les valeurs
      globales par défaut ; c'est l'équivalent fonctionnel de l'édition
      manuelle du fichier <code class="filename">postgresql.conf</code>. Il existe
      aussi deux commandes qui permettent la configuration des valeurs par
      défaut par base de données et par rôle :
     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       La commande <a class="link" href="sql-alterdatabase.html" title="ALTER DATABASE"><code class="command">ALTER
       DATABASE</code></a> permet de surcharger le
       paramétrage global suivant la base de connexion.
      </p></li><li class="listitem"><p>
       La commande <a class="link" href="sql-alterrole.html" title="ALTER ROLE"><code class="command">ALTER
       ROLE</code></a> permet de surcharger le
       paramétrage global suivant la base et l'utilisateur de connexion.
      </p></li></ul></div><p>
      Les paramètres configurés avec <code class="command">ALTER DATABASE</code> et
      <code class="command">ALTER ROLE</code> sont appliqués seulement lors du
      démarrage d'une nouvelle session. Ils surchargent les valeurs obtenues
      dans les fichiers de configuration ou sur la ligne de commande du
      lancement du serveur. Ils constituent les valeurs par défaut pour le
      reste de la session. Notez que certains paramétrages ne peuvent pas
      être modifiés après le démarrage du serveur, et ne peuvent donc pas être
      configurés avec ces commandes (ou celles citées ci-dessous).
    </p><p>
      Une fois qu'un client est connecté à la base de données,
      <span class="productname">PostgreSQL</span> fournit deux commandes SQL
      supplémentaires (et fonctions équivalentes) pour interagir avec les
      paramètres de configuration de la session :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      La commande <a class="link" href="sql-show.html" title="SHOW"><code class="command">SHOW</code></a>
      autorise l'inspection de la
      valeur actuelle de tous les paramètres. La fonction SQL correspondante
      est <code class="function">current_setting(setting_name text)</code> (voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SET" title="9.28.1. Fonctions de configuration">Section 9.28.1</a>).
     </p></li><li class="listitem"><p>
       La commande <a class="link" href="sql-set.html" title="SET"><code class="command">SET</code></a> permet
       la modification de la valeur actuelle de certains paramètres qui peuvent
       être configurés localement pour une session. Elle n'a pas d'effet sur les
       autres sessions.  Beaucoup de paramètres peuvent être configurés de cette
       façon par un utilisateur, mais certains peuvent seulement être configurés
       par des superutilisateurs et des utilisateurs qui ont reçu les droits
       <code class="literal">SET</code> sur ces paramètres.  La fonction SQL
       correspondante est <code class="function">set_config(setting_name, new_value,
       is_local)</code> (voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SET" title="9.28.1. Fonctions de configuration">Section 9.28.1</a>).
      </p></li></ul></div><p>
     De plus, la vue système <a class="link" href="view-pg-settings.html" title="52.24. pg_settings"><code class="structname">pg_settings</code></a> peut
     être utilisée pour visualiser et modifier les valeurs locales à la
     session :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Exécuter une requête sur cette vue est similaire à l'utilisation de la
       commande <code class="command">SHOW ALL</code>. Cependant, elle fournit plus de
       détails et est beaucoup plus flexible, vu qu'il est possible d'ajouter
       des conditions de filtre et des jointures vers d'autres relations.
      </p></li><li class="listitem"><p>
       Utiliser <code class="command">UPDATE</code> sur cette vue, pour mettre à jour
       la colonne <code class="structname">setting</code>, est équivalent à exécuter
       la commande <code class="command">SET</code>. Par exemple, l'équivalent de
 </p><pre class="programlisting">
 SET paramètre_configuration TO DEFAULT;
    </pre><p>
    est :
    </p><pre class="programlisting">
 UPDATE pg_settings SET setting = reset_val WHERE name = 'paramètre_configuration';
    </pre><p>
   </p></li></ul></div></div>

### 19\.1\.4\. Interaction avec les paramètre via le shell { id="CONFIG-SETTING-SHELL" }

<div class="pgContent"><p>
  En plus de pouvoir configurer les valeurs globales des paramètres et
  d'attacher une configuration spécifique aux bases et aux rôles, vous
  pouvez fournir un paramétrage à <span class="productname">PostgreSQL</span> via
  des options du shell. Le serveur et la bibliothèque client
  <span class="application">libpq</span> acceptent des valeurs de paramètres
  via le shell.
 </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
    Lors du démarrage du serveur, des configurations de paramètres peuvent
    être passées à la commande <code class="command">postgres</code> via le paramètre
    en ligne de commande <code class="option">-c nom=valeur</code> ou son équivalent
    <code class="option">--nom=valeur</code>. Par exemple,
    </p><pre class="programlisting">
postgres -c log_connections=yes --log-destination='syslog'
    </pre><p>
    Les paramétrages réalisés de cette façon surchargent ceux fournis dans
    le fichier <code class="filename">postgresql.conf</code> ou via la commande
    <code class="command">ALTER SYSTEM</code>, donc ils ne peuvent pas être changés
    globalement sans redémarrer le serveur.
   </p></li><li class="listitem"><p>
    Lors du démarrage d'une session client via <span class="application">libpq</span>,
    un paramétrage peut être spécifié en utilisant la variable d'environnement
    <code class="envar">PGOPTIONS</code>. Le paramétrage établi ainsi constitue des valeurs
    par défaut pour la durée de la session, mais n'affecte pas les autres
    sessions. Pour des raisons historiques, le format de
    <code class="envar">PGOPTIONS</code> est similaire à celui utilisé lors du lancement
    de la commande <code class="command">postgres</code>. Spécifiquement, l'option
    <code class="option">-c</code>, ou sa version avec <code class="literal">--</code> doit être
    indiquée. Par exemple :
    </p><pre class="programlisting">
env PGOPTIONS="-c geqo=off --statement-timeout=5min" psql
    </pre><p>
   </p><p>
    Les autres clients et autres bibliothèques peuvent fournir leur propres
    mécanismes via la shell ou autrement, pour permettre à l'utilisateur de
    modifier le paramétrage de la session sans avoir à utiliser des commandes
    SQL.
   </p></li></ul></div></div>

### 19\.1\.5\. Gestion du contenu des fichiers de configuration { id="CONFIG-INCLUDES" }

<div class="pgContent"><p>
  <span class="productname">PostgreSQL</span> fournit plusieurs fonctionnalités
  pour diviser le fichier de configuration
  <code class="filename">postgresql.conf</code> en plusieurs sous-fichiers. Ces
  fonctionnalités sont tout particulièrement utiles quand plusieurs
  serveurs sont à gérer alors qu'ils partagent une partie de la
  configuration.
 </p><p>
  <a id="id-1.6.6.4.6.3.1" class="indexterm"></a>
  En plus des paramètres, le fichier <code class="filename">postgresql.conf</code>
  peut contenir des <em class="firstterm">directives d'inclusion</em>, qui
  précisent les autres fichiers à lire et à traiter comme s'ils étaient
  insérés dans le fichier de configuration à cet emplacement. Cette
  fonctionnalité permet de diviser un fichier de configuration en
  plusieurs parties séparées. Les directives d'inclusion ressemblent
  à :
  </p><pre class="programlisting">
include 'nom_fichier'
  </pre><p>
  Si le nom du fichier n'est pas un chemin absolu, il est considéré comme
  relatif au répertoire contenant le fichier de configuration de
  référence. Les inclusions peuvent être imbriquées.
 </p><p>
  <a id="id-1.6.6.4.6.4.1" class="indexterm"></a>
  Il existe aussi une directive <code class="literal">include_if_exists</code> qui
  agit de la même façon que la directive <code class="literal">include</code> sauf
  si le fichier référencé n'existe pas ou ne peut pas être lu. La
  directive <code class="literal">include</code> considère ces états comme une
  condition d'erreur mais <code class="literal">include_if_exists</code> ne fait
  que tracer un message et continue le traitement du fichier de
  configuration de référence.
 </p><p>
  <a id="id-1.6.6.4.6.5.1" class="indexterm"></a>
  Le fichier <code class="filename">postgresql.conf</code> peut aussi contenir
  <code class="literal">include_dir directives</code>, qui précise un répertoire
  entier de fichiers de configuration à inclure. Il s'utilise de la
  même façon :
  </p><pre class="programlisting">
 include_dir 'répertoire'
  </pre><p>
  Les noms de répertoire relatifs sont pris comme ayant comme base le
  répertoire du fichier de configuration. Dans ce répertoire spécifique,
  seuls les fichiers dont le nom finit avec le suffixe
  <code class="literal">.conf</code> seront inclus. Les noms de fichiers qui
  commencent avec le caractère <code class="literal">.</code> sont aussi ignorés,
  pour éviter des erreurs vu que ces fichiers sont cachés sur certaines
  plateformes. Plusieurs fichiers dans un répertoire d'inclusion sont
  traités dans l'ordre des noms de fichiers (d'après les règles de la
  locale C, autrement dit les numéros avant les lettres, et les majuscules
  avant les minuscules).
 </p><p>
  Les fichiers et répertoires inclus peuvent être utilisés pour séparer
  logiquement les portions de la configuration de la base de données,
  plutôt que d'avoir un gigantesque fichier
  <code class="filename">postgresql.conf</code>. Songez à une société qui a deux
  serveurs de bases de données, chacun avec une quantité de mémoire
  différente. Il existe vraisemblablement des éléments de la configuration
  qui vont être partagés entre les deux serveurs, comme par exemple la
  configuration des traces. Mais les paramètres relatifs à la mémoire sur
  le serveur varieront entre les deux. Et il pourrait aussi y avoir une
  personnalisation des serveurs. Une façon de gérer cette situation est
  de casser les changements de configuration en trois fichiers. Vous
  pouvre ajouter cela à la fin de votre fichier
  <code class="filename">postgresql.conf</code> pour les inclure :
  </p><pre class="programlisting">
 include 'commun.conf'
 include 'memoire.conf'
 include 'serveur.conf'
  </pre><p>
  Tous les systèmes auraient le même <code class="filename">commun.conf</code>.
  Chaque serveur avec une quantité particulière de mémoire pourrait partager
  le même <code class="filename">memory.conf</code>. Vous pourriez en avoir un pour
  tous les serveurs disposant de 8 Go de RAM, un autre pour ceux ayant 16 Go.
  Enfin, <code class="filename">serveur.conf</code> pourrait avoir les configurations
  réellement spécifiques à un serveur.
 </p><p>
  Une autre possibilité revient à créer un répertoire de fichiers de
  configuration et de placer les fichiers dans ce répertoire. Par
  exemple, un répertoire <code class="filename">conf.d</code> pourrait être
  référencé à la fin du <code class="filename">postgresql.conf</code> :
  </p><pre class="screen">
 include_dir 'conf.d'
  </pre><p>
  Ensuite, vous pourriez renommer les fichiers dans le répertoire
  <code class="filename">conf.d</code> de cette façon :
  </p><pre class="screen">
 00commun.conf
 01memoire.conf
 02serveur.conf
  </pre><p>
  Cette convention de nommage établit un ordre clair dans lequel ces
  fichiers sont chargés. C'est important parce que seul le dernier
  paramétrage d'un paramètre particulier sera utilisé lors de la
  lecture de la configuration par le serveur. Dans cet exemple,
  un paramètre configuré dans
  <code class="filename">conf.d/02server.conf</code> surchargera la configuration
  du même paramètre dans <code class="filename">conf.d/01memory.conf</code>.
 </p><p>
  Vous pouvez utiliser à la place cette approche pour nommer les fichiers
  de façon claire :
  </p><pre class="screen">
 00commun.conf
 01memoire-8Go.conf
 02serveur-truc.conf
  </pre><p>
  Ce type d'arrangement donne un nom unique pour chaque variation du
  fichier de configuration. Ceci peut aider à éliminer l'ambiguïté
  quand plusieurs serveurs ont leur configuration stockée au même endroit,
  par exemple dans un dépôt de contrôle de version. (Stocker les fichiers
  de configuration de la base avec un outil de contrôle de version est
  une autre bonne pratique à considérer.)
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 19. Configuration du serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/config-setting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-file-locations.html" title="19.2. Emplacement des fichiers">19.2. Emplacement des fichiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/config-setting.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
