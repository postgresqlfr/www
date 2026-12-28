---
title: "vacuumdb"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">vacuumdb</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-vacuumdb.html">17</a> / <a href="../16/app-vacuumdb.html">16</a> / <a href="../15/app-vacuumdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-reindexdb.html" title="reindexdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> reindexdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-vacuumdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Applications relatives au serveur PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-VACUUMDB"></a><div class="titlepage"></div><a id="id-1.9.4.23.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">vacuumdb</span></span>

<div class="pgContent"><p>vacuumdb — récupère l'espace inutilisé et, optionnellement, analyse une
   base de données <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.23.4.1"><code class="command">vacuumdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]  
    [
       <code class="option">-t</code>  |   <code class="option">--table</code>  
     <em class="replaceable"><code>table</code></em>
      [( <em class="replaceable"><code>colonne</code></em> [,...] )]
    ]
   ...  [
      <em class="replaceable"><code>nom_base</code></em>  |   <code class="option">-a</code>  |   <code class="option">--all</code>  
   ]</p></div><div class="cmdsynopsis"><p id="id-1.9.4.23.4.2"><code class="command">vacuumdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]  
    [
       <code class="option">-n</code>  |   <code class="option">--schema</code>  
     <em class="replaceable"><code>schema</code></em>
    ]
   ...  [
      <em class="replaceable"><code>nom_base</code></em>  |   <code class="option">-a</code>  |   <code class="option">--all</code>  
   ]</p></div><div class="cmdsynopsis"><p id="id-1.9.4.23.4.3"><code class="command">vacuumdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]  
    [
       <code class="option">-N</code>  |   <code class="option">--exclude-schema</code>  
     <em class="replaceable"><code>schema</code></em>
    ]
   ...  [
      <em class="replaceable"><code>nom_base</code></em>  |   <code class="option">-a</code>  |   <code class="option">--all</code>  
   ]</p></div></div>

## Description { id="id-1.9.4.23.5" }

<div class="pgContent"><p>
   <span class="application">vacuumdb</span> est un outil de nettoyage d'une base de
   données. <span class="application">vacuumdb</span> peut également engendrer des
   statistiques internes utilisées par l'optimiseur de requêtes de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   <span class="application">vacuumdb</span> est une surcouche de la commande
   <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>. Il n'y a pas
   de différence réelle entre exécuter
   des VACUUM et des ANALYZE sur les bases de données via cet outil et via
   d'autres méthodes pour accéder au serveur.
  </p></div>

## Options { id="id-1.9.4.23.6" }

<div class="pgContent"><p>
   <span class="application">vacuumdb</span> accepte les arguments suivants sur la
   ligne de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--all</code></span></dt><dd><p>
       Nettoie toutes les bases de données.
      </p></dd><dt><span class="term"><code class="option">--buffer-usage-limit <em class="replaceable"><code>size</code></em></code></span></dt><dd><p>
        Indique la taille du buffer associé au VACUUM dans le cadre du
        <a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY" title="Stratégie d'accès aux buffers (Buffer Access Strategy">Buffer Access Strategy</a></em></a>
        pour une évocation donnée de <span class="application">vacuumdb</span>.
        Cette taille est utilisée pour calculer le nombre de blocs dans le cache
        disque de PostgreSQL qui seront réutilisés dans le cadre de cette
        stratégie. Voir <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a>.
       </p></dd><dt><span class="term"><code class="option">[<span class="optional">-d</span>] <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">[<span class="optional">--dbname=</span>]<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base à nettoyer ou à analyser quand l'option
       <code class="option">-a</code>/<code class="option">--all</code> n'est pas utilisée. Si le
       nom de la base n'est pas fourni, il est lu à partir de la variable
       d'environnement <code class="envar">PGDATABASE</code>. Si elle n'est pas
       configurée, le nom de l'utilisateur pour la connexion est utilisé. Ce
       nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p></dd><dt><span class="term"><code class="option">--disable-page-skipping</code></span></dt><dd><p>
       Désactive l'utilisation de la Visibility Map permettant d'ignorer
       certains blocs.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Affiche les commandes que <span class="application">vacuumdb</span> engendre
       et envoie au serveur.
      </p></dd><dt><span class="term"><code class="option">-f</code><br /></span><span class="term"><code class="option">--full</code></span></dt><dd><p>
       Exécute un nettoyage <span class="quote">« <span class="quote">complet</span> »</span>.
      </p></dd><dt><span class="term"><code class="option">-F</code><br /></span><span class="term"><code class="option">--freeze</code></span></dt><dd><p>
       <span class="quote">« <span class="quote">Gèle</span> »</span> agressivement les lignes.
      </p></dd><dt><span class="term"><code class="option">--force-index-cleanup</code></span></dt><dd><p>
       Supprime toujours les entrées d'index pointant vers des lignes mortes.
      </p></dd><dt><span class="term"><code class="option">-j <em class="replaceable"><code>njobs</code></em></code><br /></span><span class="term"><code class="option">--jobs=<em class="replaceable"><code>njobs</code></em></code></span></dt><dd><p>
       Exécute les commandes VACUUM et/ou ANALYZE en parallèle en plaçant
       <em class="replaceable"><code>njobs</code></em> commandes
       simultanément. Cette option réduit la durée du traitement tout en
       augmentant la charge sur le serveur de bases de données.
      </p><p>
       <span class="application">vacuumdb</span> ouvrira <em class="replaceable"><code>njobs</code></em> connexions sur la base de
       données, donc assurez-vous que votre configuration du paramètre <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> est suffisamment élevée pour accepter
       toutes les connexions nécessaires.
      </p><p>
       Notez que l'utilisation de ce mode avec l'option <code class="option">-f</code>
       (<code class="literal">FULL</code>) pourrait causer des échecs de type deadlock
       si certains catalogues systèmes sont traités en parallèle.
      </p></dd><dt><span class="term"><code class="option">--min-mxid-age <em class="replaceable"><code>age_mxid</code></em></code></span></dt><dd><p>
       Exécute les commandes VACUUM et ANALYZE sur les tables dont l'âge de
       l'identifiant multixact est d'au moins <em class="replaceable"><code>age_mxid</code></em>. Cette option est utile pour
       prioriser les tables à traiter pour prévenir un bouclage des
       identifiants multixact (voir la <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-MULTIXACT-WRAPAROUND" title="24.1.5.1. Multixacts et cycle">Section 24.1.5.1</a>).
      </p><p>
       Aux fins de cette option, l'âge de l'identifiant multixact d'une
       relation est le plus grand âge de la relation principale et de la
       relation <acronym class="acronym">TOAST</acronym> associée si cette dernière existe.
       Comme les commandes exécutées par <span class="application">vacuumdb</span>
       traitera aussi la table <acronym class="acronym">TOAST</acronym> de la relation si
       nécessaire, il n'est pas nécessaire de la considérer séparément.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Cette option est seulement utile pour les serveurs exécutant
        <span class="productname">PostgreSQL</span> 9.6 et ultérieurs.
       </p></div></dd><dt><span class="term"><code class="option">--min-xid-age <em class="replaceable"><code>age_xid</code></em></code></span></dt><dd><p>
       Exécute les commandes VACUUM et ANALYZE sur les tables dont l'âge de
       l'identifiant de transaction est d'au moins <em class="replaceable"><code>age_xid</code></em>. Cette option est utile pour
       prioriser les tables à traiter pour prévenir un bouclage des
       identifiants de transaction (voir la <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-MULTIXACT-WRAPAROUND" title="24.1.5.1. Multixacts et cycle">Section 24.1.5.1</a>).
      </p><p>
       Aux fins de cette option, l'âge de l'identifiant de transaction d'une
       relation est le plus grand âge de la relation principale et de la
       relation <acronym class="acronym">TOAST</acronym> associée si cette dernière existe.
       Comme les commandes exécutées par <span class="application">vacuumdb</span>
       traitera aussi la table <acronym class="acronym">TOAST</acronym> de la relation si
       nécessaire, il n'est pas nécessaire de la considérer séparément.
      </p></dd><dt><span class="term"><code class="option">--missing-stats-only</code></span></dt><dd><p>
       N'analyse que les relations qui ont des statistiques manquantes pour une
       colonne, une expression dans un index, ou un objet de statistique étendue.
       Quand elle est utilisée avec <code class="option">--analyze-in-stages</code>,
       cette option empêche <span class="application">vacuumdb</span> de remplacer
       temporairement les statistiques existantes avec celles générées avec des
       cibles statistiques plus basses, évitant de ce fait les pires choix de
       l'optimiseur.
      </p><p>
       Cette option peut seulement être utilisée avec
       <code class="option">--analyze-only</code> ou <code class="option">--analyze-in-stages</code>.
      </p><p>
       Notez que <code class="option">--missing-stats-only</code> requiert le droit
       <code class="literal">SELECT</code> sur
       <a class="link" href="catalog-pg-statistic.html" title="52.51. pg_statistic"><code class="structname">pg_statistic</code></a>
       et
       <a class="link" href="catalog-pg-statistic-ext-data.html" title="52.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>,
       qui, par défaut, sont restreints aux superutilisateurs.
      </p></dd><dt><span class="term"><code class="option">-n <em class="replaceable"><code>schema</code></em></code><br /></span><span class="term"><code class="option">--schema=<em class="replaceable"><code>schema</code></em></code></span></dt><dd><p>
       Nettoie ou analyse uniquement les tables du schéma
       <em class="replaceable"><code>schema</code></em>. Plusieurs schémas
       peuvent être traités en même temps en écrivant plusieurs fois l'option
       <code class="option">-n</code>.
      </p></dd><dt><span class="term"><code class="option">-N <em class="replaceable"><code>schema</code></em></code><br /></span><span class="term"><code class="option">--exclude-schema=<em class="replaceable"><code>schema</code></em></code></span></dt><dd><p>
       Nettoie ou analyse toutes les tables sauf celles du schéma
       <em class="replaceable"><code>schema</code></em>. Plusieurs schémas
       peuvent être ignorés en même temps en écrivant plusieurs fois l'option
       <code class="option">-N</code>.
      </p></dd><dt><span class="term"><code class="option">--no-index-cleanup</code></span></dt><dd><p>
       Ne supprime pas les entrées d'index pointaint vers des lignes mortes.
      </p></dd><dt><span class="term"><code class="option">--no-process-main</code></span></dt><dd><p>
       Ignore la relation principale.
      </p></dd><dt><span class="term"><code class="option">--no-process-toast</code></span></dt><dd><p>
       Ignore la table TOAST associée à la table en cours de traitement, s'il
       y en a une.
      </p></dd><dt><span class="term"><code class="option">--no-truncate</code></span></dt><dd><p>
       Ne tronque pas les pages vides en fin de table.
      </p></dd><dt><span class="term"><code class="option">-P <em class="replaceable"><code>workers_parallelisation</code></em></code><br /></span><span class="term"><code class="option">--parallel=<em class="replaceable"><code>workers_parallelisation</code></em></code></span></dt><dd><p>
       Indique le nombre de workers de parallélisation pour un
       <em class="firstterm">vacuum parallélisé</em>. Ceci permet au vacuum
       d'utiliser plusieurs CPU pour traiter les index. Voir <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a>.
      </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
       N'affiche pas de message de progression.
      </p></dd><dt><span class="term"><code class="option">--skip-locked</code></span></dt><dd><p>
       Ignore les relations qui ne peuvent pas immédiatement être
       verrouillées pour être traitées.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>table</code></em> [ (<em class="replaceable"><code>colonne</code></em> [,...]) ]</code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>table</code></em> [ (<em class="replaceable"><code>colonne</code></em> [,...]) ]</code></span></dt><dd><p>
       Ne nettoie ou n'analyse que la table <em class="replaceable"><code>table</code></em>. Des noms de colonnes peuvent
       être précisés en conjonction avec les options
       <code class="option">--analyze</code> ou <code class="option">--analyze-only</code>.
       Plusieurs tables peuvent être traitées par VACUUM en utilisant
       plusieurs fois l'option <code class="option">-t</code>.
      </p><div class="tip"><h3 class="title">Astuce</h3><p>
        Lorsque des colonnes sont indiquées, il peut être nécessaire
        d'échapper les parenthèses. (Voir les exemples plus bas.)
       </p></div></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Affiche des informations détaillées durant le traitement.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">vacuumdb</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-z</code><br /></span><span class="term"><code class="option">--analyze</code></span></dt><dd><p>
       Calcule aussi les statistiques utilisées par le planificateur.
      </p></dd><dt><span class="term"><code class="option">-Z</code><br /></span><span class="term"><code class="option">--analyze-only</code></span></dt><dd><p>
       Calcule seulement les statistiques utilisées par le planificateur
       (donc pas de VACUUM).
      </p></dd><dt><span class="term"><code class="option">--analyze-in-stages</code></span></dt><dd><p>
       Calcule seulement les statistiques utilisées par le planificateur (donc
       pas de VACUUM), comme <code class="option">--analyze-only</code>.  Lance les trois
       phases d'analyse. La première phase utilise la cible de statistiques la
       plus basse possible (voir <a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>) pour produire des statistiques
       utilisables le plus rapidement, et les phases suivantes construisent les
       statistiques complètes.
      </p><p>
       Cette option est seulement utile pour analyser une base qui n'a
       actuellement pas de statistiques ou a des statistiques complètement
       faussées, comme c'est le cas d'une base toute nouvelle, restaurée à
       partir d'une sauvegarde ou par <code class="command">pg_upgrade</code>.  Soyez
       conscient qu'utiliser ces option dans une base ayant des statistiques
       existantes peut faire que les choix de l'optimiseur de statistiques
       deviennent temporairement pires à cause des cibles basses sur les
       statistiques pour la première phase.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">vacuumdb</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">vacuumdb</span> accepte aussi les arguments suivants
   comme paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Indique le nom d'hôte de la machine qui héberge le serveur de bases de
       données. Si la valeur commence par une barre oblique (/), elle est
       utilisée comme répertoire pour la socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Indique le port TCP ou le fichier local de socket de domaine Unix sur
       lequel le serveur attend les connexions.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>utilisateur</code></em></code></span></dt><dd><p>
       Nom d'utilisateur pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une
       autre façon (par exemple avec le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile pour
       les scripts où aucun utilisateur n'est présent pour saisir un mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">vacuumdb</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">vacuumdb</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">vacuumdb</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom_base_maintenance</code></em></code></span></dt><dd><p>
       Quand l'option <code class="option">-a</code>/<code class="option">--all</code> est utilisée,
       il se connecte à cette base pour récupérer la liste des bases à traiter.
       Si cette option n'est pas ajoutée, la base <code class="literal">postgres</code>
       sera utilisée. Si cette base n'existe pas, la base
       <code class="literal">template1</code> sera utilisée. Le nom de la base peut être
       remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de
        connexion</a>. Dans ce cas, les paramètres de la chaîne de connexion
       surchargeront les options en ligne de commande conflictuelles. De plus,
       les paramètres de la chaîne de connexion autres que le nom de la base
       lui-même seront réutilisés lors de la connexion aux autres bases.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.23.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code><br /></span><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser des couleurs dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p></div>

## Diagnostics { id="id-1.9.4.23.8" }

<div class="pgContent"><p>
   En cas de difficultés, il peut être utile de consulter <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a>, sections présentant
   les problèmes éventuels et les messages d'erreur.
  </p><p>
   Le serveur de base de données doit fonctionner sur le serveur cible. Les
   paramètres de connexion éventuels et les variables d'environnement utilisés
   par la bibliothèque cliente <span class="application">libpq</span> s'appliquent.
  </p></div>

## Exemples { id="id-1.9.4.23.9" }

<div class="pgContent"><p>
   Pour nettoyer la base de données <code class="literal">test</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>vacuumdb test</code></strong>
   </pre><p>
  </p><p>
   Pour nettoyer et analyser une base de données nommée
   <code class="literal">grossebase</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>vacuumdb --analyze grossebase</code></strong>
   </pre><p>
  </p><p>
   Pour nettoyer la seule table <code class="literal">foo</code> dans une base de
   données nommée <code class="literal">xyzzy</code> et analyser la seule colonne
   <code class="literal">bar</code> de la table :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>vacuumdb --analyze --verbose --table='foo(bar)' xyzzy</code></strong>
   </pre><p>
  </p><p>
   Pour nettoyer toutes les tables des schémas <code class="literal">foo</code> et
   <code class="literal">bar</code> dans une base de données nommée
   <code class="literal">xyzzy</code> :
</p><pre class="screen">
<code class="prompt">$ </code><strong class="userinput"><code>vacuumdb --schema='foo' --schema='bar' xyzzy</code></strong>
</pre></div>

## Voir aussi { id="id-1.9.4.23.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-reindexdb.html" title="reindexdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> reindexdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-vacuumdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Applications relatives au serveur PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-vacuumdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/vacuumdb.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
