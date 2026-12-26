<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.2. Créer un groupe de base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="postgres-user.html" title="19.1. Compte utilisateur PostgreSQL" /><link rel="next" href="server-start.html" title="19.3. Lancer le serveur de bases de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Créer un groupe de base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="postgres-user.html" title="19.1. Compte utilisateur PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="server-start.html" title="19.3. Lancer le serveur de bases de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.1. Compte utilisateur <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.3. Lancer le serveur de bases de données</td></tr></table></div><div class="sect1" id="CREATING-CLUSTER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.2. Créer un groupe de base de données <a href="#CREATING-CLUSTER" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="creating-cluster.html#CREATING-CLUSTER-MOUNT-POINTS">19.2.1. Utilisation de systèmes de fichiers secondaires</a></span></dt><dt><span class="sect2"><a href="creating-cluster.html#CREATING-CLUSTER-FILESYSTEM">19.2.2. Systèmes de fichiers</a></span></dt></dl></div><a id="id-1.6.6.5.2" class="indexterm"></a><a id="id-1.6.6.5.3" class="indexterm"></a><p>
   Avant de faire quoi que ce soit, vous devez initialiser un emplacement de
   stockage pour la base de données. Nous appelons ceci un <em class="firstterm">groupe de
   bases de données</em> (le standard <acronym class="acronym">SQL</acronym> utilise le
   terme de groupe de catalogues). Un groupe de bases de données est une
   collection de bases données et est géré par une seule instance d'un serveur
   de bases de données en cours d'exécution. Après initialisation, un groupe de
   bases de données contiendra une base de données nommée
   <code class="literal">postgres</code>, qui a pour but d'être la base de données par
   défaut utilisée par les outils, les utilisateurs et les applications tiers.
   Le serveur de la base de données lui-même ne requiert pas la présence de la
   base de données <code class="literal">postgres</code> mais beaucoup d'outils supposent
   son existence.  Il existe deux bases de données supplémentaires créées dans
   chaque instance lors de l'initialisation. Elles ont pour nom
   <code class="literal">template1</code> et <code class="literal">template0</code>.  Comme leur nom
   le suggère, elles seront utilisées comme modèle pour les bases de données
   créées après ; elles ne devraient pas être utilisées pour un vrai
   travail (voir le <a class="xref" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Chapitre 23</a> pour des informations
   sur la création de nouvelles bases de données dans l'instance).
  </p><p>
   En terme de système de fichiers, un groupe de bases de données est un
   simple répertoire sous lequel les données seront stockées. Nous l'appelons
   le <em class="firstterm">répertoire de données</em> ou l'<em class="firstterm">emplacement
    des données</em>. Le choix de cet emplacement vous appartient
   complètement. Il n'existe pas de valeur par défaut bien que les
   emplacements tels que <code class="filename">/usr/local/pgsql/data</code> ou
   <code class="filename">/var/lib/pgsql/data</code> sont populaires. Le répertoire de
   données doit être initialisé avant d'être utilisé, en utilisant le
   programme <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a><a id="id-1.6.6.5.5.6" class="indexterm"></a> qui
   est installé avec <span class="productname">PostgreSQL</span>.
  </p><p>
   Si vous utilisez une version pré-packagée de
   <span class="productname">PostgreSQL</span>, il pourrait bien avoir une
   convention spécifique pour l'emplacement du répertoire de données, et il
   pourrait aussi fournir un script pour créer le répertoire de données. Dans
   ce cas, il est conseillé d'utiliser ce script plutôt que d'exécuter
   directement <code class="command">initdb</code>. Consultez la documentation du paquet
   pour les détails.
  </p><p>
   Pour initialiser un groupe de bases de données, exécutez la commande
   <code class="command">initdb</code> et indiquez l'emplacement désiré sur le système
   de fichiers de l'instance avec l'option <code class="option">-D</code>, par exemple
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>initdb -D /usr/local/pgsql/data</code></strong></pre><p>
   Notez que vous devez exécuter cette commande en étant connecté sous le
   compte de l'utilisateur <span class="productname">PostgreSQL</span> décrit dans
   la section précédente.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Comme alternative à l'option <code class="option">-d</code>, vous pouvez initialiser
    la variable d'environnement <code class="envar">pgdata</code>.
    <a id="id-1.6.6.5.8.1.3" class="indexterm"></a>
   </p></div><p>
   Autrement, vous pouvez exécuter <code class="command">initdb</code> via le programme
   <a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a><a id="id-1.6.6.5.9.3" class="indexterm"></a>
   ainsi :
</p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_ctl -D /usr/local/pgsql/data initdb</code></strong>
   </pre><p>
   C'est peut-être plus intuitif si vous utilisez déjà
   <code class="command">pg_ctl</code> pour démarrer et arrêter le serveur (voir <a class="xref" href="server-start.html" title="19.3. Lancer le serveur de bases de données">Section 19.3</a> pour les détails). Un gros intérêt est de ne
   connaître que cette seule commande pour gérer l'instance du serveur de
   bases de données.
  </p><p>
   <code class="command">initdb</code> tentera de créer le répertoire que vous avez
   spécifié si celui-ci n'existe pas déjà. Bien sûr, cela peut échouer si
   <code class="command">initdb</code> n'a pas les droits pour écrire dans le répertoire
   parent. Il est généralement recommandé que l'utilisateur
   <span class="productname">PostgreSQL</span> soit propriétaire du répertoire des
   données, mais aussi du répertoire parent pour que ce problème ne se
   présente pas. Si le répertoire parent souhaité n'existe pas non plus, vous
   aurez besoin de le créer, en utilisant les droits de l'utilisateur root si
   nécessaire. Le processus pourrait ressembler à ceci :
   </p><pre class="screen">root# <strong class="userinput"><code>mkdir /usr/local/pgsql</code></strong>
root# <strong class="userinput"><code>chown postgres /usr/local/pgsql</code></strong></pre><p>
  </p><p>
   <code class="command">initdb</code> refusera de s'exécuter si le répertoire des données
   existe et contient déjà des fichiers. Cela permet de prévenir tout écrasement
   accidentel d'une installation existante.
  </p><p>
   Comme le répertoire des données contient toutes les données stockées
   dans la base, il est essentiel qu'il soit protégé contre les
   accès non autorisés. En conséquence, <code class="command">initdb</code>
   supprime les droits d'accès à tout le monde sauf à l'utilisateur
   <span class="productname">PostgreSQL</span>, et optionnellement au groupe.
   L'accès au groupe, s'il est autorisé, est en lecture seule.
   Cela permet à un utilisateur non privilégié, du même groupe que le
   propriétaire de l'instance, de faire une sauvegarde des fichiers ou d'effectuer
   des opérations qui ne requièrent qu'un accès en lecture.
  </p><p>
   Notez qu'activer ou désactiver l'accès au groupe sur une instance
   préexistante exige qu'elle soit arrêtée et que les droits soient mis en place
   sur tous les répertoires et fichiers avant de redémarrer <span class="productname">PostgreSQL</span>.

   Sinon, un mélange des droits pourrait exister dans le répertoire de données.
   Pour les instances qui ne donnent accès qu'au propriétaire, les droits
   appropriés sont <code class="literal">0700</code> sur les répertoires et
   <code class="literal">0600</code> sur les fichiers. Pour les instances qui permettent
   aussi la lecture par le groupe, les droits appropriés sont
   <code class="literal">0750</code> sur les répertoires et <code class="literal">0640</code>
   sur les fichiers.
  </p><p>
   Néanmoins, bien que le contenu du répertoire soit sécurisé, la configuration
   d'authentification du client par défaut permet à tout utilisateur local de se
   connecter à la base de données et même à devenir le superutilisateur de
   la base de données. Si vous ne faites pas confiance aux utilisateurs
   locaux, nous vous recommandons d'utiliser une des options <code class="option">-w</code> ou
   <code class="option">--pwprompt</code> de la commande <code class="command">initdb</code> pour
   affecter un mot de passe au superutilisateur de la base de
   données <a id="id-1.6.6.5.14.4" class="indexterm"></a>. De plus, spécifiez <code class="option">-A scram-sha-256</code>
   de façon à ce que la méthode d'authentification
   <code class="literal">trust</code> par défaut ne soit pas utilisée ; ou modifiez le fichier
   <code class="filename">pg_hba.conf</code> généré après l'exécution
   d'<code class="command">initdb</code> (d'autres
   approches raisonnables incluent l'utilisation de l'authentification
   <code class="literal">peer</code> ou les droits du système de fichiers pour
   restreindre les connexions. Voir le <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a> pour plus d'informations).
  </p><p>
   <code class="command">initdb</code> initialise aussi la
   locale<a id="id-1.6.6.5.15.2" class="indexterm"></a> par défaut du groupe de bases de
   données. Normalement, elle prends seulement le paramétrage local dans
   l'environnement et l'applique à la base de données initialisée. Il est
   possible de spécifier une locale différente pour la base de données ;
   la <a class="xref" href="locale.html" title="24.1. Support des locales">Section 24.1</a> propose plus d'informations là-dessus.
   L'ordre de tri utilisé par défaut pour ce cluster de bases de données est
   initialisé par <code class="command">initdb</code> et, bien que vous pouvez créer de
   nouvelles bases de données en utilisant des ordres de tris différents, l'ordre
   utilisé dans les bases de données modèle que initdb a créé ne peut pas être
   modifié sans les supprimer et les re-créer. Cela a aussi un impact sur les
   performances pour l'utilisation de locales autres que <code class="literal">c</code>
   ou <code class="literal">posix</code>. Du coup, il est important de faire ce choix
   correctement la première fois.
  </p><p>
   <code class="command">initdb</code> configure aussi le codage par défaut de l'ensemble
   de caractères pour le groupe de bases de données. Normalement, cela doit
   être choisi pour correspondre au paramétrage de la locale. Pour les détails,
   voir la <a class="xref" href="multibyte.html" title="24.3. Support des jeux de caractères">Section 24.3</a>.
  </p><p>
   Les locales différentes de <code class="literal">C</code> et <code class="literal">POSIX</code>
   se basent sur la bibliothèque de collationnement du système pour le tri
   dépendant du jeu de caractères. Cela contrôle l'ordre des clés stockées
   dans les index. Pour cette raison, une instance ne peut pas basculer vers
   une version incompatible de la bibliothèque de collationnement, que ce soit
   pour une restauration d'une sauvegarde PITR mais aussi pour de la
   réplication binaire en flux ou pour un système d'exploitation différent, ou
   une mise à jour du système d'exploitation.
  </p><div class="sect2" id="CREATING-CLUSTER-MOUNT-POINTS"><div class="titlepage"><div><div><h3 class="title">19.2.1. Utilisation de systèmes de fichiers secondaires <a href="#CREATING-CLUSTER-MOUNT-POINTS" class="id_link">#</a></h3></div></div></div><a id="id-1.6.6.5.18.2" class="indexterm"></a><p>
    Beaucoup d'installations créent leur instance dans des systèmes de fichiers
    (volumes) autres que le volume racine de la machine. Si c'est votre choix,
    il est déconseillé d'utiliser le répertoire
    principal de ce volume secondaire (son point de montage) comme répertoire de
    données. Une meilleure pratique est de créer un répertoire au sein
    du point de montage, répertoire possédé par l'utilisateur
    <span class="productname">PostgreSQL</span>, puis de créer le
    répertoire de données à l'intérieur. Ceci évite des problèmes de droits,
    tout particulièrement lors d'opérations comme
    <span class="application">pg_upgrade</span>, et garantit aussi des échecs
    propres si le volume secondaire n'est pas disponible.
   </p></div><div class="sect2" id="CREATING-CLUSTER-FILESYSTEM"><div class="titlepage"><div><div><h3 class="title">19.2.2. Systèmes de fichiers <a href="#CREATING-CLUSTER-FILESYSTEM" class="id_link">#</a></h3></div></div></div><p>
    De manière générale, tout système de fichiers avec une sémantique POSIX
    est utilisable avec PostgreSQL. Les utilisateurs peuvent en choisir
    de différents pour diverses raisons, comme le support du fournisseur,
    la performance ou la familiarité. L'expérience montre que,
    toutes choses égales par ailleurs, on ne doit pas espérer de grosses
    différences de performances ou de comportement en changeant juste de système
    de fichiers ni en faisant de petites modifications de sa configuration.
   </p><div class="sect3" id="CREATING-CLUSTER-NFS"><div class="titlepage"><div><div><h4 class="title">19.2.2.1. NFS <a href="#CREATING-CLUSTER-NFS" class="id_link">#</a></h4></div></div></div><a id="id-1.6.6.5.19.3.2" class="indexterm"></a><p>
     Il est possible d'utiliser un système de fichier <acronym class="acronym">NFS</acronym>
     pour le répertoire des données de <span class="productname">PostgreSQL</span>.
     <span class="productname">PostgreSQL</span> ne fait rien de spécial sur un
     un système de fichier <acronym class="acronym">NFS</acronym>, c'est-à-dire qu'il
     suppose un comportement identique à celui de disques connectés locaux.
     <span class="productname">PostgreSQL</span> n'utilise aucune fonctionnalité
     connue pour un comportement non standard sur <acronym class="acronym">NFS</acronym>,
     comme le verrouillage de fichier.
    </p><p>
     Le seul pré-requis ferme pour l'utilisation de <acronym class="acronym">NFS</acronym>
     avec <span class="productname">PostgreSQL</span> est que celui-ci soit
     monté avec l'option <code class="literal">hard</code>. Avec cette option,
     des processus peuvent rester <span class="quote">« <span class="quote">pendants</span> »</span> indéfiniment
     s'il y a des problèmes réseau ;cette configuration nécessite donc
     une mise en place soigneuse.
     L'option <code class="literal">soft</code> interrompra les appels système
     en cas de problème réseau, mais <span class="productname">PostgreSQL</span>
     ne répétera pas ces appels interrompus ; une telle interruption
     mènera donc à la levée d'une erreur d'entrée-sortie.
    </p><p>
     Il n'est pas nécessaire d'utiliser l'option de montage <code class="literal">sync</code>.
     Le comportement de <code class="literal">async</code> est suffisant car
     <span class="productname">PostgreSQL</span> génère des appels <code class="literal">fsync</code>
     quand c'est approprié pour purger les caches en écriture.
     (C'est analogue au fonctionnement sur un système de fichiers local).
     Cependant, il est fortement conseillé d'utiliser l'option
     <code class="literal">sync</code> pour l'export depuis le
     <span class="emphasis"><em>serveur</em></span> NFS sur les systèmes où elle existe
     (principalement Linux).
     Sinon, il n'y a pas de garantie qu'un <code class="literal">fsync</code>,
     ou son équivalent, sur le client NFS, atteigne le stockage permanent du
     serveur, ce qui causerait une corruption, comme si on tournait avec
      <a class="xref" href="runtime-config-wal.html#GUC-FSYNC">fsync</a> à off.
     Les valeurs par défaut des options de montage et d'export diffèrent selon
     les fournisseurs et les versions ; il est donc recommandé de les
     vérifier, voire de les préciser explicitement pour lever toute
     ambiguïté.
    </p><p>
     Dans certains cas, un stockage externe peut être utilisé soit par NFS,
     soit par un protocole de plus bas niveau comme iSCSI.
     Dans ce dernier cas, le stockage apparaît comme un périphérique par bloc
     et n'importe quel système de fichiers peut y être créé.
     Cette approche peut éviter au DBA de gérer les particularités du NFS,
     mais la complexité de la gestion du stockage distant est bien sûr
     repoussée à un autre niveau.
    </p></div></div></div></div></body></html>