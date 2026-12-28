---
title: "createuser"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">createuser</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-createuser.html">18</a> / <a href="../17/app-createuser.html">17</a> / <strong>16</strong> / <a href="../15/app-createuser.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-createdb.html" title="createdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> createdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/app-createuser.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-dropdb.html" title="dropdb">dropdb <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-CREATEUSER"></a><div class="titlepage"></div><a id="id-1.9.4.5.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">createuser</span></span>

<div class="pgContent"><p>createuser — Définir un nouveau compte utilisateur
   <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.5.4.1"><code class="command">createuser</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nom_utilisateur</code></em>]</p></div></div>

## Description { id="id-1.9.4.5.5" }

<div class="pgContent"><p>
   <span class="application">createuser</span> crée un nouvel utilisateur
   <span class="productname">PostgreSQL</span> (ou, plus précisément, un rôle).
   Seuls les superutilisateurs et les utilisateurs disposant du droit
   <code class="literal">CREATEROLE</code> peuvent créer de nouveaux utilisateurs.
   <span class="application">createuser</span> ne peut de ce fait être invoqué que
   par un utilisateur pouvant se connecter en superutilisateur ou en
   utilisateur ayant le droit <code class="literal">CREATEROLE</code>.
  </p><p>
   Pour créer un rôle disposant de l'attribut <code class="literal">SUPERUSER</code>,
   <code class="literal">REPLICATION</code> ou <code class="literal">BYPASSRLS</code>, il est
   impératif de se connecter en superutilisateur ; la connexion avec un
   rôle ne disposant que du droit <code class="literal">CREATEROLE</code> n'est pas
   suffisante.  Être superutilisateur implique la capacité d'outrepasser toutes
   les vérifications de droits d'accès à la base de données ; l'attribut
   <code class="literal">SUPERUSER</code> ne doit pas être accordé à la légère.
   <code class="literal">CREATEROLE</code> donne aussi accès à des <a class="link" href="role-attributes.html#ROLE-CREATION">droits très étendus</a>.
  </p><p>
   <span class="application">createuser</span> est un enrobage de la commande
   <acronym class="acronym">SQL</acronym> <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE
   ROLE</code></a>. Il n'y a pas de
   différence réelle entre la création d'utilisateurs par cet outil ou au
   travers d'autres méthodes d'accès au serveur.
  </p></div>

## Options { id="id-1.9.4.5.6" }

<div class="pgContent"><p>
   <span class="application">createuser</span> accepte les arguments suivant en
   ligne de commande 

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
       Le nom de l'utilisateur à créer. Ce nom doit être différent de tout
       rôle de l'instance courante de <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="option">-a <em class="replaceable"><code>role</code></em></code><br /></span><span class="term"><code class="option">--with-admin=<em class="replaceable"><code>role</code></em></code></span></dt><dd><p>
        Précise un rôle existant qui sera automatiquement ajouté comme membre
        du nouveau rôle avec l'option d'administration, lui donnant le droit
        de faire en sorte que d'autres rôles soient membres du nouveau rôle.
        Plusieurs rôles existants peuvent être indiqués en écrivant plusieurs
        options <code class="option">-a</code>.
       </p></dd><dt><span class="term"><code class="option">-c <em class="replaceable"><code>numéro</code></em></code><br /></span><span class="term"><code class="option">--connection-limit=<em class="replaceable"><code>numéro</code></em></code></span></dt><dd><p>
       Configure le nombre maximum de connexions simultanées pour le nouvel
       utilisateur. Par défaut, il n'y a pas de limite.
      </p></dd><dt><span class="term"><code class="option">-d</code><br /></span><span class="term"><code class="option">--createdb</code></span></dt><dd><p>
       Le nouvel utilisateur est autorisé à créer des bases de données.
      </p></dd><dt><span class="term"><code class="option">-D</code><br /></span><span class="term"><code class="option">--no-createdb</code></span></dt><dd><p>
       Le nouvel utilisateur n'est pas autorisé à créer des bases de données.
       Cela correspond au comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Les commandes engendrées par <span class="application">createuser</span> et
       envoyées au serveur sont affichées.
      </p></dd><dt><span class="term"><code class="option">-E</code><br /></span><span class="term"><code class="option">--encrypted</code></span></dt><dd><p>
       Cette option est obsolète mais est toujours acceptée pour raison de
       compatibilité descendante.
      </p></dd><dt><span class="term"><code class="option">-g <em class="replaceable"><code>role</code></em></code><br /></span><span class="term"><code class="option">--member-of=<em class="replaceable"><code>role</code></em></code><br /></span><span class="term"><code class="option">--role=<em class="replaceable"><code>role</code></em></code> (obsolète)</span></dt><dd><p>
       Indique que le nouveau rôle doit être automatiquement ajouté comme membre
       du rôle existant indiqué. Plusieurs rôles existants peuvent être cités
       en utilisant plusieurs fois l'option <code class="option">-g</code>.
      </p></dd><dt><span class="term"><code class="option">-i</code><br /></span><span class="term"><code class="option">--inherit</code></span></dt><dd><p>
       Le nouveau rôle hérite automatiquement des droits des rôles dont il est
       membre. Comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">-I</code><br /></span><span class="term"><code class="option">--no-inherit</code></span></dt><dd><p>
       Le nouveau rôle n'hérite pas automatiquement des droits des rôles dont
       il est membre.
      </p></dd><dt><span class="term"><code class="option">--interactive</code></span></dt><dd><p>
       Demande le nom de l'utilisateur si aucun n'a été fourni sur la ligne de
       commande, et demande aussi les attributs équivalents aux options
       <code class="option">-d</code>/<code class="option">-D</code>,
       <code class="option">-r</code>/<code class="option">-R</code>,
       <code class="option">-s</code>/<code class="option">-S</code> si les options en ligne de
       commande n'ont pas été explicitement indiquées. (Cela correspond au
       comportement par défaut de PostgreSQL 9.1.)
      </p></dd><dt><span class="term"><code class="option">-l</code><br /></span><span class="term"><code class="option">--login</code></span></dt><dd><p>
       Le nouvel utilisateur est autorisé à se connecter (son nom peut être
       utilisé comme identifiant initial de session). Comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">-L</code><br /></span><span class="term"><code class="option">--no-login</code></span></dt><dd><p>
       Le nouvel utilisateur n'est pas autorisé à se connecter. (Un rôle sans
       droit de connexion est toujours utile pour gérer les droits de la base
       de données.)
      </p></dd><dt><span class="term"><code class="option">-m <em class="replaceable"><code>role</code></em></code><br /></span><span class="term"><code class="option">--with-member=<em class="replaceable"><code>role</code></em></code></span></dt><dd><p>
       Indique un rôle existant qui sera automatiquement ajouté comme membre du
       nouveau rôle. Plusieurs rôles existants peuvent être indiqués en utilisant
       plusieurs fois l'option <code class="option">-m</code>.
      </p></dd><dt><span class="term"><code class="option">-P</code><br /></span><span class="term"><code class="option">--pwprompt</code></span></dt><dd><p>
       L'utilisation de cette option impose à
       <span class="application">createuser</span> d'afficher une invite pour la
       saisie du mot de passe du nouvel utilisateur. Cela n'a pas d'utilité si
       l'authentification par mot de passe n'est pas envisagée.
      </p></dd><dt><span class="term"><code class="option">-r</code><br /></span><span class="term"><code class="option">--createrole</code></span></dt><dd><p>
       Le nouvel utilisateur sera autorisé à créer, modifier, supprimer, ajouter
       un commentaire, modifier le label de sécurité pour d'autres rôles.
       Autrement dit, cet utilisateur aura
       l'attribut <code class="literal">CREATEROLE</code>.  Voir <a class="xref" href="role-attributes.html#ROLE-CREATION">création de rôle</a> pour plus de détails sur les possibilités
       offertes par ce droit.
      </p></dd><dt><span class="term"><code class="option">-R</code><br /></span><span class="term"><code class="option">--no-createrole</code></span></dt><dd><p>
       Le nouvel utilisateur n'est pas autorisé à créer de nouveaux rôles.
       Cela correspond au comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--superuser</code></span></dt><dd><p>
       Le nouvel utilisateur a les privilèges superutilisateur.
      </p></dd><dt><span class="term"><code class="option">-S</code><br /></span><span class="term"><code class="option">--no-superuser</code></span></dt><dd><p>
       Le nouvel utilisateur n'a pas les privilèges superutilisateur. Cela
       correspond au comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">-v <em class="replaceable"><code>timestamp</code></em></code><br /></span><span class="term"><code class="option">--valid-until=<em class="replaceable"><code>timestamp</code></em></code></span></dt><dd><p>
       Configure une date et heure après lesquels le mot de passe du rôle n'est
       plus valide. Par défaut, il n'y a pas de date d'expiration du mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">createuser</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">--bypassrls</code></span></dt><dd><p>
       Le nouvel utilisateur va contourner toutes les politiques de sécurité au
       niveau ligne (RLS).
      </p></dd><dt><span class="term"><code class="option">--no-bypassrls</code></span></dt><dd><p>
       Le nouvel utilisateur ne va pas contourner toutes les politiques de
       sécurité au niveau ligne (RLS).
      </p></dd><dt><span class="term"><code class="option">--replication</code></span></dt><dd><p>
       Le nouvel utilisateur a l'attribut <code class="literal">REPLICATION</code>,
       décrit plus en détails dans la documentation pour <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>. Ceci est la valeur par défaut.
      </p></dd><dt><span class="term"><code class="option">--no-replication</code></span></dt><dd><p>
       Le nouvel utilisateur n'a pas l'attribut
       <code class="literal">REPLICATION</code>, décrit plus en détails dans la
       documentation pour <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">createuser</span> accepte aussi les arguments suivant
   en ligne de commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Le nom de l'hôte sur lequel le serveur est en cours d'exécution. Si la
       valeur commence avec un slash (/), elle est utilisée comme répertoire
       du socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Le port TCP ou l'extension du fichier socket de domaine Unix sur lequel
       le serveur attend des connexions.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Nom de l'utilisateur utilisé pour la connexion (pas celui à créer).
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une
       autre façon (par exemple avec le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile pour
       les scripts où aucun utilisateur n'est présent pour saisir un mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">createuser</span> à demander un mot de passe
       (pour la connexion au serveur, pas pour le mot de passe du nouvel
       utilisateur).
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">createuser</span> demandera automatiquement un mot
       de passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">createuser</span> perdra une tentative
       de connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.5.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p></div>

## Diagnostics { id="id-1.9.4.5.8" }

<div class="pgContent"><p>
   En cas de problèmes, on peut consulter <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a> et
   <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> qui fournissent des informations sur les
   problèmes potentiels et les messages d'erreur. Le serveur de la base de
   données doit être en cours d'exécution sur l'hôte cible. De plus, tout
   paramétrage de connexion par défaut et toute variable d'environnement
   utilisée par le client de la bibliothèque <span class="application">libpq</span>
   s'applique.
  </p></div>

## Exemples { id="id-1.9.4.5.9" }

<div class="pgContent"><p>
   Créer un utilisateur <code class="literal">joe</code> sur le serveur de bases de
   données par défaut :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>createuser joe</code></strong>
   </pre><p>
  </p><p>
   Pour créer un utilisateur <code class="literal">joe</code> sur le serveur de base de
   données avec le mode interactif :
   </p><pre class="screen">
<code class="prompt">$ </code><strong class="userinput"><code>createuser --interactive joe</code></strong>
<code class="computeroutput">Shall the new role be a superuser? (y/n) </code><strong class="userinput"><code>n</code></strong>
<code class="computeroutput">Shall the new role be allowed to create databases? (y/n) </code><strong class="userinput"><code>n</code></strong>
<code class="computeroutput">Shall the new role be allowed to create more new roles? (y/n) </code><strong class="userinput"><code>n</code></strong>
   </pre><p>
  </p><p>
   Créer le même utilisateur, <code class="literal">joe</code>, sur le serveur
   <code class="literal">eden</code>, port 5000, sans interaction, avec affichage de la
   commande sous-jacente :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>createuser -h eden -p 5000 -S -D -R -e joe</code></strong>
<code class="computeroutput">CREATE ROLE joe NOSUPERUSER NOCREATEDB NOCREATEROLE INHERIT LOGIN;</code>
   </pre><p>
  </p><p>
   Créer l'utilisateur <code class="literal">joe</code>, superutilisateur, et lui
   affecter immédiatement un mot de passe :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>createuser -P -s -e joe</code></strong>
<code class="computeroutput">Enter password for new role: </code><strong class="userinput"><code>xyzzy</code></strong>
<code class="computeroutput">Enter it again: </code><strong class="userinput"><code>xyzzy</code></strong>
+<code class="computeroutput">CREATE ROLE joe PASSWORD 'SCRAM-SHA-256$4096:44560wPMLfjqiAzyPDZ/eQ==$4CA054rZlSFEq8Z3FEhToBTa2X6KnWFxFkPwIbKoDe0=:L/nbSZRCjp6RhOhKK56GoR1zibCCSePKshCJ9lnl3yw=' SUPERUSER CREATEDB CREATEROLE INHERIT LOGIN;</code>
   </pre><p>
   Dans l'exemple ci-dessus, le nouveau mot de passe n'est pas affiché
   lorsqu'il est saisi. Il ne l'est ici que pour plus de clareté. Comme vous
   le voyez, le mot de passe est chiffré avant d'être envoyé au client.
  </p></div>

## Voir aussi { id="id-1.9.4.5.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-dropuser.html" title="dropuser"><span class="refentrytitle"><span class="application">dropuser</span></span></a>, <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>, <a class="xref" href="runtime-config-client.html#GUC-CREATEROLE-SELF-GRANT">createrole_self_grant</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-createdb.html" title="createdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> createdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/app-createuser.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-dropdb.html" title="dropdb">dropdb <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/app-createuser.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/createuser.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
