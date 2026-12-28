---
title: "initdb"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">initdb</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-initdb.html">17</a> / <a href="../16/app-initdb.html">16</a> / <a href="../15/app-initdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Applications relatives au serveur PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-initdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgarchivecleanup.html" title="pg_archivecleanup">pg_archivecleanup <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-INITDB"></a><div class="titlepage"></div><a id="id-1.9.5.3.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">initdb</span></span>

<div class="pgContent"><p>initdb — Créer un nouveau « cluster / instance »</p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.3.4.1"><code class="command">initdb</code> [<em class="replaceable"><code>option</code></em>...]  [ <code class="option">--pgdata</code>  |   <code class="option">-D</code> ]<em class="replaceable"><code> répertoire</code></em> </p></div></div>

## Description { id="R1-APP-INITDB-1" }

<div class="pgContent"><p>
   <code class="command">initdb</code> crée une nouvelle <a class="glossterm" href="glossary.html#GLOSSARY-DB-CLUSTER"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DB-CLUSTER" title="Instance (Database cluster)">instance de bases de données</a></em></a>,
   ou « cluster », <span class="productname">PostgreSQL</span>.
  </p><p>
   Créer une instance consiste à créer les <a class="glossterm" href="glossary.html#GLOSSARY-DATA-DIRECTORY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DATA-DIRECTORY" title="Répertoire de données (Data directory)">répertoires</a></em></a> dans lesquels sont
   stockées les données, créer les tables partagées du catalogue (tables
   partagées par toute l'instance, et non pas spécifique à une base), et créer
   les bases de données <code class="literal">postgres</code>,
   <code class="literal">template1</code> et <code class="literal">template0</code>. La base de
   données <code class="literal">postgres</code> est une base de données par défaut à
   destination des utilisateurs, des outils et des applications tiers.
   <code class="literal">template1</code> et <code class="literal">template0</code> sont des bases
   de données servant de source pour la copie réalisée par des commandes
   <code class="command">CREATE DATABASE</code>. <code class="literal">template0</code> ne doit
   jamais être modifié mais vous pouvez ajouter des objets à
   <code class="literal">template1</code>, qui, par défaut, sera copiée dans toutes les
   bases créées ultérieurement.  Voir <a class="xref" href="manage-ag-templatedbs.html" title="22.3. Bases de données modèles">Section 22.3</a>
   pour plus de détails.
  </p><p>
   <code class="command">initdb</code> tente de créer le répertoire de données indiqué.
   Il se peut que la commande n'est pas les droits nécessaires si le
   répertoire parent du répertoire de données indiqué est possédé par root.
   Dans ce cas, pour réussir l'initialisation, il faut créer un répertoire de
   données vide en tant que root, puis utiliser <code class="command">chown</code> pour
   en donner la possession au compte utilisateur de la base de données.
   <code class="command">su</code> peut alors être utilisé pour prendre l'identité de
   l'utilisateur de la base de données et exécuter <code class="command">initdb</code>.
  </p><p>
   <code class="command">initdb</code> doit être exécuté par l'utilisateur propriétaire
   du processus serveur parce que le serveur doit avoir accès aux fichiers et
   répertoires créés par <code class="command">initdb</code>. Comme le serveur ne peut
   pas être exécuté en tant que root, il est impératif de ne pas lancer
   <code class="command">initdb</code> en tant que root. (En fait,
   <code class="command">initdb</code> refuse de se lancer dans ces conditions.)
  </p><p>
   Pour des raisons de sécurité, la nouvelle instance créée par
   <code class="command">initdb</code> sera seulement accessible par défaut par le
   propriétaire de l'instance. L'option <code class="option">--allow-group-access</code>
   permet à tout utilisateur du même groupe que le propriétaire de l'instance
   de lire les fichiers de l'instance. Ceci est utile pour réaliser des
   sauvegardes en tant qu'utilisateur non privilégié.
  </p><p>
   <code class="command">initdb</code> initialise la locale et l'encodage de jeu de
   caractères par défaut du cluster. Ils peuvent aussi être configurés
   séparément pour chaque base lors de leur création.  <code class="command">initdb</code>
   détermine ces paramètres pour les bases modèles servant de défaut pour toutes
   les autres bases.
  </p><p>
   Par défaut, <code class="command">initdb</code> utilise le fournisseur local
   <code class="literal">libc</code> (voir <a class="xref" href="locale.html#LOCALE-PROVIDERS" title="23.1.4. Fournisseurs de locale">Section 23.1.4</a>). La locale
   <code class="literal">libc</code> utilise les paramètres de la locale de
   l'environnement système, et détermine l'encodage à partir des paramètres de
   la locale.
  </p><p>
   Pour choisir une locale différente de celle de l'instance, utilisez l'option
   <code class="option">--locale</code>. Il existe aussi des options individuelles
   <code class="option">--lc-*</code> et <code class="option">--icu-locale</code> (voir ci-dessous) pour configurer les valeurs pour
   les catégories individuelles des locales. Notez que des paramètres
   incohérents pour des catégories différentes de locale peuvent donner des
   résultats insensés, donc c'est à utiliser avec prudence.
  </p><p>
   Autrement, <code class="command">initdb</code> peut utiliser la bibliothèque ICU pour
   fournir les services de locale en indiquant
   <code class="literal">--locale-provider=icu</code>. Le serveur doit être construit avec
   le support d'ICU. Pour choisir l'identifiant spécifique de la locale ICU,
   utilisez l'option <code class="option">--icu-locale</code>. Notez que pour des raisons
   d'implémentation et pour support le code historique, <code class="command">initdb</code>
   sélectionnera et initialisera toujours les paramètres de la locale avec la
   libc quand le fournisseur de locale ICU est utilisé.
  </p><p>
   Lors de l'exécution d'<code class="command">initdb</code>, cette commande affichera les
   paramètres de la locale qu'elle a choisi. Si vous avez des besoins complexes
   ou si vous spécifiez plusieurs options, il est conseillé de vérifier que le
   résultat corresponde à la locale attendue.
  </p><p>
   Pour plus de détails sur la configuration de la locale, voir <a class="xref" href="locale.html" title="23.1. Support des locales">Section 23.1</a>.
  </p><p>
   Pour modifier l'encodage par défaut, utilisez l'option
   <code class="option">--encoding</code>. <a class="xref" href="multibyte.html" title="23.3. Support des jeux de caractères">Section 23.3</a> propose plus
   d'options.
  </p></div>

## Options { id="id-1.9.5.3.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt id="APP-INITDB-OPTION-AUTH"><span class="term"><code class="option">-A <em class="replaceable"><code>méthode_auth</code></em></code><br /></span><span class="term"><code class="option">--auth=<em class="replaceable"><code>méthode_auth</code></em></code></span> <a href="#APP-INITDB-OPTION-AUTH" class="id_link">#</a></dt><dd><p>
       Cette option spécifie la méthode d'authentification par défaut pour
       les utilisateurs locaux utilisée dans <code class="filename">pg_hba.conf</code>
       (lignes <code class="literal">host</code> et <code class="literal">local</code>).
       Voir <a class="xref" href="auth-pg-hba-conf.html" title="20.1. Le fichier pg_hba.conf">Section 20.1</a> pour un aperçu des valeurs
       valides.
      </p><p>
       <code class="command">initdb</code> pré-remplira les entrées de
       <code class="filename">pg_hba.conf</code> en utilisant la méthode
       d'authentification spécifiée pour les connexions qui ne sont pas pour
       la réplication aussi bien que pour les connexions de réplication.
      </p><p>
       N'utilisez pas <code class="literal">trust</code> à moins que vous ne fassiez
       entièrement confiance à tous les utilisateurs locaux sur votre
       système. <code class="literal">trust</code> est utilisé par défaut pour
       faciliter l'installation.
      </p></dd><dt id="APP-INITDB-OPTION-AUTH-HOST"><span class="term"><code class="option">--auth-host=<em class="replaceable"><code>méthode_auth</code></em></code></span> <a href="#APP-INITDB-OPTION-AUTH-HOST" class="id_link">#</a></dt><dd><p>
       Cette option spécifie la méthode d'authentification pour les
       utilisateurs définis dans le fichier <code class="filename">pg_hba.conf</code>
       et qui peuvent se connecter localement via une connexion TCP/IP (lignes
       <code class="literal">host</code>).
      </p></dd><dt id="APP-INITDB-OPTION-AUTH-LOCAL"><span class="term"><code class="option">--auth-local=<em class="replaceable"><code>méthode_auth</code></em></code></span> <a href="#APP-INITDB-OPTION-AUTH-LOCAL" class="id_link">#</a></dt><dd><p>
       Cette option spécifie la méthode d'authentification pour les
       utilisateurs définis dans le fichier <code class="filename">pg_hba.conf</code>
       et qui peuvent se connecter localement via une socket de domaine Unix
       (lignes <code class="literal">local</code>).
      </p></dd><dt id="APP-INITDB-OPTION-PGDATA"><span class="term"><code class="option">-D <em class="replaceable"><code>répertoire</code></em></code><br /></span><span class="term"><code class="option">--pgdata=<em class="replaceable"><code>répertoire</code></em></code></span> <a href="#APP-INITDB-OPTION-PGDATA" class="id_link">#</a></dt><dd><p>
       Indique le répertoire de stockage de la grappe de bases de données.
       C'est la seule information requise par <code class="command">initdb</code>. Il
       est possible d'éviter de préciser cette option en configurant la
       variable d'environnement <code class="envar">PGDATA</code>. Cela permet, de plus,
       au serveur de bases de données (<code class="command">postgres</code>) de trouver
       le répertoire par cette même variable.
      </p></dd><dt id="APP-INITDB-OPTION-ENCODING"><span class="term"><code class="option">-E <em class="replaceable"><code>codage</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>codage</code></em></code></span> <a href="#APP-INITDB-OPTION-ENCODING" class="id_link">#</a></dt><dd><p>
       Sélectionne l'encodage des bases de données modèles. Cela sera aussi
       l'encodage par défaut de toute base créée ultérieurement, sauf si vous
       surchargez cette configuration. Les jeux de caractères acceptés par le
       serveur <span class="productname">PostgreSQL</span> sont décrits dans <a class="xref" href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED" title="23.3.1. Jeux de caractères supportés">Section 23.3.1</a>.
      </p><p>
       Par défaut, l'encodage de la base modèle est dérivé de la locale. Si
       <a class="xref" href="app-initdb.html#APP-INITDB-OPTION-NO-LOCALE"><code class="option">--no-locale</code></a> est précisé (ou, de façon
       équivalente, si la locale est <code class="literal">C</code> ou
       <code class="literal">POSIX</code>), alors le défaut est <code class="literal">UTF8</code>
       pour le fournisseur ICU et <code class="literal">SQL_ASCII</code> pour le
       fournisseur <code class="literal">libc</code>.
      </p></dd><dt id="APP-INITDB-ALLOW-GROUP-ACCESS"><span class="term"><code class="option">-g</code><br /></span><span class="term"><code class="option">--allow-group-access</code></span> <a href="#APP-INITDB-ALLOW-GROUP-ACCESS" class="id_link">#</a></dt><dd><p>
       Autorise les utilisateurs du même groupe que le propriétaire de
       l'instance à lire tous les fichiers de l'instance créés par
       <code class="command">initdb</code>. Cette option est ignorée sur
       <span class="productname">Windows</span> car ce système ne supporte pas les
       droits de groupe du style <acronym class="acronym">POSIX</acronym>.
      </p></dd><dt id="APP-INITDB-ICU-LOCALE"><span class="term"><code class="option">--icu-locale=<em class="replaceable"><code>locale</code></em></code></span> <a href="#APP-INITDB-ICU-LOCALE" class="id_link">#</a></dt><dd><p>
       Indique la locale ICU quand le fournisseur ICU est utilisé. Le support
       de la locale est décrit dans <a class="xref" href="locale.html" title="23.1. Support des locales">Section 23.1</a>.
      </p></dd><dt id="APP-INITDB-ICU-RULES"><span class="term"><code class="option">--icu-rules=<em class="replaceable"><code>règles</code></em></code></span> <a href="#APP-INITDB-ICU-RULES" class="id_link">#</a></dt><dd><p>
       Indique les règles supplémentaires de collation pour personnaliser le
       comportement de la collation par défaut. Seul ICU l'accepte.
      </p></dd><dt id="APP-INITDB-DATA-CHECKSUMS"><span class="term"><code class="option">-k</code><br /></span><span class="term"><code class="option">--data-checksums</code></span> <a href="#APP-INITDB-DATA-CHECKSUMS" class="id_link">#</a></dt><dd><p>
       Utilise des sommes de contrôle sur les pages de données pour aider à la
       détection d'une corruption par le système en entrée/sortie qui serait
       autrement passée sous silence. C'est activé par défaut ; utilisez
       <a class="xref" href="app-initdb.html#APP-INITDB-NO-DATA-CHECKSUMS"><code class="option">--no-data-checksums</code></a> pour désactiver les sommes
       de contrôle.
      </p><p>
       Activer les sommes de contrôle peut
       causer une petite pénalité sur les performances. Si elle est
       activée, les sommes de contrôle sont calculées pour tous les objets de
       chaque base de données. Tous les échecs lors des vérifications des
       sommes de contrôle seront rapportés dans la vue <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-DATABASE-VIEW" title="27.2.17. pg_stat_database">
       <code class="structname">pg_stat_database</code></a>.
       Voir <a class="xref" href="checksums.html" title="28.2. Sommes de contrôle pour les données">Section 28.2</a> pour les détails.
      </p></dd><dt id="APP-INITDB-OPTION-LOCALE"><span class="term"><code class="option">--locale=<em class="replaceable"><code>locale</code></em></code></span> <a href="#APP-INITDB-OPTION-LOCALE" class="id_link">#</a></dt><dd><p>
       Configure la locale par défaut pour le cluster. Si cette option n'est
       pas précisée, la locale est héritée de l'environnement d'exécution
       d'<code class="command">initdb</code>. Le support des locales est décrit dans
       <a class="xref" href="locale.html" title="23.1. Support des locales">Section 23.1</a>.
      </p><p>
       Si <code class="option">--locale-provider</code> vaut <code class="literal">builtin</code>,
       <code class="option">--locale</code> ou <code class="option">--builtin-locale</code> doit être
       précisé et configuré à <code class="literal">C</code>,
       <code class="literal">C.UTF-8</code> ou <code class="literal">PG_UNICODE_FAST</code>.
      </p></dd><dt id="APP-INITDB-OPTION-LC-COLLATE"><span class="term"><code class="option">--lc-collate=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-ctype=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-messages=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-monetary=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-numeric=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-time=<em class="replaceable"><code>locale</code></em></code></span> <a href="#APP-INITDB-OPTION-LC-COLLATE" class="id_link">#</a></dt><dd><p>
       Même principe que <code class="option">--locale</code>, mais seule la locale de la
       catégorie considérée est configurée.
      </p></dd><dt id="APP-INITDB-OPTION-NO-LOCALE"><span class="term"><code class="option">--no-locale</code></span> <a href="#APP-INITDB-OPTION-NO-LOCALE" class="id_link">#</a></dt><dd><p>
       Équivalent à <code class="option">--locale=C</code>.
      </p></dd><dt id="APP-INITDB-BUILTIN-LOCALE"><span class="term"><code class="option">--builtin-locale=<em class="replaceable"><code>locale</code></em></code></span> <a href="#APP-INITDB-BUILTIN-LOCALE" class="id_link">#</a></dt><dd><p>
       Précise le nom de la locale quand le fournisseur natif est utilisé.
       Le support de la locale est décrite dans <a class="xref" href="locale.html" title="23.1. Support des locales">Section 23.1</a>.
      </p></dd><dt id="APP-INITDB-OPTION-LOCALE-PROVIDER"><span class="term"><code class="option">--locale-provider={<code class="literal">builtin</code>|<code class="literal">libc</code>|<code class="literal">icu</code>}</code></span> <a href="#APP-INITDB-OPTION-LOCALE-PROVIDER" class="id_link">#</a></dt><dd><p>
       Cette option initialise le fournisseur de la locale pour les bases de
       données créées dans la nouvelle instance. Elle peut être surchargée
       dans la commande <code class="command">CREATE DATABASE</code> quand de nouvelles
       bases sont créées. La valeur par défaut est <code class="literal">libc</code>
       (voir <a class="xref" href="locale.html#LOCALE-PROVIDERS" title="23.1.4. Fournisseurs de locale">Section 23.1.4</a>).
      </p></dd><dt id="APP-INITDB-NO-DATA-CHECKSUMS"><span class="term"><code class="option">--no-data-checksums</code></span> <a href="#APP-INITDB-NO-DATA-CHECKSUMS" class="id_link">#</a></dt><dd><p>
       Ne pas activer les sommes de contrôle sur les fichiers de données.
      </p></dd><dt id="APP-INITDB-OPTION-PWFILE"><span class="term"><code class="option">--pwfile=<em class="replaceable"><code>nomfichier</code></em></code></span> <a href="#APP-INITDB-OPTION-PWFILE" class="id_link">#</a></dt><dd><p>
       Incite <code class="command">initdb</code> à lire le mot de passe du
       superutilisateur bootstrap à partir d'un fichier. La première ligne du
       fichier est utilisée comme mot de passe.
      </p></dd><dt id="APP-INITDB-OPTION-TEXT-SEARCH-CONFIG"><span class="term"><code class="option">-T <em class="replaceable"><code>config</code></em></code><br /></span><span class="term"><code class="option">--text-search-config=<em class="replaceable"><code>config</code></em></code></span> <a href="#APP-INITDB-OPTION-TEXT-SEARCH-CONFIG" class="id_link">#</a></dt><dd><p>
       Définit la configuration par défaut pour la recherche de texte. Voir
       <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TEXT-SEARCH-CONFIG">default_text_search_config</a> pour de plus amples
       informations.
      </p></dd><dt id="APP-INITDB-OPTION-USERNAME"><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span> <a href="#APP-INITDB-OPTION-USERNAME" class="id_link">#</a></dt><dd><p>
       Configure le nom de l'utilisateur défini comme <a class="glossterm" href="glossary.html#GLOSSARY-BOOTSTRAP-SUPERUSER"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BOOTSTRAP-SUPERUSER" title="Superutilisateur original (Bootstrap superuser">superutilisateur bootstrap</a></em></a>.
       Par défaut, c'est le nom de l'utilisateur du système d'exploitation
       exécutant la commande <code class="command">initdb</code>.
      </p></dd><dt id="APP-INITDB-OPTION-PWPROMPT"><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--pwprompt</code></span> <a href="#APP-INITDB-OPTION-PWPROMPT" class="id_link">#</a></dt><dd><p>
       Force <code class="command">initdb</code> à demander un mot de passe pour le
       superutilisateur bootstrap. Cela n'a pas d'importance
       lorsqu'aucune authentification par mot de passe n'est envisagée. Dans
       le cas contraire, l'authentification par mot de passe n'est pas
       utilisable tant qu'un mot de passe pour le superutilisateur n'est pas
       défini.
      </p></dd><dt id="APP-INITDB-OPTION-WALDIR"><span class="term"><code class="option">-X <em class="replaceable"><code>répertoire</code></em></code><br /></span><span class="term"><code class="option">--waldir=<em class="replaceable"><code>répertoire</code></em></code></span> <a href="#APP-INITDB-OPTION-WALDIR" class="id_link">#</a></dt><dd><p>
       Définit le répertoire de stockage des journaux de transactions.
      </p></dd><dt id="APP-INITDB-OPTION-WAL-SEGSIZE"><span class="term"><code class="option">--wal-segsize=<em class="replaceable"><code>size</code></em></code></span> <a href="#APP-INITDB-OPTION-WAL-SEGSIZE" class="id_link">#</a></dt><dd><p>
       Configure la <em class="firstterm">taille d'un segment WAL</em> en
       mégaoctets. C'est la taille d'un fichier individuel des journaux de
       transactions. La taille par défaut est de 16 Mo. La valeur doit être
       une puissance de 2 entre 1 et 1024 (mégaoctets). Cette option est
       seulement configurable au moment de l'initialisation. Elle ne peut plus
       être changée après.
      </p><p>
       Il pourrait être utile d'ajuster cette taille pour contrôler la
       granularité de la copie ou de l'archivage des journaux de transactions.
       De plus, dans les bases à gros volumes d'écritures, le grand nombre de
       fichiers de journaux de transactions par répertoire peut devenir un
       problème de performance et de gestion. Augmenter la taille des fichiers
       WAL réduira le nombre de fichiers WAL.
      </p></dd></dl></div><p>
  </p><p>
   D'autres options, moins utilisées, sont disponibles :

   </p><div class="variablelist"><dl class="variablelist"><dt id="APP-INITDB-OPTION-SET"><span class="term"><code class="option">-c <em class="replaceable"><code>nom</code></em>=<em class="replaceable"><code>valeur</code></em></code><br /></span><span class="term"><code class="option">--set <em class="replaceable"><code>nom</code></em>=<em class="replaceable"><code>valeur</code></em></code></span> <a href="#APP-INITDB-OPTION-SET" class="id_link">#</a></dt><dd><p>
       Définit de force le paramètre serveur <em class="replaceable"><code>nom</code></em>
       à <em class="replaceable"><code>valeur</code></em> pendant <code class="command">initdb</code>,
       et installe aussi ce paramétrage dans le fichier
       <code class="filename">postgresql.conf</code>, pour qu'il s'applique sur les
       prochaines exécution du serveur. Cette option peut être utilisée plus
       d'une fois pour configurer plusieurs paramètres. C'est principalement
       utile quand l'environnement empêcherait le serveur de démarrer avec les
       paramètres par défaut.
      </p></dd><dt id="APP-INITDB-OPTION-DEBUG"><span class="term"><code class="option">-d</code><br /></span><span class="term"><code class="option">--debug</code></span> <a href="#APP-INITDB-OPTION-DEBUG" class="id_link">#</a></dt><dd><p>
       Affiche les informations de débogage du processus amorce et quelques
       autres messages de moindre intérêt pour le grand public. Le processus
       amorce est le programme qu'<code class="command">initdb</code> lance pour créer
       les tables catalogues. Cette option engendre une quantité considérable
       de messages ennuyeux.
      </p></dd><dt id="APP-INITDB-OPTION-DISCARD-CACHES"><span class="term"><code class="option">--discard-caches</code></span> <a href="#APP-INITDB-OPTION-DISCARD-CACHES" class="id_link">#</a></dt><dd><p>
       Exécute le processus bootstrap avec l'option
       <code class="literal">debug_discard_caches=1</code>. Ceci prend beaucoup de
       temps et doit seulement être utilisé pour des séances de débugage
       intense.
      </p></dd><dt id="APP-INITDB-OPTION-L"><span class="term"><code class="option">-L <em class="replaceable"><code>répertoire</code></em></code></span> <a href="#APP-INITDB-OPTION-L" class="id_link">#</a></dt><dd><p>
       Indique à <code class="command">initdb</code> où trouver les fichiers d'entrée
       nécessaires à l'initialisation du cluster. En temps normal, cela n'est
       pas nécessaire. Un message est affiché lorsque leur emplacement doit
       être indiqué de manière explicite.
      </p></dd><dt id="APP-INITDB-OPTION-NO-CLEAN"><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--no-clean</code></span> <a href="#APP-INITDB-OPTION-NO-CLEAN" class="id_link">#</a></dt><dd><p>
       Par défaut, lorsqu'<code class="command">initdb</code> rencontre une erreur qui
       l'empêche de finaliser la création du cluster, le programme supprime
       tous les fichiers créés avant l'erreur. Cette option désactive le
       nettoyage. Elle est utile pour le débogage.
      </p></dd><dt id="APP-INITDB-OPTION-NO-SYNC"><span class="term"><code class="option">-N</code><br /></span><span class="term"><code class="option">--no-sync</code></span> <a href="#APP-INITDB-OPTION-NO-SYNC" class="id_link">#</a></dt><dd><p>
       Par défaut, <code class="command">initdb</code> attendra que tous les fichiers
       soient correctement écrit sur disque. Cette option permet à
       <code class="command">initdb</code> de quitter sans attendre, ce qui est plus
       rapide, mais ce qui signifie aussi qu'un crash du système
       d'exploitation immédiatement après peut aboutir à une corruption du
       répertoire des données. Cette option n'est réellement utile que pour
       les tests et ne devrait pas être utilisée lors de la mise en place d'un
       serveur en production.
      </p></dd><dt id="APP-INITDB-OPTION-NO-SYNC-DATA-FILES"><span class="term"><code class="option">--no-sync-data-files</code></span> <a href="#APP-INITDB-OPTION-NO-SYNC-DATA-FILES" class="id_link">#</a></dt><dd><p>
       Par défaut, <code class="command">initdb</code> écrit de manière sécurisée tous les
       fichiers de données de l'instance. L'option force
       <code class="command">initdb</code> à ignorer la synchronisation de tous les
       fichiers des répertoires de l'instance, les répertoires des bases et des
       tablespaces, c'est-à-dire tout ce qui se trouve dans le sous-répertoire
       <code class="filename">base</code> et dans les répertoires des tablespaces. Les
       autres fichiers, comme ceux des répertoires <code class="literal">pg_wal</code> et
       <code class="literal">pg_xact</code>, seront toujours synchronisés sauf si l'option
       <code class="option">--no-sync</code> est aussi spécifiée.
      </p><p>
       Notez que si <code class="option">--no-sync-data-files</code> est utilisé en même
       temps que <code class="option">--sync-method=syncfs</code>, certains voire tous les
       fichiers et répertoires déjà mentionnés seront synchronisés parce que
       <code class="literal">syncfs</code> traite les systèmes de fichiers entiers.
      </p><p>
       Cette option est principalement pour but une utilisation interne par les
       outils qui s'assurent séparément que les fichiers ignorées sont malgré
       tout synchronisés sur disque.
      </p></dd><dt id="APP-INITDB-OPTION-NO-INSTRUCTIONS"><span class="term"><code class="option">--no-instructions</code></span> <a href="#APP-INITDB-OPTION-NO-INSTRUCTIONS" class="id_link">#</a></dt><dd><p>
       Par défaut, <code class="command">initdb</code> écrira les instructions de
       lancement de l'instance à la fin de son exécution. Cette option
       permet de ne pas afficher ces instructions. Ceci a principalement
       pour cible les outils qui font appel à <code class="command">initdb</code>
       et pour qui ces instructions ont des chances d'être erronées.
      </p></dd><dt id="APP-INITDB-OPTION-SHOW"><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--show</code></span> <a href="#APP-INITDB-OPTION-SHOW" class="id_link">#</a></dt><dd><p>
       Affiche les configurations internes, puis quitte, sans rien faire
       de plus. Ceci peut être utilisé pour débugguer l'installation de
       <span class="application">initdb</span>.
      </p></dd><dt id="APP-INITDB-OPTION-SYNC-METHOD"><span class="term"><code class="option">--sync-method=<em class="replaceable"><code>method</code></em></code></span> <a href="#APP-INITDB-OPTION-SYNC-METHOD" class="id_link">#</a></dt><dd><p>
       Quand il est initialisé à <code class="literal">fsync</code>, qui est la valeur
       par défaut, <code class="command">initdb</code> va ouvrir récursivement
       tous les fichiers du répertoire de données et les synchroniser sur
       disque. La recherche des fichiers suivra les liens symboliques pour
       le répertoire des journaux de transactions et chaque tablespace
       configuré.
      </p><p>
       Sur Linux, <code class="literal">syncfs</code> peut être utilisé à la place
       pour demander au système d'exploitation de synchroniser les systèmes
       de fichiers complets qui contiennent le répertoire des données, les
       journaux de transactions et chaque tablespace. Voir
       <a class="xref" href="runtime-config-error-handling.html#GUC-RECOVERY-INIT-SYNC-METHOD">recovery_init_sync_method</a> pour plus d'informations
       sur les points importants à connaître lors de l'utilisation de
       <code class="literal">syncfs</code>.
      </p><p>
       Cette option n'a aucun effet quand <code class="option">--no-sync</code> est
       utilisé.
      </p></dd><dt id="APP-INITDB-OPTION-SYNC-ONLY"><span class="term"><code class="option">-S</code><br /></span><span class="term"><code class="option">--sync-only</code></span> <a href="#APP-INITDB-OPTION-SYNC-ONLY" class="id_link">#</a></dt><dd><p>
       Écrit en toute sécurité tous les fichiers de la base sur disque, puis
       quitte. Ceci ne réalise aucune des opérations normales
       d'<span class="application">initdb</span>. Habituellement, cette option est
       utile pour s'assurer une restauration fiable après la modification de
       <a class="xref" href="runtime-config-wal.html#GUC-FSYNC">fsync</a> de <code class="literal">off</code> à
       <code class="literal">on</code>.
      </p></dd></dl></div><p>
  </p><p>
   D'autres options :

   </p><div class="variablelist"><dl class="variablelist"><dt id="APP-INITDB-OPTION-VERSION"><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span> <a href="#APP-INITDB-OPTION-VERSION" class="id_link">#</a></dt><dd><p>
       Affiche la version de <span class="application">initdb</span> puis quitte.
      </p></dd><dt id="APP-INITDB-OPTION-HELP"><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span> <a href="#APP-INITDB-OPTION-HELP" class="id_link">#</a></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">initdb</span>, puis quitte
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.5.3.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="APP-INITDB-ENVIRONMENT-PGDATA"><span class="term"><code class="envar">PGDATA</code></span> <a href="#APP-INITDB-ENVIRONMENT-PGDATA" class="id_link">#</a></dt><dd><p>
      Indique le répertoire de stockage de la grappe de bases de
      données ; peut être surchargé avec l'option <code class="option">-D</code>.
     </p></dd><dt id="APP-INITDB-ENVIRONMENT-PG-COLOR"><span class="term"><code class="envar">PG_COLOR</code></span> <a href="#APP-INITDB-ENVIRONMENT-PG-COLOR" class="id_link">#</a></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd><dt id="APP-INITDB-ENVIRONMENT-TZ"><span class="term"><code class="envar">TZ</code></span> <a href="#APP-INITDB-ENVIRONMENT-TZ" class="id_link">#</a></dt><dd><p>
      Précise le fuseau horaire par défaut de l'instance. Cette valeur doit
      être un nom complet de fuseau horaire (voir <a class="xref" href="datatype-datetime.html#DATATYPE-TIMEZONES" title="8.5.3. Fuseaux horaires">Section 8.5.3</a>).
     </p></dd></dl></div></div>

## Notes { id="id-1.9.5.3.8" }

<div class="pgContent"><p>
   <code class="command">initdb</code> peut aussi être appelé avec <code class="command">pg_ctl
    initdb</code>.
  </p></div>

## Voir aussi { id="id-1.9.5.3.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a>, <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a>, <a class="xref" href="auth-pg-hba-conf.html" title="20.1. Le fichier pg_hba.conf">Section 20.1</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Applications relatives au serveur PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-initdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgarchivecleanup.html" title="pg_archivecleanup">pg_archivecleanup <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-initdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/initdb.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
