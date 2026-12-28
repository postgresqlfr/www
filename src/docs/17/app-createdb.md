---
title: "createdb"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">createdb</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-createdb.html">18</a> / <strong>17</strong> / <a href="../16/app-createdb.html">16</a> / <a href="../15/app-createdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-clusterdb.html" title="clusterdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> clusterdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-createdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-createuser.html" title="createuser">createuser <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-CREATEDB"></a><div class="titlepage"></div><a id="id-1.9.4.4.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">createdb</span></span>

<div class="pgContent"><p>createdb — Créer une nouvelle base de données <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.4.4.1"><code class="command">createdb</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nom_base</code></em>] [<em class="replaceable"><code>description</code></em>]</p></div></div>

## Description { id="R1-APP-CREATEDB-1" }

<div class="pgContent"><p>
   <span class="application">createdb</span> crée une nouvelle base de données.
  </p><p>
   Normalement, l'utilisateur de la base de données qui exécute cette commande
   devient le propriétaire de la nouvelle base de données. Néanmoins, un
   propriétaire différent peut être spécifié via l'option <code class="option">-O</code>,
   sous réserve que l'utilisateur qui lance la commande ait les droits
   appropriés.
  </p><p>
   <span class="application">createdb</span> est un enrobage de la commande
   <acronym class="acronym">SQL</acronym> <a class="link" href="sql-createdatabase.html" title="CREATE DATABASE"><code class="command">CREATE
   DATABASE</code></a>. Il n'y a pas
   de réelle différence entre la création de bases de données par cet outil ou
   à l'aide d'autres méthodes d'accès au serveur.
  </p></div>

## Options { id="id-1.9.4.4.6" }

<div class="pgContent"><p>
   <span class="application">createdb</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_base</code></em></span></dt><dd><p>
       Le nom de la base de données à créer. Le nom doit être unique parmi
       toutes les bases de données <span class="productname">PostgreSQL</span> de ce
       groupe. La valeur par défaut est le nom de l'utilisateur courant.
      </p></dd><dt><span class="term"><em class="replaceable"><code>description</code></em></span></dt><dd><p>
       Le commentaire à associer à la base de données créée.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>tablespace</code></em></code><br /></span><span class="term"><code class="option">--tablespace=<em class="replaceable"><code>tablespace</code></em></code></span></dt><dd><p>
       Le tablespace par défaut de la base de données (la syntaxe prise en
       compte est la même que celle d'un identifiant qui accepte les
       guillemets doubles).
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Les commandes engendrées par <span class="application">createdb</span> et
       envoyées au serveur sont affichées.
      </p></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       L'encodage des caractères à utiliser dans la base de données. Les jeux
       de caractères supportés par le serveur
       <span class="productname">PostgreSQL</span> sont décrits dans <a class="xref" href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED" title="23.3.1. Jeux de caractères supportés">Section 23.3.1</a>.
      </p></dd><dt><span class="term"><code class="option">-l <em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique la locale à utiliser dans cette base de données. C'est
       équivalent à préciser à la fois <code class="option">--lc-collate</code>,
       <code class="option">--lc-ctype</code> et <code class="option">--icu-locale</code> avec la
       même valeur. Certaines locales sont seulment valides pour ICU et doivent
       être configurées avec <code class="option">--icu-locale</code>.
      </p></dd><dt><span class="term"><code class="option">--lc-collate=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique le paramètre LC_COLLATE utilisé pour cette base de données.
      </p></dd><dt><span class="term"><code class="option">--lc-ctype=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique le paramètre LC_CTYPE utilisé pour cette base de données.
      </p></dd><dt><span class="term"><code class="option">--builtin-locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique le nom de la locale quand le fournisseur natif est utilisé.
       Le support de la locale est décrit dans
       <a class="xref" href="locale.html" title="23.1. Support des locales">Section 23.1</a>.
      </p></dd><dt><span class="term"><code class="option">--icu-locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique l'identifiant de la locale ICU à utiliser pour cette base de
       données si le fournisseur de locale ICU est sélectionnée.
      </p></dd><dt><span class="term"><code class="option">--icu-rules=<em class="replaceable"><code>rules</code></em></code></span></dt><dd><p>
       Indique des règles de collation supplémentaires pour personnaliser
       le comportement de la collation par défaut de cette base de données.
       Ceci est uniquement supporté par ICU.
      </p></dd><dt><span class="term"><code class="option">--locale-provider={<code class="literal">builtin</code>|<code class="literal">libc</code>|<code class="literal">icu</code>}</code></span></dt><dd><p>
       Indique le fournisseur de locale pour la collation par défaut de la
       base de données.
      </p></dd><dt><span class="term"><code class="option">-O <em class="replaceable"><code>propriétaire</code></em></code><br /></span><span class="term"><code class="option">--owner=<em class="replaceable"><code>propriétaire</code></em></code></span></dt><dd><p>
       Le propriétaire de la base de données. (la syntaxe prise en compte est
       la même que celle d'un identifiant qui accepte les guillemets doubles).
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>strategy</code></em></code><br /></span><span class="term"><code class="option">--strategy=<em class="replaceable"><code>strategy</code></em></code></span></dt><dd><p>
       Indique la stratégie de création de la base. Voir <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-STRATEGY">CREATE DATABASE STRATEGY</a> pour plus de détails.
      </p></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>modèle</code></em></code><br /></span><span class="term"><code class="option">--template=<em class="replaceable"><code>modèle</code></em></code></span></dt><dd><p>
       La base de données modèle. (la syntaxe prise en compte est la même que
       celle d'un identifiant qui accepte les guillemets doubles)
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">createdb</span> puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">createdb</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   Les options <code class="option">-D</code>, <code class="option">-l</code>, <code class="option">-E</code>,
   <code class="option">-O</code> et <code class="option">-T</code> correspondent aux options de la
   commande SQL sous-jacente <a class="link" href="sql-createdatabase.html" title="CREATE DATABASE"><code class="command">CREATE
   DATABASE</code></a>, à consulter pour plus d'informations sur ces options.
  </p><p>
   <span class="application">createdb</span> accepte aussi les arguments suivants en
   ligne de commande, pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Le nom de l'hôte sur lequel le serveur est en cours d'exécution. Si la
       valeur commence avec un slash (NDT : barre oblique, /), elle est
       utilisée comme répertoire du socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Le port TCP ou l'extension du fichier socket de domaine Unix local sur
       lequel le serveur attend les connexions.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Le nom de l'utilisateur utilisé pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une
       autre façon (par exemple avec le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile pour
       les scripts où aucun utilisateur n'est présent pour saisir un mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">createdb</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">createdb</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">createdb</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom_base_maintenance</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base de donnée à laquelle se connecter pour créer
       la nouvelle base de donnée. Si elle n'est pas spécifiée, la base de
       données <code class="literal">postgres</code> est utilisée ; si elle
       n'existe pas (ou si il s'agit du nom de la nouvelle base à créer), la
       base <code class="literal">template1</code> sera utilisée.
       Ce nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.4.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code></span></dt><dd><p>
      S'il est configuré, précise le nom de la base de données à créer.
      Peut-être surchargé sur la ligne de commande.
     </p></dd><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut. <code class="envar">PGUSER</code> détermine
      aussi le nom de la base de données à créer si ce dernier n'est pas
      spécifié sur la ligne de commande ou par <code class="envar">PGDATABASE</code>.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p></div>

## Diagnostics { id="id-1.9.4.4.8" }

<div class="pgContent"><p>
   En cas de difficulté, on peut se référer à <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> qui
   présentent les problèmes éventuels et les messages d'erreurs. Le serveur de
   bases de données doit être en cours d'exécution sur l'hôte cible. De plus,
   tous les paramètres de connexion et variables d'environnement par défaut
   utilisés par la bibliothèque d'interface <span class="application">libpq</span>
   s'appliquent.
  </p></div>

## Exemples { id="id-1.9.4.4.9" }

<div class="pgContent"><p>
   Créer la base de données <code class="literal">demo</code> sur le serveur de bases de
   données par défaut :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>createdb demo</code></strong>
   </pre><p>
  </p><p>
   Créer la base de données <code class="literal">demo</code> sur le serveur hébergé sur
   l'hôte <code class="literal">eden</code>, port 5000, en utilisant la base de données
   modèle <code class="literal">template0</code>,  voici la commande en ligne de
   commande ainsi que la commande SQL sous-jacente :
   </p><pre class="screen">
   <code class="prompt">$ </code><strong class="userinput"><code>createdb -p 5000 -h eden -T template0 -e demo</code></strong>
<code class="computeroutput">CREATE DATABASE demo TEMPLATE template0;</code>
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.4.4.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-dropdb.html" title="dropdb"><span class="refentrytitle"><span class="application">dropdb</span></span></a>, <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-clusterdb.html" title="clusterdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> clusterdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-createdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-createuser.html" title="createuser">createuser <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/app-createdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/createdb.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
