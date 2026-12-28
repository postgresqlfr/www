---
title: "53.5. Protocole de réplication logique en flux"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Protocole de réplication logique en flux</span><div class="supported-versions">Supported Versions: <a href="../18/protocol-logical-replication.html">18</a> / <strong>17</strong> / <a href="../16/protocol-logical-replication.html">16</a> / <a href="../15/protocol-logical-replication.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="protocol-replication.html" title="53.4. Protocole de réplication en flux"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.4. Protocole de réplication en flux</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 53. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/protocol-logical-replication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-message-types.html" title="53.6. Types de données des messages">53.6. Types de données des messages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.5\. Protocole de réplication logique en flux { id="PROTOCOL-LOGICAL-REPLICATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="protocol-logical-replication.html#PROTOCOL-LOGICAL-REPLICATION-PARAMS">53.5.1. Paramètres de la réplication logique en flux</a></span></dt><dt><span class="sect2"><a href="protocol-logical-replication.html#PROTOCOL-LOGICAL-MESSAGES">53.5.2. Messages du protocole de réplication logique</a></span></dt><dt><span class="sect2"><a href="protocol-logical-replication.html#PROTOCOL-LOGICAL-MESSAGES-FLOW">53.5.3. Flot des messages du protocole de réplication logique</a></span></dt></dl></div><p>
  Cette section décrit le protocole de réplication logique qui consiste en un
  flux de message démarré par la commande  <code class="literal">START_REPLICATION</code>
  <code class="literal">SLOT</code> <em class="replaceable"><code>nom_slot</code></em>
  <code class="literal">LOGICAL</code>.
 </p><p>
  Le protocole de réplication logique en flux se base sur les primitives du
  protocole de réplication physique en flux.
 </p><p>
  Le décodage logique <span class="productname">PostgreSQL</span> accepte des plugins
  de sortie. <code class="literal">pgoutput</code> est le plugin standard utilisé par la
  réplication logique native.
 </p></div>

### 53\.5\.1\. Paramètres de la réplication logique en flux { id="PROTOCOL-LOGICAL-REPLICATION-PARAMS" }

<div class="pgContent"><p>
   En utilisant la commande de réplication logique
   <code class="literal">START_REPLICATION</code>, le plugin <code class="literal">pgoutput</code>
   accepte les options suivantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      proto_version
     </span></dt><dd><p>
       La version du protocole. Actuellement, les versions <code class="literal">1</code>,
       <code class="literal">2</code>, <code class="literal">3</code> et <code class="literal">4</code> sont
       supportées. Une version valide est requise.
      </p><p>
       La version <code class="literal">2</code> n'est supportée qu'à partir de la version
       14 et permet la transmission de transactions volumineuses non terminées.
      </p><p>
       La version <code class="literal">3</code> n'est supportée qu'à partir de la version
       15 et permet l'utilisation de la validation en deux phases (2PC) avec la
       réplication logique.
      </p><p>
       La version <code class="literal">4</code> est acceptée uniquement à partir de la
       version 16, et elle permet l'envoi de grandes transactions en cours pour
       une application en parallèle.
      </p></dd><dt><span class="term">
      publication_names
     </span></dt><dd><p>
       Liste séparée par des virgules contenant les noms de publication
       auxquelles s'abonner (recevoir les modifications). Les noms individuels
       de publication sont traités comme des noms d'objets standard et peuvent
       être mis entre guillemets si nécessaire. Il est requis d'indiquer
       au moins un nom de publication.
      </p></dd><dt><span class="term">
      binary
     </span></dt><dd><p>
       Option booléenne pour utiliser le mode de transfert binaire. Le mode
       binaire est plus rapide que le mode texte mais un peu moins robuste.
      </p></dd><dt><span class="term">
      messages
     </span></dt><dd><p>
       Option booléenne pour activer l'envoi de messages qui sont écrits par
       <code class="function">pg_logical_emit_message</code>.
      </p></dd><dt><span class="term">
      streaming
     </span></dt><dd><p>
       Option pour activer l'envoi en flux des transactions en cours. Les
       valeurs valides sont <code class="literal">off</code> (la valeur par défaut),
       <code class="literal">on</code> et <code class="literal">parallel</code>. La valeur
       <code class="literal">parallel</code> active l'envoi d'informations supplémentaires
       avec quelques messages utilisés pour la parallélisation. La version du
       protocole est au minimum la 2 pour le configurer à <code class="literal">on</code>.
       La version 4 est requise pour le configurer à la valeur
       <code class="literal">parallel</code>.
      </p></dd><dt><span class="term">
      two_phase
     </span></dt><dd><p>
       Option booléenne pour activer les transactions en deux phases. Il est
       requis d'activer au minimum la version3 du protocole.
      </p></dd><dt><span class="term">
      origin
     </span></dt><dd><p>
       Option pour envoyer les changements suivant leur origine. Les valeurs
       possibles sont <code class="literal">none</code> pour envoyer uniquement les
       changements qui n'ont pas d'origine associée, et <code class="literal">any</code>
       pour envoyer les changements quelque soit leur origine. Ceci peut être
       utilisé pour éviter des boucles (réplication infinie de la même donnée)
       parmi les nœuds de réplication.
      </p></dd></dl></div><p>

  </p></div>

### 53\.5\.2\. Messages du protocole de réplication logique { id="PROTOCOL-LOGICAL-MESSAGES" }

<div class="pgContent"><p>
   Les messages individuels du protocole sont discutés dans les sous-sections
   suivantes. Les messages individuels sont décrits dans
   <a class="xref" href="protocol-logicalrep-message-formats.html" title="53.9. Formats des messages de la réplication logique">Section 53.9</a>.
  </p><p>
   Tous les message haut niveau du protocole commencent avec un octet de type
   de message. Bien que représenté dans le code comme un caractère, c'est en
   fait un octet signé sans encodage associé.
  </p><p>
   Comme le protocole de réplication en flux fournit une longueur de message,
   il n'est pas nécessaire que les messages haut niveau du protocole embarquent
   une longueur dans leur en-tête.
  </p></div>

### 53\.5\.3\. Flot des messages du protocole de réplication logique { id="PROTOCOL-LOGICAL-MESSAGES-FLOW" }

<div class="pgContent"><p>
   À l'exception de la commande <code class="literal">START_REPLICATION</code> et des
   messages de progression du rejeu, toutes les informations se déplacent
   uniquement du backend vers le client.
  </p><p>
   Le protocole de réplication logique envoie les transactions individuelles
   l'une après l'autre. Cela signifie que tous les messages entre une paire de
   messages Begin et Commit appartiennent à la même transaction. De façon
   similaire, tous les messages entre une paire de messages Begin Prepare et
   Prepare appartiennent à la même transaction.  Il envoie aussi les changements
   de grosses transactions en cours entre une paire de messages Stream Start et
   Stream Stop. Le dernier lot d'une telle transaction contient un message
   Stream Commit ou Stream Abort.
  </p><p>
   Chaque transaction envoyée contient zéro ou plusieurs messages DML (Insert,
   Update, Delete). Dans le cas d'une configuration en cascade, elle peut aussi
   contenir des messages Origin. Le message origine indique que la transaction
   provient d'un autre nœud de réplication. Comme un nœud de réplication peut
   être à peu près tout dans le cas du protocole de réplication logique, le seul
   identifiant est le nom de l'origine. C'est au client de gérer ceci.  Le
   message Origin est toujours envoyé avant tout message DML dans la
   transaction.
  </p><p>
   Chaque message DML contient un OID de relation, identifiant la relation
   concernée. Avant le premier message DML pour un OID de relation donné, un
   message Relation sera envoyé, décrivant le schéma de cette relation. Après
   cela, un nouveau message Relation sera envoyé si la définition de la relation
   a changé depuis l'envoi du dernier message Relation.  (Le protocole suppose
   que le client est capable de se rappeler de cette méta donnée pour toutes les
   relations impliquées.)
  </p><p>
   Les messages Relation identifient les types des colonnes par leur OID. Dans
   le cas d'un type interne, il est supposé que le client peut rechercher cet
   OID localement, donc aucune donnée supplémentaire n'est nécessaire. Pour les
   OID de type utilisateur, un message Type sera envoyé avant le message
   Relation pour fournir le nom du type associé à cet OID. De ce fait, un
   client qui a besoin d'identifier spécifiquement les types des colonnes d'une
   relation devrait placer en cache le contenu des messages Type, et consulter
   ce cache pour vérifier si l'OID du type y est défini. Dans le cas contraire,
   il sera possible de rechercher localement l'OID du type.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="protocol-replication.html" title="53.4. Protocole de réplication en flux"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.4. Protocole de réplication en flux</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 53. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/protocol-logical-replication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-message-types.html" title="53.6. Types de données des messages">53.6. Types de données des messages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/protocol-logical-replication.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/protocol.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
