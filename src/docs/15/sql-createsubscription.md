---
title: "CREATE SUBSCRIPTION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SUBSCRIPTION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createsubscription.html">18</a> / <a href="../17/sql-createsubscription.html">17</a> / <a href="../16/sql-createsubscription.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createstatistics.html" title="CREATE STATISTICS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtable.html" title="CREATE TABLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE STATISTICS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TABLE</td></tr></table></div><a id="SQL-CREATESUBSCRIPTION"></a><div class="titlepage"></div><a id="id-1.9.3.84.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE SUBSCRIPTION</span>

<div class="pgContent"><p>CREATE SUBSCRIPTION — définir une nouvelle souscription</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE SUBSCRIPTION <em class="replaceable"><code>nom_souscription</code></em>
    CONNECTION '<em class="replaceable"><code>conninfo</code></em>'
    PUBLICATION <em class="replaceable"><code>nom_publication</code></em> [, ...]
    [ WITH ( <em class="replaceable"><code>param_souscription</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
  </pre></div>

## Description { id="id-1.9.3.84.5" }

<div class="pgContent"><p>
   <code class="command">CREATE SUBSCRIPTION</code> ajoute une nouvelle souscription de
   réplication logique. Le nom de la souscription doit être différent
   du nom de toutes les autres souscriptions existantee dans la base.
  </p><p>
   Une souscription représente une connexion de réplication vers un serveur
   publiant des données. De ce fait, en plus d'ajouter les définitions dans les
   catalogues locaux, cette commence crée normalement un slot de réplication sur
   le publieur.
  </p><p>
   Un worker de réplication logique sera démarré pour répliquer les données pour
   la nouvelle souscription à la validation de la transaction dans laquelle
   cette commande est lancée, sauf si la souscription est désactivé à sa
   création.
  </p><p>
   Des informations supplémentaires sur la souscription et la réplication
   logique dans son ensemble sont également disponible sur <a class="xref" href="logical-replication-subscription.html" title="31.2. Abonnement">Section 31.2</a> et <a class="xref" href="logical-replication.html" title="Chapitre 31. Réplication logique">Chapitre 31</a>.
  </p></div>

## Paramètres { id="id-1.9.3.84.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_souscription</code></em></span></dt><dd><p>
      Le nom de la nouvelle souscriptions.
     </p></dd><dt><span class="term"><code class="literal">CONNECTION '<em class="replaceable"><code>conninfo</code></em>'</code></span></dt><dd><p>
      La chaîne de connexion <span class="application">libpq</span> définissant la
      façon de se connecter à la base publieur. Pour plus de détails voir <a class="xref" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">Section 34.1.1</a>.
     </p></dd><dt><span class="term"><code class="literal">PUBLICATION <em class="replaceable"><code>publication_name</code></em> [, ...]</code></span></dt><dd><p>
      Nom des publications sur le serveur publiant les données auxquelles souscrire.
     </p></dd><dt><span class="term"><code class="literal">WITH ( <em class="replaceable"><code>param_souscription</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
      Cette clause indique les paramètres optionnelles pour une souscription.
     </p><p>
      Les paramètres suivants contrôlent ce qui arrive lors de la création de
      la souscription :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">connect</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Indique si la commande <code class="command">CREATE SUBSCRIPTION</code> doit se
          connecter au publieur. La valeur par défaut est
          <code class="literal">true</code>. Configuré à <code class="literal">false</code>, cela
          forcera les valeurs de <code class="literal">create_slot</code>,
          <code class="literal">enabled</code> et <code class="literal">copy_data</code> à
          <code class="literal">false</code>.  (Vous ne pouvez pas combiner
          <code class="literal">connect</code> à <code class="literal">false</code> avec
          <code class="literal">create_slot</code>, <code class="literal">enabled</code> et/ou
          <code class="literal">copy_data</code> à <code class="literal">true</code>.)
         </p><p>
          Comme aucune connexion n'a lieu quand cette option vaut
          <code class="literal">false</code>, aucune table n'est souscrite et,
          de ce fait, une fois la souscription activée, rien ne sera
          répliqué. Vous devrez alors exécuter
          <code class="literal">ALTER SUBSCRIPTION ... REFRESH PUBLICATION</code>
          pour que les tables soient prises en compte.
         </p></dd><dt><span class="term"><code class="literal">create_slot</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie si la commande devrait créer le slot de réplication sur le
          serveur publiant les données.  La valeur par défaut est
          <code class="literal">true</code>.
          If set to <code class="literal">false</code>, you are responsible for
          creating the publisher's slot in some other way.
         </p></dd><dt><span class="term"><code class="literal">enabled</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie si la souscription devrait répliquer activement, ou si elle
          devrait uniquement configurée mais pas démarrée.  La valeur par
          défaut est <code class="literal">true</code>.
         </p></dd><dt><span class="term"><code class="literal">slot_name</code> (<code class="type">string</code>)</span></dt><dd><p>
          Nom du slot de réplication à utiliser. Par défaut, le nom
          de la souscription est utilisé comme nom du slot.
         </p><p>
          Configurer <code class="literal">slot_name</code> à <code class="literal">NONE</code>
          signifie qu'il n'y aura pas de slot de réplication associé à la
          souscription. Utiliser cela quand vous créerez le slot de réplication
          manuellement plus tard.  Une telle souscription doit également avoir à
          la fois <code class="literal">enabled</code> et <code class="literal">create_slot</code>
          positionnés à <code class="literal">false</code>.
         </p></dd></dl></div><p>
     </p><p>
      Les paramètres suivants contrôlent le comportement de la réplication pour
      la souscription après sa création :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">binary</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie si la souscription réclamera au publieur d'envoyer les
          données au format binaire (contrairement au texte). La valeur par
          défaut est <code class="literal">false</code>. Même quand cette option est
          activée, seuls les types de données qui ont les fonctions d'envoi et
          de réception binaire seront transférés en binaire.
         </p><p>
          Lors d'une réplication entre versions différentes, le publieur
          pourrait avoir une fonction d'envoi binaire pour certains types de
          données mais que le souscripteur n'ait pas de fonction de réception
          binaire pour ce type.  Dans ce cas, le transfert de données échouera
          et l'option <code class="literal">binary</code> ne pourra pas être utilisée.
         </p></dd><dt><span class="term"><code class="literal">copy_data</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie si les données existantes dans les publications qui sont
          en train d'être souscrites devraient être copiées une fois la
          réplication démarrée. La valeur par défaut est
          <code class="literal">true</code>.
         </p><p>
          Si les publications contiennent des clauses <code class="literal">WHERE</code>,
          elles affecteront les données copiées. Référez-vous à <a class="xref" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-NOTES" title="Notes">Notes</a> pour les détails.
         </p></dd><dt><span class="term"><code class="literal">streaming</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie l'activation du flux de transactions en cours pour cette
          souscription. Par défaut, toutes les transactions sont entièrement
          décodées sur le publieur, puis envoyées entièrement au souscripteur.
         </p></dd><dt><span class="term"><code class="literal">synchronous_commit</code> (<code class="type">enum</code>)</span></dt><dd><p>
          La valeur de ce paramètre surcharge le paramètre <a class="xref" href="runtime-config-wal.html#GUC-SYNCHRONOUS-COMMIT">synchronous_commit</a> pour les processus workers
          d'application de cette souscription. La valeur par défaut est
          <code class="literal">off</code>.
         </p><p>
          Il est sans danger d'utiliser <code class="literal">off</code> pour la
          réplication logique : si le souscripteur perd des transactions à
          cause d'une synchronisation manquée, les données seront renvoyées par
          le serveur publiant les données.
         </p><p>
          Un paramétrage différent peut être appropriée si l'on utilise une
          réplication logique synchrone. Les workers de réplication logique
          rapportent les positions d'écriture et de synchronisation au serveur
          publiant les données, et, en réplication synchrone,
          ce dernier attendra que la synchronisation ait lieu.
          Cela veut dire que laisser <code class="literal">synchronous_commit</code>
          à <code class="literal">off</code> sur une souscription
          en réplication synchrone peut augmenter la
          latence des <code class="command">COMMIT</code> sur le serveur publiant les
          données. Dans ce scénario, il peut être avantageux de positionner
	  <code class="literal">synchronous_commit</code> à <code class="literal">local</code> ou
	  au-dessus.
         </p></dd><dt><span class="term"><code class="literal">two_phase</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie si la validation en deux phases est activée pour cette
          souscription. La valeur par défaut est <code class="literal">false</code>.
         </p><p>
          Quand la validation en deux phases est activée, les transactions
          préparées sont envoyés au souscripteur au moment du <code class="command">PREPARE
          TRANSACTION</code>, et sont traitées comme des transactions en deux
          phases, y compris sur le souscripteur. Sinon, les requêtes préparées
          sont envoyés au souscripteur uniquement quand elles sont validées, et
          elles sont traitées immédiatement après par le souscripteur.
         </p><p>
          L'implémentation de la validation en deux phases requiert que la
          réplication ait terminée avec succès la synchronisation initiale des
          tables.  Donc même si <code class="literal">two_phase</code> est activé pour une
          souscription, l'état interne de la validation en deux phases reste en
          attente temporaire jusqu'à ce que la phase d'initialisation se
          termine. Voir la colonne <code class="structfield">subtwophasestate</code>
          de <a class="link" href="catalog-pg-subscription.html" title="53.54. pg_subscription"><code class="structname">pg_subscription</code></a>
          pour connaître l'état actuel de two-phase.
         </p></dd><dt><span class="term"><code class="literal">disable_on_error</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Spécifie si la souscription doit être désactivée automatiquement si
          des erreurs sont détectées par les workers de la souscription lors de
          la réplication des données du publieur. La valeur par défaut est
          <code class="literal">false</code>.
         </p></dd></dl></div><p>
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATESUBSCRIPTION-NOTES" }

<div class="pgContent"><p>
   Voir <a class="xref" href="logical-replication-security.html" title="31.9. Sécurité">Section 31.9</a> pour plus de
   détail sur comment configurer le contrôle d'accès entre la souscription et
   l'instance de publication.
  </p><p>
   Lors de la création d'un slot de réplication (comportement par défaut),
   <code class="command">CREATE SUBSCRIPTION</code> ne peut pas être exécuté à
   l'intérieur d'un bloc de transaction.
  </p><p>
   Créer une souscription qui connecte la même instance (par exemple, pour
   répliquer entre des bases de données de la même instance ou pour répliquer
   dans la même base de données) réussira seulement si le slot de réplication
   n'est pas créé dans la même commande. Sinon, l'appel à <code class="command">CREATE
    SUBSCRIPTION</code> va pauser. Pour le faire fonctionner, créer le slot
   de réplication séparément (en utilisant la fonction
   <code class="function">pg_create_logical_replication_slot</code> avec le nom de
   plugin <code class="literal">pgoutput</code>) et créer la souscription en utilisant
   le paramètre <code class="literal">create_slot = false</code>. C'est une restriction
   d'implémentation qui pourrait être supprimé dans une prochaine version.
  </p><p>
   Si une table dans la publication a une clause <code class="literal">WHERE</code>, les
   lignes pour lesquelles l'<em class="replaceable"><code>expression</code></em> s'évalue à false ou null ne seront
   pas publiées. Si la souscription a plusieurs publications dans lesquelles la
   même table a été publiée avec des clauses <code class="literal">WHERE</code>
   différentes, une ligne sera publiée si une des expressions (référant à cette
   opération de publication) sera publiée si une des expressions (référant à
   cette opération de publication) sont satisfaites. Dans le cas où différentes
   clauses <code class="literal">WHERE</code>, si une des publications n'a pas de clause
   <code class="literal">WHERE</code> (référant à cette opération de publication) ou si la
   publication est déclarée <code class="literal">FOR ALL TABLES</code> ou <code class="literal">FOR
   TABLES IN SCHEMA</code>, les lignes sont toujours publiées quelque
   soit la définition des autres expressions.  Si le souscripteur est une
   version <span class="productname">PostgreSQL</span> avant la 15, puis toute ligne
   filtrante est ignorée lors de la phase de synchronisation initiale des
   données. Pour ce cas, l'utilisateur pourrait vouloir considérer la
   suppression des données copiées initialement qui serait incompatible avec un
   filtrage précédent.  Comme la synchronisation des données ne prend pas en
   compte le paramètre de publication <code class="literal">publish</code> lors de la
   copie des tables existantes, certaines lignes pourraient être copiées sans
   être répliquées en utilisant DML. Voir <a class="xref" href="logical-replication-subscription.html#LOGICAL-REPLICATION-SUBSCRIPTION-EXAMPLES" title="31.2.2. Exemples">Section 31.2.2</a> pour des exemples.
  </p><p>
   Les souscriptions ayant plusieurs publications pour lesquels la même table
   a été publiée avec des listes de colonnes différentes ne sont pas
   supportées.
  </p><p>
   Nous autorisons que des publications inexistantes soient indiquées pour que
   les utilisateurs puissent les ajouter après coup. Ceci signifie que <a class="link" href="catalog-pg-subscription.html" title="53.54. pg_subscription"><code class="structname">pg_subscription</code></a>
   peut avoir des publications inexistantes.
  </p></div>

## Exemples { id="id-1.9.3.84.8" }

<div class="pgContent"><p>
   Créer une souscription à un serveur distant qui réplique les tables dans la
   publication <code class="literal">mypublication</code> et
   <code class="literal">insert_only</code> et démarre la réplication immédiatement après
   le commit :
   </p><pre class="programlisting">
CREATE SUBSCRIPTION mysub
         CONNECTION 'host=192.168.1.50 port=5432 user=foo dbname=foodb'
        PUBLICATION mypublication, insert_only;
   </pre><p>
  </p><p>
   Crée une souscription vers un serveur distant qui réplique les tables
   dans la publication <code class="literal">insert_only</code> et ne commence pas
   la réplication jusqu'à ce qu'elle soit activée plus tard.
   </p><pre class="programlisting">
CREATE SUBSCRIPTION mysub
         CONNECTION 'host=192.168.1.50 port=5432 user=foo dbname=foodb'
        PUBLICATION insert_only
               WITH (enabled = false);
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.84.9" }

<div class="pgContent"><p>
   <code class="command">CREATE SUBSCRIPTION</code> est une extension
   <span class="productname">PostgreSQL</span> au standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.84.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="refentrytitle">ALTER SUBSCRIPTION</span></a>, <a class="xref" href="sql-dropsubscription.html" title="DROP SUBSCRIPTION"><span class="refentrytitle">DROP SUBSCRIPTION</span></a>, <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>, <a class="xref" href="sql-alterpublication.html" title="ALTER PUBLICATION"><span class="refentrytitle">ALTER PUBLICATION</span></a></span></div>
