---
title: "pg_recvlogical"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_recvlogical</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgrecvlogical.html">17</a> / <a href="../16/app-pgrecvlogical.html">16</a> / <a href="../15/app-pgrecvlogical.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pgreceivewal.html" title="pg_receivewal">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgrestore.html" title="pg_restore">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_receivewal</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_restore</span></td></tr></table></div><a id="APP-PGRECVLOGICAL"></a><div class="titlepage"></div><a id="id-1.9.4.18.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_recvlogical</span></span>

<div class="pgContent"><p>pg_recvlogical — contrôle les flux de décodage logique de <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.18.4.1"><code class="command">pg_recvlogical</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="id-1.9.4.18.5" }

<div class="pgContent"><p>
   <code class="command">pg_recvlogical</code> contrôle des slots de réplication pour le
   décodage logique et envoie les données par flux depuis ces slots de
   réplication.
  </p><p>
   Il crée une connexion en mode réplication, et est donc sujet aux même
   contraintes que <a class="xref" href="app-pgreceivewal.html" title="pg_receivewal"><span class="refentrytitle"><span class="application">pg_receivewal</span></span></a>, en plus de celles de la
   réplication logique (voir <a class="xref" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47</a>).
  </p><p>
   <code class="command">pg_recvlogical</code> n'a pas d'équivalent aux modes
   d'interface SQL de décodage logique peek et get. Il envoie des confirmation
   de rejeu pour les données de manière paresseuse quand il les reçoit et lors
   d'un arrêt propre.  Pour examiner les données en attente d'un slot sans les
   consommer, utilisez <a class="link" href="functions-admin.html#FUNCTIONS-REPLICATION" title="9.28.6. Fonctions de gestion de la réplication"><code class="function">pg_logical_slot_peek_changes</code></a>.
  </p><p>
   En absence d'erreurs fatales, <span class="application">pg_recvlogical</span>
   s'exécutera jusqu'à ce qu'il soit arrêté par le signal
   <span class="systemitem">SIGINT</span>
   (<span class="keycap"><strong>Control</strong></span>+<span class="keycap"><strong>C</strong></span>)
   ou par le signal <span class="systemitem">SIGTERM</span>.
  </p></div>

## Options { id="id-1.9.4.18.6" }

<div class="pgContent"><p>
   Au moins une des options suivantes doit être indiquée pour sélectionner une
   action :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--create-slot</code></span></dt><dd><p>
       Crée un nouveau slot de réplication avec le nom spécifié avec
       <code class="option">--slot</code>, utilisant le plugin de sortie spécifié avec
       <code class="option">--plugin</code>, pour la base de données spécifiée par
       <code class="option">--dbname</code>.
      </p><p>
       Les options <code class="option">--slot</code> et <code class="option">--dbname</code> sont
       requises pour cette action.
      </p><p>
       Les options <code class="option">--enable-two-phase</code> et <code class="option">--enable-failover</code>
       peuvent être utilisées avec <code class="option">--create-slot</code>.
      </p></dd><dt><span class="term"><code class="option">--drop-slot</code></span></dt><dd><p>
       Supprime le slot de réplication dont le nom est spécifié avec l'option
       <code class="option">--slot</code>, puis quitte.
      </p><p>
       L'option <code class="option">--slot</code> est nécessaire pour cette action.
      </p></dd><dt><span class="term"><code class="option">--start</code></span></dt><dd><p>
       Commence le transfert des modifications à partir du slot de réplication
       spécifié par l'option <code class="option">--slot</code>, et continue jusqu'à être
       arrêté par un signal. Si le flux de modifications côté serveur se
       termine avec un arrêt du serveur ou une déconnexion, tente de nouveau
       dans une boucle, sauf si l'option <code class="option">--no-loop</code> est
       ajoutée.
      </p><p>
       Les options <code class="option">--slot</code> et <code class="option">--dbname</code>,
       <code class="option">--file</code> sont nécessaires pour cette action.
      </p><p>
       Le format du flux est déterminé par le plugin en sortie indiqué lors de
       la création du slot.
      </p><p>
       La connexion doit se faire sur la même base de données que celle
       utilisée pour créer le slot.
      </p></dd></dl></div><p>
  </p><p>
   Les actions <code class="option">--create-slot</code> et <code class="option">--start</code>
   peuvent être utilisées ensemble. <code class="option">--drop-slot</code> ne peut pas
   être combinée avec une autre action.
  </p><p>
   L'option de ligne de commande suivante contrôle l'emplacement et le format
   de sortie ainsi que les autres comportements de la réplication :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--enable-failover</code></span></dt><dd><p>
       Active la synchronisation du slot avec les standbys. Cette option
       peut seulement être utilisée avec <code class="option">--create-slot</code>.
      </p></dd><dt><span class="term"><code class="option">-f <em class="replaceable"><code>nom_fichier</code></em></code><br /></span><span class="term"><code class="option">--file=<em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
       Écrit les données de transactions reçues et décodées dans ce fichier.
       Utiliser <code class="literal">-</code> pour la sortie standard
       (<span class="systemitem">stdout</span>).
      </p><p>
       Ce paramètre est nécessaire pour <code class="option">--start</code>.
      </p></dd><dt><span class="term"><code class="option">-F <em class="replaceable"><code>interval_secondes</code></em></code><br /></span><span class="term"><code class="option">--fsync-interval=<em class="replaceable"><code>interval_secondes</code></em></code></span></dt><dd><p>
       Précise la fréquence des appels à <code class="function">fsync()</code> par
       <span class="application">pg_recvlogical</span> pour s'assurer que le fichier
       en sortie est à coup sûr sur disque.
      </p><p>
       De temps en temps, le serveur demande au client de réaliser les
       écritures et de rapporter sa position au serveur. Ce paramètre permet
       d'aller au-delà, pour réaliser des écritures plus fréquentes.
      </p><p>
       Indiquer un intervalle de <code class="literal">0</code> désactive tous les
       appels à <code class="function">fsync()</code>. Le serveur est toujours informé
       de la progression. Dans ce cas, des données peuvent être perdues en cas
       de crash.
      </p></dd><dt><span class="term"><code class="option">-I <em class="replaceable"><code>lsn</code></em></code><br /></span><span class="term"><code class="option">--startpos=<em class="replaceable"><code>lsn</code></em></code></span></dt><dd><p>
       Dans le mode <code class="option">--start</code>, la réplication commence à la
       position LSN désignée. Pour les détails de son effet, voir la
       documentation dans <a class="xref" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47</a> et <a class="xref" href="protocol-replication.html" title="54.4. Protocole de réplication en flux">Section 54.4</a>. Ignoré dans les autres modes.
      </p></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>lsn</code></em></code><br /></span><span class="term"><code class="option">--endpos=<em class="replaceable"><code>lsn</code></em></code></span></dt><dd><p>
       Dans le mode <code class="option">--start</code>, l'outil arrête automatiquement
       la réplication et quitte avec un code retour normal 0 quand il atteint
       le LSN spécifié.  S'il est spécifié et que le mode
       <code class="option">--start</code> n'est pas demandé, une erreur est levée.

      </p><p>
       S'il y a un enregistrement avec le LSN strictement égal à
       <em class="replaceable"><code>lsn</code></em>, l'enregistrement sera produit.
      </p><p>
       L'option <code class="option">--endpos</code> n'est pas au courant des limites
       de transaction et pourrait tronquer en partie la sortie d'une
       transaction. Toute transaction partiellement produite ne sera pas
       consommée et sera rejouée de nouveau quand le slot sera de nouveau lu.
       Les messages individuels ne sont jamais tronqués.
      </p></dd><dt><span class="term"><code class="option">--if-not-exists</code></span></dt><dd><p>
       Ne renvoie pas une erreur quand <code class="option">--create-slot</code> est
       spécifié et qu'un slot de ce nom existe déjà.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--no-loop</code></span></dt><dd><p>
       Quand la connexion au serveur est perdue, ne pas tenter de nouveau dans
       une boucle, mais quitte simplement.
      </p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>nom</code></em>[=<em class="replaceable"><code>valeur</code></em>]</code><br /></span><span class="term"><code class="option">--option=<em class="replaceable"><code>nom</code></em>[=<em class="replaceable"><code>valeur</code></em>]</code></span></dt><dd><p>
       Passe l'option <em class="replaceable"><code>nom</code></em> au plugin en sortie avec
       la <em class="replaceable"><code>valeur</code></em> si elle est spécifiée. Des options
       existent mais leurs effets dépendent du plugin utilisé en sortie.
      </p></dd><dt><span class="term"><code class="option">-P <em class="replaceable"><code>plugin</code></em></code><br /></span><span class="term"><code class="option">--plugin=<em class="replaceable"><code>plugin</code></em></code></span></dt><dd><p>
       Lors de la création du slot, utiliser la sortie de plugin de décodage
       spécifiée. Voir <a class="xref" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47</a>. Cette option n'a pas
       d'effet si le slot existe déjà.
      </p></dd><dt><span class="term"><code class="option">-s <em class="replaceable"><code>intervalle_en_seconde</code></em></code><br /></span><span class="term"><code class="option">--status-interval=<em class="replaceable"><code>intervalle_en_seconde</code></em></code></span></dt><dd><p>
       Cette option a le même effet que l'option du même nom dans <a class="xref" href="app-pgreceivewal.html" title="pg_receivewal"><span class="refentrytitle"><span class="application">pg_receivewal</span></span></a>. Voir la description à cet endroit.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>nom_slot</code></em></code><br /></span><span class="term"><code class="option">--slot=<em class="replaceable"><code>nom_slot</code></em></code></span></dt><dd><p>
       Dans le mode <code class="option">--start</code>, utilise le slot de réplication
       logique existant nommé <em class="replaceable"><code>nom_slot</code></em>. Dans le
       mode <code class="option">--create-slot</code>, créer le slot de réplication avec
       ce nom. Dans le mode <code class="option">--drop-slot</code>, supprime le slot de
       ce nom.
      </p><p>
       Ce paramètre est nécessaire quelque soit l'action.
      </p></dd><dt><span class="term"><code class="option">-t</code><br /></span><span class="term"><code class="option">--enable-two-phase</code><br /></span><span class="term"><code class="option">--two-phase</code> (obsolète)</span></dt><dd><p>
       Active le décodage des transactions préparées. Cette option devrait
       uniquement être indiquée avec <code class="option">--create-slot</code>
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Active le mode verbeux.
      </p></dd></dl></div><p>

  </p><p>
   Les options suivantes en ligne de commande contrôlent les paramètres de
   connexion à la base de données.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       La base de données où se connecter. Voir la description des actions de
       sa signification.  Ce nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p><p>
       Ce paramètre est nécessaire pour <code class="option">--create-slot</code> et
       <code class="option">--start</code>.
      </p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>alias-ou-ip</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>alias-ou-ip</code></em></code></span></dt><dd><p>
       Indique le nom d'hôte du serveur. Si la valeur commence avec un slash,
       elle est utilisée comme nom du répertoire pour le socket de domaine
       Unix. La valeur par défaut est récupérée de la variable d'environnement
       <code class="envar">PGHOST</code>. Si cette dernière n'est pas configurée, une
       connexion par socket de domaine Unix est tentée.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Indique le port TCP ou l'extension du fichier de socket de domaine
       Unix, sur lequel le serveur écoute les connexions entrantes. La valeur
       par défaut correspond à la valeur de la variable d'environnement
       <code class="envar">PGPORT</code>. Si cette variable n'est pas configurée, une
       valeur compilée est prise en compte.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Le nom d'utilisateur utilisé pour la connexion. Sa valeur par défaut
       est le nom de l'utilisateur du système d'exploitation.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur requiert une
       authentification par mot de passe et qu'un mot de passe n'est pas
       disponible par d'autres moyens tels que le fichier
       <code class="filename">.pgpass</code>, la tentative de connexion échouera. Cette
       option peut être utile dans les jobs programmés et dans les scripts où
       aucun utilisateur n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">pg_recvlogical</span> à demander un mot de
       passe avant de se connecter à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire, car
       <span class="application">pg_recvlogical</span> demandera automatiquement un
       mot de passe si le serveur requiert une authentification par mot de
       passe. Néanmoins, <span class="application">pg_recvlogical</span> gaspillera
       une tentative de connexion pour trouver que le serveur a besoin d'un
       mot de passe. Dans certains cas, il est préférable d'utiliser l'option
       <code class="option">-W</code> pour éviter la tentative de connexion
       supplémentaire.
      </p></dd></dl></div><p>
  </p><p>
   Les options supplémentaires suivantes sont disponibles :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_recvlogical</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de <span class="application">
        pg_recvlogical</span>, puis quitte.
      </p></dd></dl></div><p>
  </p></div>

## Code de sortie { id="id-1.9.4.18.7" }

<div class="pgContent"><p>
   <span class="application">pg_recvlogical</span> quittera avec le code 0 s'il
   est arrêté par les signaux <span class="systemitem">SIGINT</span> ou
   <span class="systemitem">SIGTERM</span>. (C'est la façon normale de l'arrêter, donc
   ce n'est pas une erreur.) Pour les erreurs fatales ou les autres signaux,
   le code de sortie sera différent de zéro.
  </p></div>

## Environnement { id="id-1.9.4.18.8" }

<div class="pgContent"><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise les variables
   d'environnement supportées par <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).

  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut
   utiliser les couleurs dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code>,
   <code class="literal">never</code>.
  </p></div>

## Notes { id="id-1.9.4.18.9" }

<div class="pgContent"><p>
   <span class="application">pg_recvlogical</span> conservera les droits du groupe
   sur les fichiers en sortie si les droits du groupe sont activés sur
   l'instance source.
  </p><p>
   Quand <span class="application">pg_recvlogical</span> reçoit un signal
   <span class="systemitem">SIGHUP</span>, il ferme le fichier de sortie courant et en ouvre
   un nouveau en utilisant le nom de fichier indiqué par l'option
   <code class="option">--file</code>. Ceci nous permet de changer le fichier en sortie en
   renommant tout d'abord le fichier en cours puis en envoyant un signal
   <span class="systemitem">SIGHUP</span> à <span class="application">pg_recvlogical</span>.
  </p></div>

## Exemples { id="id-1.9.4.18.10" }

<div class="pgContent"><p>
   Voir <a class="xref" href="logicaldecoding-example.html" title="47.1. Exemples de décodage logique">Section 47.1</a> pour un exemple.
  </p></div>

## Voir aussi { id="id-1.9.4.18.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgreceivewal.html" title="pg_receivewal"><span class="refentrytitle"><span class="application">pg_receivewal</span></span></a></span></div>
