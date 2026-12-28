---
title: "pg_createsubscriber"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_createsubscriber</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgcreatesubscriber.html">17</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgcontroldata.html" title="pg_controldata"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_controldata</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgcreatesubscriber.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-ctl.html" title="pg_ctl">pg_ctl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGCREATESUBSCRIBER"></a><div class="titlepage"></div><a id="id-1.9.5.7.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_createsubscriber</span></span>

<div class="pgContent"><p>pg_createsubscriber — convertit un secondaire physique en nouveau réplica logique</p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.7.4.1"><code class="command">pg_createsubscriber</code> [<em class="replaceable"><code>option</code></em>...]  { <code class="option">-d</code>  |   <code class="option">--database</code> }<em class="replaceable"><code>nom_base</code></em> { <code class="option">-D</code>   |   <code class="option">--pgdata</code> }<em class="replaceable"><code>rep_donnees</code></em> { <code class="option">-P</code>  |   <code class="option">--publisher-server</code> }<em class="replaceable"><code>chaine_connexion</code></em> </p></div></div>

## Description { id="id-1.9.5.7.5" }

<div class="pgContent"><p>
   <span class="application">pg_createsubscriber</span> crée un nouveau réplica
   logique à partir d'un serveur secondaire physique. Toutes les tables de la
   base indiquée sont incluses dans la mise en place de la <a class="link" href="logical-replication.html" title="Chapitre 29. Réplication logique">réplication logique</a>. Une
   paire d'objets de publication et de souscription est créée pour chaque base.
   Il doit être exécuté sur le serveur cible.
  </p><p>
   Après une exécution réussie, l'état du serveur cible est analogue à une
   configuration récente de réplication logique. La différence principale
   entre la configuration de réplication logique et
   <span class="application">pg_createsubscriber</span> est la façon dont la
   synchronisation des données initiales est réalisée.
   <span class="application">pg_createsubscriber</span> ne copie pas les données
   initiales de la table. Elle procède uniquement à la phase de synchronisation,
   qui assure que chaque table est amenée à un état synchronisé.
  </p><p>
   <span class="application">pg_createsubscriber</span> cible les bases de données
   volumineuses car, dans la mise en place d'une réplication logique, la plus
   grande partie du temps est passée dans la copie de données initiale. De
   plus, un effet de bord de ce long moment passé à synchroniser les données
   est qu'il y a souvent un grand nombre de modifications à appliquer (celles
   survenues pendant la synchronisation de données), ce qui augmente encore
   plus la durée au bout de laquelle le réplica logique sera disponible. Pour
   des bases plus petites, il est recommendé de configurer la réplication
   logique avec une synchronisation des données initiales. Pour les détails,
   voir l'option <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-COPY-DATA">
   <code class="literal">copy_data</code></a> de la commande <code class="command">CREATE
   SUBSCRIPTION</code>
  </p></div>

## Options { id="id-1.9.5.7.6" }

<div class="pgContent"><p>
   <span class="application">pg_createsubscriber</span> accepte les arguments suivant
   en ligne de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--all</code></span></dt><dd><p>
       Crée un abonnement par base de données sur le serveur cible. Les
       exceptions concernent les bases de données modèles et les bases qui
       n'autorisent pas les connexions. Pour obtenir la liste de toutes les
       bases de données, connectez-vous au serveur source en utilisant le nom de
       base de données spécifiée dans la chaîne de connexion
       <code class="option">--publisher-server</code>. Si aucun nom n'est spécifié, la
       base de données <code class="literal">postgres</code>
       sera utilisée et si celle-ci n'existe pas, c'est <code class="literal">template1</code>
       qui sera utilisée.
       Des noms générés automatiquement pour les abonnements, les publications et les
       slots de réplication sont utilisés lorsque cette option est spécifiée.
       Cette option ne peut pas être utilisée conjointement avec <code class="option">--database</code>,
       <code class="option">--publication</code>, <code class="option">--replication-slot</code> ou
       <code class="option">--subscription</code>.
      </p></dd><dt><span class="term"><code class="option">-d <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">--database=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       Le nom de la base dans laquelle créer une souscription. Plusieurs bases
       peuvent être sélectionnées en ajoutant plusieurs options
       <code class="option">-d</code>. This option cannot be used together with <code class="option">-a</code>.
+       If <code class="option">-d</code> option is not provided, the database name will be
+       obtained from <code class="option">-P</code> option. If the database name is not
+       specified in either the <code class="option">-d</code> option, or the
+       <code class="option">-P</code> option, and <code class="option">-a</code> option is not
+       specified, an error will be reported.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>rep_donnees</code></em></code><br /></span><span class="term"><code class="option">--pgdata=<em class="replaceable"><code>rep_donnees</code></em></code></span></dt><dd><p>
       Le répertoire cible qui contient un répertoire d'instance d'un serveur
       secondaire physique.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--dry-run</code></span></dt><dd><p>
       Fait tout, sauf modifier le répertoire cible.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--subscriber-port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Le numéro de port sur lequel le serveur cible écoute les demandes de connexions.
       Par défaut, exécute le serveur cible sur le port 50432 pour éviter les
       connexions clients intempestives.
      </p></dd><dt><span class="term"><code class="option">-P <em class="replaceable"><code>chaine_connexion</code></em></code><br /></span><span class="term"><code class="option">--publisher-server=<em class="replaceable"><code>chaine_connexion</code></em></code></span></dt><dd><p>
       La chaîne de connexion du publieur. Pour les détails, voir <a class="xref" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">Section 32.1.1</a>.
      </p></dd><dt><span class="term"><code class="option">-s <em class="replaceable"><code>dir</code></em></code><br /></span><span class="term"><code class="option">--socketdir=<em class="replaceable"><code>dir</code></em></code></span></dt><dd><p>
       Le répertoire à utiliser pour les sockets du postmaster sur le serveur
       cible. Par défaut, le répertoire courant.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>seconds</code></em></code><br /></span><span class="term"><code class="option">--recovery-timeout=<em class="replaceable"><code>seconds</code></em></code></span></dt><dd><p>
       Le nombre maximum de secondes à attendre pour la fin de la restauration.
       Le configurer à 0 le désactive. La valeur par défaut est 0.
      </p></dd><dt><span class="term"><code class="option">-T</code><br /></span><span class="term"><code class="option">--enable-two-phase</code></span></dt><dd><p>
       Active la validation <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-TWO-PHASE"><code class="literal">two_phase</code></a>
       pour l'abonnement. Lorsque plusieurs bases de données sont spécifiées, cette
       option s'applique de manière uniforme à tous les abonnements créés sur
       ces bases de données. La valeur par défaut est <code class="literal">false</code>.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--subscriber-username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Le nom de l'utilisateur pour la connexion au serveur cible. Correspond par
       défaut au nom de l'utilisateur courant du système d'exploitation.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Active le mode verbeux. Dans ce cas,
       <span class="application">pg_createsubscriber</span> affichera des messages de
       progresssion et des informations détaillées sur chaque étape, le tout
       sur la sortie des erreurs. Répéter cette option ajoute des messages
       supplémentaires de débogage.
      </p></dd><dt><span class="term"><code class="option">--clean=<em class="replaceable"><code>objtype</code></em></code></span></dt><dd><p>
       Supprime tous les objets du type indiqué dans les bases spécifiées sur
       le serveur cible.
      </p><p>
       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">publications</code> :
          Les publications <code class="literal">FOR ALL TABLES</code> établies pour cet
          abonné sont toujours supprimées ; indiquer ce type d'objet
          cause la suppression de toutes les autres publications répliquées
          depuis ce serveur.
         </p></li></ul></div><p>
      </p><p>
       Les objets sélectionnés pour suppression sont tracés individuellement,
       y compris lors d'un tes (option <code class="option">--dry-run</code>). Il n'est pas
       possible de modifier ou arrêter la suppression des objets sélectionnés,
       donc pensez à les sauvegarder avec <span class="application">pg_dump</span>.
      </p></dd><dt><span class="term"><code class="option">--config-file=<em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
       Utilise le fichier spécifié du serveur principal pour le répertoire des
       données de la cible. <span class="application">pg_createsubscriber</span>
       utilise en interne la commande <span class="application">pg_ctl</span> pour
       lancer et arrêter le serveur cible. Cela vous permet de préciser le
       fichier de configuration <code class="filename">postgresql.conf</code> réel s'il
       est enregistré en dehors du répertoire de donnés.
      </p></dd><dt><span class="term"><code class="option">--publication=<em class="replaceable"><code>nom</code></em></code></span></dt><dd><p>
       Le nom de la publication à configurer en réplication logique. Plusieurs
       publications peuvent être précisées en écrivant plusieurs options
       <code class="option">--publication</code>. Le nombre des noms de publication doit
       correspondre au nombre de bases de données, sinon une erreur est
       renvoyée. L'ordre de plusieurs options de publication doit correspondre
       à l'ordre des options de base. Si cette option n'est pas précisée, un
       nom généré est assigné comme nom de publication. This option cannot
       be used together with <code class="option">--all</code>.
      </p></dd><dt><span class="term"><code class="option">--replication-slot=<em class="replaceable"><code>nom</code></em></code></span></dt><dd><p>
       Le nom du slot de réplication à configurer en réplication logique.
       Plusieurs slots de réplication peuvent être précisés en écrivant
       plusieurs options <code class="option">--replication-slot</code>. Le nombre de noms
       de slots de réplication doit correspondre au nombre de bases de données,
       sinon une erreur est renvoyée. L'ordre de plusieurs options de slots de
       réplication doit correspondre à l'ordre des options de base. Si cette
       option n'est pas précisée, le nom de la souscription est appliqué au nom du slot de
       réplication. This option cannot be used together with
       <code class="option">--all</code>.
      </p></dd><dt><span class="term"><code class="option">--subscription=<em class="replaceable"><code>nom</code></em></code></span></dt><dd><p>
       Le nom de la souscription à configurer en réplication logique. Plusieurs
       souscriptions peuvent être précisées en écrivant plusieurs options
       <code class="option">--subscription</code>. Le nombre de noms de souscription doit
       correspondre au nombre de bases de données, sinon une erreur est
       renvoyée. L'ordre de plusieurs options de souscription doit correspondre
       à l'ordre des options de base. Si cette option n'est pas précisée, un
       nom généré est assigné comme nom de la souscription. This option cannot
       be used together with <code class="option">--all</code>.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_createsubscriber</span>,
       puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_createsubscriber</span>, puis quitte.
      </p></dd></dl></div><p>
   </p></div>

## Notes { id="id-1.9.5.7.7" }

### Prérequis { id="id-1.9.5.7.7.2" }

<div class="pgContent"><p>
    Il existe quelques prérequis pour que
    <span class="application">pg_createsubscriber</span> convertisse le serveur cible
    en un réplica logique. S'ils ne sont pas satisfaits, une erreur sera
    renvoyée. Les serveurs source et cible doivent avoir la même version
    majeure que <span class="application">pg_createsubscriber</span>. Le répertoire
    des données cible doit avoir le même identifiant système que le répertoire
    des données source. L'utilisateur de base de données pour le répertoire des
    données cible doit avoir les droits pour créer des <a class="link" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION">souscriptions</a> et utiliser <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-ADVANCE"><code class="function">pg_replication_origin_advance()</code></a>.
   </p><p>
    Le serveur cible doit être utilisé comme un secondaire physique. Le serveur
    cible doit avoir <a class="xref" href="runtime-config-replication.html#GUC-MAX-ACTIVE-REPLICATION-ORIGINS">max_active_replication_origins</a> et <a class="xref" href="runtime-config-replication.html#GUC-MAX-LOGICAL-REPLICATION-WORKERS">max_logical_replication_workers</a> configurés à une valeur
    supérieure ou égale au nombre de bases spécifiées. Le serveur cible doit
    avoir <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a> configuré à une valeur
    supérieure au nombre de bases spécifiées. Le serveur cible doit accepter
    les connexions locales. If you are planning to use the
    <code class="option">--enable-two-phase</code> switch then you will also need to set
    the <a class="xref" href="runtime-config-resource.html#GUC-MAX-PREPARED-TRANSACTIONS">max_prepared_transactions</a> appropriately.
   </p><p>
    Le serveur source doit accepter les connexions du serveur cible. Le serveur
    source ne doit pas être en restauration. Le serveur source doit avoir <a class="xref" href="runtime-config-wal.html#GUC-WAL-LEVEL">wal_level</a> configuré à <code class="literal">logical</code>. Le
    serveur source doit avoir <a class="xref" href="runtime-config-replication.html#GUC-MAX-REPLICATION-SLOTS">max_replication_slots</a>
    configuré à une valeur supérieure ou égale au nombre de bases spécifiées,
    plus le nombre de slots de réplication préexistants. Le serveur source doit
    avoir <a class="xref" href="runtime-config-replication.html#GUC-MAX-WAL-SENDERS">max_wal_senders</a> configuré à une valeur
    supérieure ou égale au nombre de bases spécifiées plus le nombre de
    processus <span class="foreignphrase"><em class="foreignphrase">WAL sender</em></span> existants.
   </p></div>

### Avertissements { id="id-1.9.5.7.7.3" }

<div class="pgContent"><p>
    Si <span class="application">pg_createsubscriber</span> échoue après la promotion
    du serveur cible, alors le répertoire de données n'est sans doute plus dans un
    état récupérable. Dans de tels cas, créer un nouveau serveur secondaire est
    recommandé.
   </p><p>
    <span class="application">pg_createsubscriber</span> démarre habituellement le
    serveur cible avec une configuration de la connexion différente lors de la
    transformation. Du coup, les connexions au serveur cible devraient échouer.
   </p><p>
    Comme les commandes DDL ne sont pas répliquées par la réplication logique,
    évitez d'exécuter des commandes DDL qui modifient le schéma des bases pendant
    l'exécution de <span class="application">pg_createsubscriber</span>. Si le
    serveur cible a déjà été converti en un réplica logique, les commandes DDL
    pourraient ne pas être répliquées, ce qui causerait une erreur.
   </p><p>
    Si <span class="application">pg_createsubscriber</span> échoue lors du traitement,
    les objets (publications, slots de réplication) créés sur le serveur source
    sont supprimés. La suppression peut échouer si le serveur cible ne peut pas
    se connecter au serveur source. Dans un tel cas, un message d'avertissement
    informera sur les objets laissés. Si le serveur cible est en cours
    d'exécution, il sera arrêté.
   </p><p>
    Si la réplication utilise <a class="xref" href="runtime-config-replication.html#GUC-PRIMARY-SLOT-NAME">primary_slot_name</a>, il sera
    supprimé du serveur source après la mise en place de la réplication logique.
   </p><p>
    Si le serveur cible est un secondaire synchrone, les validations de
    transactions sur le primaire pourraient attendre la réplication lors de
    l'exécution de <span class="application">pg_createsubscriber</span>.
   </p><p>
    Unless the <code class="option">--enable-two-phase</code> switch is specified,
    <span class="application">pg_createsubscriber</span> configure une réplication
    logique avec le <span class="foreignphrase"><em class="foreignphrase">two-phase commit</em></span> désactivé.
    Ceci signifie que toute transaction préparée sera répliquée au moment du
    <code class="command">COMMIT PREPARED</code>, sans avancer la préparation. Une fois
    la configuration terminée, vous pouvez supprimer et recréer manuellement
    les souscriptions avec l'option <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-TWO-PHASE"><code class="literal">two_phase</code></a>
    activée.
   </p><p>
    <span class="application">pg_createsubscriber</span> modifie l'identifiant système
    en utilisant <span class="application">pg_resetwal</span>. Cela évite les
    situations où le serveur cible utiliserait les fichiers
    WAL du serveur source. Si le serveur cible a un secondaire, la réplication
    sera cassée et un nouveau secondaire devra être créé.
   </p><p>
    Des échecs de réplication peuvent se produire si des fichiers WAL requis
    sont manquants. Pour éviter cela, le serveur source doit définir
    <a class="xref" href="runtime-config-replication.html#GUC-MAX-SLOT-WAL-KEEP-SIZE">max_slot_wal_keep_size</a> à <code class="literal">-1</code> afin de
    garantir que les fichiers WAL requis ne soient pas supprimés prématurément.
   </p></div>

### Comment cela fonctionne { id="id-1.9.5.7.7.4" }

<div class="pgContent"><p>
    L'idée de base est d'avoir un point de début de réplication à partir du
    serveur source et de configurer la réplication logique pour qu'elle
    commence à partir de ce point :
   </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
      Lancer le serveur cible avec les options en ligne de commande indiquées.
      Si le serveur cible est déjà en cours d'exécution,
      <span class="application">pg_createsubscriber</span> s'arrête avec une erreur.
     </p></li><li class="step"><p>
      Vérifier si le serveur cible peut être converti. Il existe aussi quelques
      vérifications sur le serveur source. Si certains prérequis ne sont pas
      satisfaits, <span class="application">pg_createsubscriber</span> s'arrête avec
      une erreur.
     </p></li><li class="step"><p>
      Créer sur le serveur source une publication et un slot de réplication
      pour chaque base indiquée. Chaque publication est créée en utilisant la clause
      <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES"><code class="literal">FOR
          ALL TABLES</code></a>. Si l'option <code class="option">--publication</code>
      n'est pas indiquée, le nom de la publication suivra le motif suivant :
      <span class="quote">« <span class="quote"><code class="literal">pg_createsubscriber_%u_%x</code></span> »</span>
      (paramètres :
      base <em class="parameter"><code>oid</code></em>, nombre aléatoire
      <em class="parameter"><code>int</code></em>).
      Si l'option <code class="option">--replication-slot</code> n'est pas indiquée, le nom du
      slot de réplication suivra le motif suivant :
      <span class="quote">« <span class="quote"><code class="literal">pg_createsubscriber_%u_%x</code></span> »</span>
      (paramètres :
      base <em class="parameter"><code>oid</code></em>, nombre aléatoire
      <em class="parameter"><code>int</code></em>).
      Ces slots de réplication seront utilisés par les souscriptions un peu plus
      tard. Le LSN du dernier slot de réplication est utilisé comme point
      d'arrêt dans le paramètre <a class="xref" href="runtime-config-wal.html#GUC-RECOVERY-TARGET-LSN">recovery_target_lsn</a>, et
      par les souscriptions comme le point de démarrage de la réplication. Cela
      garantit qu'aucune transaction ne sera perdue.
     </p></li><li class="step"><p>
      Écrire les paramètres de restauration dans le répertoire des données cible
      et redémarrer le serveur cible. L'outil lui précise le LSN
      (<a class="xref" href="runtime-config-wal.html#GUC-RECOVERY-TARGET-LSN">recovery_target_lsn</a>) de l'emplacement des WAL à
      atteindre par la restauration. Il fournit aussi l'option
      <code class="literal">promote</code>, comme action que le serveur doit réaliser une
      fois la cible de restauration atteinte. Des <a class="link" href="runtime-config-wal.html#RUNTIME-CONFIG-WAL-RECOVERY-TARGET" title="19.5.6. Cible de restauration">paramètres de
      restauration</a> supplémentaires sont ajoutés pour éviter un
      comportement inattendu lors du processus de restauration, tels que la fin
      de la restauration dès qu'un état cohérent est atteint (les WAL doivent
      être appliqués jusqu'à l'emplacement du démarrage de la réplication), ou
      diverses cibles de restauration qui peuvent causer un échec. Cette étape
      se termine une fois que le serveur quitte le mode standby et accepte les
      transactions en lecture/écriture. Si l'option
      <code class="option">--recovery-timeout</code> est configurée,
      <span class="application">pg_createsubscriber</span> quitte si la restauration
      ne se termine pas après ce nombre de secondes.
     </p></li><li class="step"><p>
      Sur le serveur cible, créer une souscription pour chaque base indiquée. Si
      l'option <code class="option">--subscription</code> n'est pas indiquée, le nom de la
      souscription suit le motif suivant :
      <span class="quote">« <span class="quote"><code class="literal">pg_createsubscriber_%u_%x</code></span> »</span>
      (paramètres : base <em class="parameter"><code>oid</code></em>, nombre aléatoire
      <em class="parameter"><code>int</code></em>). Il ne copie pas les données existantes du
      serveur source. Il ne crée pas un slot de réplication. À la place, il
      utilise le slot de réplication qui a été créé à l'étape précédente. La
      souscription est créée mais elle n'est pas encore activée. La raison en
      est que la progression de la réplication doit être configurée au point de
      démarrage de la réplication avant de commencer la réplication.
     </p></li><li class="step"><p>
      Supprime les publications sur le serveur cible, qui ont été répliquées
      parce qu'elles ont été créées avant l'emplacement du démarrage de la
      réplication. Elles sont inutiles sur l'abonné.
     </p></li><li class="step"><p>
      Configure la progression de la réplication au point de démarrage de la
      réplication pour chaque souscription. Quand le serveur cible commence
      le processus de restauration, il récupère jusqu'au point de démarrage de
      la réplication. C'est le LSN exact à utiliser comme emplacement initial
      de réplication pour chaque souscription. Le nom de l'origine de
      réplication est obtenu à la création de la souscription. Le nom de
      l'origine de la réplication et le point de démarrage de la réplication
      sont utilisés dans <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-ADVANCE"><code class="function">pg_replication_origin_advance()</code></a>
      pour configurer l'emplacement initial de la réplication.
     </p></li><li class="step"><p>
      Active la souscription pour chaque base spécifiée sur le serveur cible.
      La souscription commence l'application des transactions à partir du point
      de début de la réplication.
     </p></li><li class="step"><p>
      Si le serveur secondaire utilisait <a class="xref" href="runtime-config-replication.html#GUC-PRIMARY-SLOT-NAME">primary_slot_name</a>,
      ce n'est plus utile, donc il est supprimé.
     </p></li><li class="step"><p>
      Si le serveur secondaire contient des <a class="link" href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS-SYNCHRONIZATION" title="47.2.3. Synchronisation du slot de réplication">slots de
      réplication pour failover</a>, ils ne peuvent plus être synchronisés,
      donc ils sont supprimés.
     </p></li><li class="step"><p>
      Mettre à jour l'identifiant système sur le serveur cible. L'outil
      <a class="xref" href="app-pgresetwal.html" title="pg_resetwal"><span class="refentrytitle"><span class="application">pg_resetwal</span></span></a> est exécuté pour modifier l'identifiant
      système. Le serveur cible est arrêté car c'est un prérequis de
      <code class="command">pg_resetwal</code>.
     </p></li></ol></div></div>

## Exemples { id="id-1.9.5.7.8" }

<div class="pgContent"><p>
   Pour créer un réplica logique pour les bases <code class="literal">hr</code> et
   <code class="literal">finance</code> à partir d'un réplica physique situé sur
   <code class="literal">foo</code> :
</p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_createsubscriber -D /usr/local/pgsql/data -P "host=foo" -d hr -d finance</code></strong>
</pre><p>
  </p></div>

## Voir aussi { id="id-1.9.5.7.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgbasebackup.html" title="pg_basebackup"><span class="refentrytitle"><span class="application">pg_basebackup</span></span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgcontroldata.html" title="pg_controldata"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_controldata</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgcreatesubscriber.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-ctl.html" title="pg_ctl">pg_ctl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-pgcreatesubscriber.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_createsubscriber.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
