---
title: "reindexdb"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">reindexdb</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-reindexdb.html">18</a> / <a href="../17/app-reindexdb.html">17</a> / <strong>16</strong> / <a href="../15/app-reindexdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-psql.html" title="psql"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> psql</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/app-reindexdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-vacuumdb.html" title="vacuumdb">vacuumdb <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-REINDEXDB"></a><div class="titlepage"></div><a id="id-1.9.4.21.1" class="indexterm"></a></div>

## <span class="refentrytitle" id="APP-REINDEXDB-TITLE"><span class="application">reindexdb</span></span>

<div class="pgContent"><p>reindexdb — réindexe une base de données
   <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.21.4.1"><code class="command">reindexdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]  
    [
       <code class="option">-S</code>  |   <code class="option">--schema</code>  
     <em class="replaceable"><code>schéma</code></em>
    ]
   ...   
    [
       <code class="option">-t</code>  |   <code class="option">--table</code>  
     <em class="replaceable"><code>table</code></em>
    ]
   ...   
    [
       <code class="option">-i</code>  |   <code class="option">--index</code>  
     <em class="replaceable"><code>index</code></em>
    ]
   ...  [<em class="replaceable"><code>nombase</code></em>]</p></div><div class="cmdsynopsis"><p id="id-1.9.4.21.4.2"><code class="command">reindexdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]   <code class="option">-a</code>  |   <code class="option">--all</code>  </p></div><div class="cmdsynopsis"><p id="id-1.9.4.21.4.3"><code class="command">reindexdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]   <code class="option">-s</code>  |   <code class="option">--system</code>   [<em class="replaceable"><code>nombase</code></em>]</p></div></div>

## Description { id="id-1.9.4.21.5" }

<div class="pgContent"><p>
   <span class="application">reindexdb</span> permet de reconstruire les index
   d'une base de données <span class="productname">PostgreSQL</span>.
  </p><p>
   <span class="application">reindexdb</span> est un enrobage de la commande
   <a class="link" href="sql-reindex.html" title="REINDEX"><code class="command">REINDEX</code></a>. Il n'y a pas
   de différence entre la réindexation des bases de données par cette méthode
   et par celles utilisant d'autres méthodes d'accès au serveur.
  </p></div>

## Options { id="id-1.9.4.21.6" }

<div class="pgContent"><p>
   <span class="application">reindexdb</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--all</code></span></dt><dd><p>
       Réindexe toutes les bases de données.
      </p></dd><dt><span class="term"><code class="option">--concurrently</code></span></dt><dd><p>
       Utilise l'option <code class="literal">CONCURRENTLY</code>. Voir <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a>, où tous les détails de cette option
       sont expliqués en détail
      </p></dd><dt><span class="term"><code class="option">[<span class="optional">-d</span>] <em class="replaceable"><code>base</code></em></code><br /></span><span class="term"><code class="option">[<span class="optional">--dbname=</span>]<em class="replaceable"><code>base</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base à réindexer quand l'option
       <code class="option">-a</code>/<code class="option">--all</code> n'est pas utilisée. Si le
       nom de la base n'est pas fourni, il est lu à partir de la variable
       d'environnement <code class="envar">PGDATABASE</code>. Si elle n'est pas
       configurée, le nom de l'utilisateur pour la connexion est utilisé. Ce
       nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Affiche les commandes que <span class="application">reindexdb</span> génère
       et envoie au serveur.
      </p></dd><dt><span class="term"><code class="option">-i <em class="replaceable"><code>index</code></em></code><br /></span><span class="term"><code class="option">--index=<em class="replaceable"><code>index</code></em></code></span></dt><dd><p>
       Ne recrée que l'index <em class="replaceable"><code>index</code></em>.
       Plusieurs indexes peuvent être récréés en même temps en utilisant
       plusieurs fois l'option <code class="option">-i</code>.
      </p></dd><dt><span class="term"><code class="option">-j <em class="replaceable"><code>njobs</code></em></code><br /></span><span class="term"><code class="option">--jobs=<em class="replaceable"><code>njobs</code></em></code></span></dt><dd><p>
       Exécute les commandes de réindexation en parallèle en exécutant
       <em class="replaceable"><code>njobs</code></em> commandes
       simultanément. Cette option réduit le temps de traitement mais augmente
       aussi la charge sur le serveur de bases de données.
      </p><p>
       <span class="application">reindexdb</span> ouvrira <em class="replaceable"><code>njobs</code></em> connexions à la base de données,
       donc assurez-vous que le paramétrage de <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> est suffisamment haut pour permettre
       toutes les connexions.
      </p><p>
       Notez que cette option est incompatible avec les options
       <code class="option">--index</code> et <code class="option">--system</code>.
      </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
       N'affiche pas la progression.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--system</code></span></dt><dd><p>
       Réindexe seulement les catalogues système de la base de données.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>schema</code></em></code><br /></span><span class="term"><code class="option">--schema=<em class="replaceable"><code>schema</code></em></code></span></dt><dd><p>
       Ne réindexe que le schéma <em class="replaceable"><code>schéma</code></em>.
       Plusieurs schémas peuvent être réindexés en même temps en utilisant
       plusieurs fois l'option <code class="option">-S</code>.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>table</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>table</code></em></code></span></dt><dd><p>
       Ne réindexe que la table <em class="replaceable"><code>table</code></em>.
       Plusieurs tables peuvent être réindexées en même temps en utilisant
       plusieurs fois l'option <code class="option">-t</code>.
      </p></dd><dt><span class="term"><code class="option">--tablespace=<em class="replaceable"><code>tablespace</code></em></code></span></dt><dd><p>
       Spécifie le tablespace dans lequel les index sont reconstruits.
       (Ce nom est traité comme un identifiant entre guillemets doubles.)
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Affiche des informations détaillées sur le traitement.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">reindexdb</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">reindexdb</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">reindexdb</span> accepte aussi les arguments suivants en
   ligne de commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Précise le nom d'hôte de la machine hébergeant le serveur.
       Si cette valeur débute par une barre oblique ('/' ou slash),
       elle est utilisée comme répertoire de socket UNIX.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Précise le port TCP ou le fichier de socket UNIX d'écoute.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Nom de l'utilisateur à utiliser pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une autre
       façon (par exemple avec le fichier <code class="filename">.pgpass</code>), la
       tentative de connexion échouera. Cette option peut être utile pour les
       scripts où aucun utilisateur n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">reindexdb</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">reindexdb</span> demandera automatiquement un
       mot de passe si le serveur exige une authentification par mot de
       passe. Néanmoins, <span class="application">reindexdb</span> perdra une
       tentative de connexion pour trouver que le serveur veut un mot de
       passe. Dans certains cas, il est préférable d'ajouter l'option
       <code class="option">-W</code> pour éviter la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom-base-maintenance</code></em></code></span></dt><dd><p>
       Quand l'option <code class="option">-a</code>/<code class="option">--all</code> est utilisée,
       il se connecte à cette base pour récupérer la liste des bases à traiter.
       Si cette option n'est pas ajoutée, la base <code class="literal">postgres</code>
       sera utilisée. Si cette base n'existe pas, la base
       <code class="literal">template1</code> sera utilisée. Le nom de la base peut être
       remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de
        connexion</a>. Dans ce cas, les paramètres de la chaîne de connexion
       surchargeront les options en ligne de commande conflictuelles. De plus,
       les paramètres de la chaîne de connexion autres que le nom de la base
       lui-même seront réutilisés lors de la connexion aux autres bases.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.21.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code><br /></span><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres par défaut pour la connexion
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser des couleurs dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils <span class="productname">PostgreSQL</span>,
   utilise aussi les variables d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir la <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p></div>

## Diagnostics { id="id-1.9.4.21.8" }

<div class="pgContent"><p>
   En cas de difficultés, il peut être utile de consulter <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a>, pour les sections présentant
   les problèmes éventuels et les messages d'erreur.
  </p><p>
   Le serveur de base de données doit fonctionner sur le serveur
   cible. Les paramètres de connexion éventuels et les variables
   d'environnement utilisés par la bibliothèque cliente
   <span class="application">libpq</span> s'appliquent.
  </p></div>

## Notes { id="id-1.9.4.21.9" }

<div class="pgContent"><p>
   <span class="application">reindexdb</span> peut avoir besoin de se connecter
   plusieurs fois au serveur <span class="productname">PostgreSQL</span>. Afin d'éviter
   de saisir le mot de passe à chaque fois, on peut utiliser
   un fichier <code class="filename">~/.pgpass</code>. Voir la <a class="xref" href="libpq-pgpass.html" title="34.16. Fichier de mots de passe">Section 34.16</a> pour plus d'informations.
  </p></div>

## Exemples { id="id-1.9.4.21.10" }

<div class="pgContent"><p>
   Pour réindexer la base de données <code class="literal">test</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>reindexdb test</code></strong>
   </pre><p>
  </p><p>
   Pour réindexer la table <code class="literal">foo</code> et l'index
   <code class="literal">bar</code> dans une base de données nommée
   <code class="literal">abcd</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>reindexdb --table=foo --index=bar abcd</code></strong>
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.4.21.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-psql.html" title="psql"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> psql</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/app-reindexdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-vacuumdb.html" title="vacuumdb">vacuumdb <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/app-reindexdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/reindexdb.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
