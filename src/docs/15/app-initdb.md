---
title: "initdb"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">initdb</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-initdb.html">18</a> / <a href="../17/app-initdb.html">17</a> / <a href="../16/app-initdb.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgarchivecleanup.html" title="pg_archivecleanup">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Applications relatives au serveur PostgreSQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_archivecleanup</span></td></tr></table></div><a id="APP-INITDB"></a><div class="titlepage"></div><a id="id-1.9.5.3.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">initdb</span></span>

<div class="pgContent"><p>initdb — Créer un nouveau « cluster / instance »</p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.3.4.1"><code class="command">initdb</code> [<em class="replaceable"><code>option</code></em>...]  [ <code class="option">--pgdata</code>  |   <code class="option">-D</code> ]<em class="replaceable"><code> répertoire</code></em> </p></div></div>

## Description { id="R1-APP-INITDB-1" }

<div class="pgContent"><p>
   <code class="command">initdb</code> crée une nouvelle instance de bases de données,
   ou « cluster », <span class="productname">PostgreSQL</span>. Un cluster est un
   ensemble de bases de données gérées par une même instance du serveur.
  </p><p>
   Créer une instance consiste à créer les répertoires dans lesquels sont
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
   bases créées ultérieurement.  Voir <a class="xref" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">Section 23.3</a>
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
   les autres bases. Par défaut, <code class="command">initdb</code> utilise le
   fournisseur local <code class="literal">libc</code>, utilise les paramètres de la
   locale de l'environnement système, et détermine l'encodage à partir des
   paramètres de la locale.  C'est est généralement suffisant, sauf s'il y a des
   besoins spéciaux.
  </p><p>
   Pour choisir une locale différente de celle de l'instance, utilisez l'option
   <code class="option">--locale</code>. Il existe aussi des options individuelles
   <code class="option">--lc-*</code> (voir ci-dessous) pour configurer les valeurs pour
   les catégories individuelles des locales. Notez que des paramètres
   incohérents pour des catégories différentes de locale peuvent donner des
   résultats insensés, donc c'est à utiliser avec prudence.
  </p><p>
   Il existe une alternative, la bibliothèque ICU, qui peut être utilisée pour
   fournir des services pour la locale.  (Encore une fois, ceci configure
   seulement la valeur par défaut pour les bases de données créées par la
   suite.) Pour sélectionner cette option, indiquez
   <code class="literal">--locale-provider=icu</code>. Pour choisir l'identifiant ICU de
   la locale spécifique à appliquer, utilisez l'option
   <code class="option">--icu-locale</code>. Notez que pour des raisons d'implémentation et
   pour supporter le code existant, <code class="command">initdb</code> sélectionnera et
   initialisera les paramètres de locale en utilisant la bibliothèque C même si
   le fournisseur de locale ICU est utilisé.
  </p><p>
   Lors de l'exécution d'<code class="command">initdb</code>, cette commande affichera les
   paramètres de la locale qu'elle a choisi. Si vous avez des besoins complexes
   ou si vous spécifiez plusieurs options, il est conseillé de vérifier que le
   résultat corresponde à la locale attendue.
  </p><p>
   Pour plus de détails sur la configuration de la locale, voir <a class="xref" href="locale.html" title="24.1. Support des locales">Section 24.1</a>.
  </p><p>
   Pour modifier l'encodage par défaut, utilisez l'option
   <code class="option">--encoding</code>. <a class="xref" href="multibyte.html" title="24.3. Support des jeux de caractères">Section 24.3</a> propose plus
   d'options.
  </p></div>

## Options { id="id-1.9.5.3.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-A <em class="replaceable"><code>méthode_auth</code></em></code><br /></span><span class="term"><code class="option">--auth=<em class="replaceable"><code>méthode_auth</code></em></code></span></dt><dd><p>
       Cette option spécifie la méthode d'authentification par défaut pour
       les utilisateurs locaux utilisée dans <code class="filename">pg_hba.conf</code>
       (lignes <code class="literal">host</code> et <code class="literal">local</code>).
       Voir <a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a> pour un aperçu des valeurs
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
      </p></dd><dt><span class="term"><code class="option">--auth-host=<em class="replaceable"><code>méthode_auth</code></em></code></span></dt><dd><p>
       Cette option spécifie la méthode d'authentification pour les
       utilisateurs définis dans le fichier <code class="filename">pg_hba.conf</code>
       et qui peuvent se connecter localement via une connexion TCP/IP (lignes
       <code class="literal">host</code>).
      </p></dd><dt><span class="term"><code class="option">--auth-local=<em class="replaceable"><code>méthode_auth</code></em></code></span></dt><dd><p>
       Cette option spécifie la méthode d'authentification pour les
       utilisateurs définis dans le fichier <code class="filename">pg_hba.conf</code>
       et qui peuvent se connecter localement via une socket de domaine Unix
       (lignes <code class="literal">local</code>).
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>répertoire</code></em></code><br /></span><span class="term"><code class="option">--pgdata=<em class="replaceable"><code>répertoire</code></em></code></span></dt><dd><p>
       Indique le répertoire de stockage de la grappe de bases de données.
       C'est la seule information requise par <code class="command">initdb</code>. Il
       est possible d'éviter de préciser cette option en configurant la
       variable d'environnement <code class="envar">PGDATA</code>. Cela permet, de plus,
       au serveur de bases de données (<code class="command">postgres</code>) de trouver
       le répertoire par cette même variable.
      </p></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>codage</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>codage</code></em></code></span></dt><dd><p>
       Définit l'encodage des bases de données modèles
       (<span class="foreignphrase"><em class="foreignphrase">template</em></span>). C'est également l'encodage
       par défaut des bases de données créées ultérieurement. Cette valeur
       peut toutefois être surchargée. La valeur par défaut est déduite de la
       locale si le fournisseur libc est utilisé, ou <code class="literal">UTF8</code>
       si le fournisseur ICU est utilisé. Les jeux de caractères
       supportés par le serveur <span class="productname">PostgreSQL</span> sont
       décrits dans <a class="xref" href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED" title="24.3.1. Jeux de caractères supportés">Section 24.3.1</a>.
      </p></dd><dt id="APP-INITDB-ALLOW-GROUP-ACCESS"><span class="term"><code class="option">-g</code><br /></span><span class="term"><code class="option">--allow-group-access</code></span></dt><dd><p>
       Autorise les utilisateurs du même groupe que le propriétaire de
       l'instance à lire tous les fichiers de l'instance créés par
       <code class="command">initdb</code>. Cette option est ignorée sur
       <span class="productname">Windows</span> car ce système ne supporte pas les
       droits de groupe du style <acronym class="acronym">POSIX</acronym>.
      </p></dd><dt><span class="term"><code class="option">--icu-locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique l'identifiant de la locale ICU si le fournisseur de locale ICU
       est utilisé.
      </p></dd><dt id="APP-INITDB-DATA-CHECKSUMS"><span class="term"><code class="option">-k</code><br /></span><span class="term"><code class="option">--data-checksums</code></span></dt><dd><p>
       Utilise des sommes de contrôle sur les pages de données pour aider à la
       détection d'une corruption par le système en entrée/sortie qui serait
       autrement passée sous silence. Activer les sommes de contrôle peut
       causer une pénalité importante sur les performances. Si elle est
       activée, les sommes de contrôle sont calculées pour tous les objets de
       chaque base de données. Tous les échecs lors des vérifications des
       sommes de contrôle seront rapportés dans la vue <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-DATABASE-VIEW" title="28.2.15. pg_stat_database">
       <code class="structname">pg_stat_database</code></a>.
       Voir <a class="xref" href="checksums.html" title="30.2. Sommes de contrôle pour les données">Section 30.2</a> pour les détails.
      </p></dd><dt><span class="term"><code class="option">--locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Configure la locale par défaut pour le cluster. Si cette option n'est
       pas précisée, la locale est héritée de l'environnement d'exécution
       d'<code class="command">initdb</code>. Le support des locales est décrit dans
       <a class="xref" href="locale.html" title="24.1. Support des locales">Section 24.1</a>.
      </p></dd><dt><span class="term"><code class="option">--lc-collate=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-ctype=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-messages=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-monetary=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-numeric=<em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--lc-time=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Même principe que <code class="option">--locale</code>, mais seule la locale de la
       catégorie considérée est configurée.
      </p></dd><dt><span class="term"><code class="option">--no-locale</code></span></dt><dd><p>
       Équivalent à <code class="option">--locale=C</code>.
      </p></dd><dt><span class="term"><code class="option">--locale-provider={<code class="literal">libc</code>|<code class="literal">icu</code>}</code></span></dt><dd><p>
       Cette option configure le fournisseur de locale pour les bases de données
       créées dans la nouvelle instance. Il peut être surchargé dans la commande
       <code class="command">CREATE DATABASE</code> quand de nouvelles bases sont créées
       par la suite.  La valeur par défaut est <code class="literal">libc</code>.
      </p></dd><dt><span class="term"><code class="option">-N</code><br /></span><span class="term"><code class="option">--no-sync</code></span></dt><dd><p>
       Par défaut, <code class="command">initdb</code> attendra que tous les fichiers
       soient correctement écrit sur disque. Cette option permet à
       <code class="command">initdb</code> de quitter sans attendre, ce qui est plus
       rapide, mais ce qui signifie aussi qu'un crash du système
       d'exploitation immédiatement après peut aboutir à une corruption du
       répertoire des données. Cette option n'est réellement utile que pour
       les tests et ne devrait pas être utilisée lors de la mise en place d'un
       serveur en production.
      </p></dd><dt><span class="term"><code class="option">--no-instructions</code></span></dt><dd><p>
       Par défaut, <code class="command">initdb</code> écrira les instructions de
       lancement de l'instance à la fin de son exécution. Cette option
       permet de ne pas afficher ces instructions. Ceci a principalement
       pour cible les outils qui font appel à <code class="command">initdb</code>
       et pour qui ces instructions ont des chances d'être erronées.
      </p></dd><dt><span class="term"><code class="option">--pwfile=<em class="replaceable"><code>nomfichier</code></em></code></span></dt><dd><p>
       Incite <code class="command">initdb</code> à lire le mot de passe du
       superutilisateur à partir d'un fichier. La première ligne du fichier
       est utilisée comme mot de passe.
      </p></dd><dt><span class="term"><code class="option">-S</code><br /></span><span class="term"><code class="option">--sync-only</code></span></dt><dd><p>
       Écrit en toute sécurité tous les fichiers de la base sur disque, puis
       quitte. Ceci ne réalise aucune des opérations normales
       d'<span class="application">initdb</span>.  Habituellement, cette option est
       utile pour s'assurer une restauration fiable après la modification de
       <a class="xref" href="runtime-config-wal.html#GUC-FSYNC">fsync</a> de <code class="literal">off</code> à
       <code class="literal">on</code>.
      </p></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>config</code></em></code><br /></span><span class="term"><code class="option">--text-search-config=<em class="replaceable"><code>config</code></em></code></span></dt><dd><p>
       Définit la configuration par défaut pour la recherche de texte. Voir
       <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TEXT-SEARCH-CONFIG">default_text_search_config</a> pour de plus amples
       informations.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Précise le nom de l'utilisateur défini comme superutilisateur de la
       base de données. Par défaut, c'est le nom de l'utilisateur qui lance
       <code class="command">initdb</code>. Le nom du superutilisateur importe peu, mais
       <span class="systemitem">postgres</span> peut être conservé, même si le nom de
       l'utilisateur système diffère.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--pwprompt</code></span></dt><dd><p>
       Force <code class="command">initdb</code> à demander un mot de passe pour le
       superutilisateur de la base de données. Cela n'a pas d'importance
       lorsqu'aucune authentification par mot de passe n'est envisagée. Dans
       le cas contraire, l'authentification par mot de passe n'est pas
       utilisable tant qu'un mot de passe pour le superutilisateur n'est pas
       défini.
      </p></dd><dt><span class="term"><code class="option">-X <em class="replaceable"><code>répertoire</code></em></code><br /></span><span class="term"><code class="option">--waldir=<em class="replaceable"><code>répertoire</code></em></code></span></dt><dd><p>
       Définit le répertoire de stockage des journaux de transactions.
      </p></dd><dt><span class="term"><code class="option">--wal-segsize=<em class="replaceable"><code>size</code></em></code></span></dt><dd><p>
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

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d</code><br /></span><span class="term"><code class="option">--debug</code></span></dt><dd><p>
       Affiche les informations de débogage du processus amorce et quelques
       autres messages de moindre intérêt pour le grand public. Le processus
       amorce est le programme qu'<code class="command">initdb</code> lance pour créer
       les tables catalogues. Cette option engendre une quantité considérable
       de messages ennuyeux.
      </p></dd><dt><span class="term"><code class="option">--discard-caches</code></span></dt><dd><p>
       Exécute le processus bootstrap avec l'option
       <code class="literal">debug_discard_caches=1</code>. Ceci prend beaucoup de
       temps et doit seulement être utilisé pour des séances de débugage
       intense.
      </p></dd><dt><span class="term"><code class="option">-L <em class="replaceable"><code>répertoire</code></em></code></span></dt><dd><p>
       Indique à <code class="command">initdb</code> où trouver les fichiers d'entrée
       nécessaires à l'initialisation du cluster. En temps normal, cela n'est
       pas nécessaire. Un message est affiché lorsque leur emplacement doit
       être indiqué de manière explicite.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--no-clean</code></span></dt><dd><p>
       Par défaut, lorsqu'<code class="command">initdb</code> rencontre une erreur qui
       l'empêche de finaliser la création du cluster, le programme supprime
       tous les fichiers créés avant l'erreur. Cette option désactive le
       nettoyage. Elle est utile pour le débogage.
      </p></dd></dl></div><p>
  </p><p>
   D'autres options :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">initdb</span> puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">initdb</span>, puis quitte
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.5.3.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATA</code></span></dt><dd><p>
      Indique le répertoire de stockage de la grappe de bases de
      données ; peut être surchargé avec l'option <code class="option">-D</code>.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd><dt><span class="term"><code class="envar">TZ</code></span></dt><dd><p>
      Précise le fuseau horaire par défaut de l'instance. Cette valeur doit
      être un nom complet de fuseau horaire (voir <a class="xref" href="datatype-datetime.html#DATATYPE-TIMEZONES" title="8.5.3. Fuseaux horaires">Section 8.5.3</a>).
     </p></dd></dl></div></div>

## Notes { id="id-1.9.5.3.8" }

<div class="pgContent"><p>
   <code class="command">initdb</code> peut aussi être appelé avec <code class="command">pg_ctl
    initdb</code>.
  </p></div>

## Voir aussi { id="id-1.9.5.3.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a>, <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a>, <a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a></span></div>
