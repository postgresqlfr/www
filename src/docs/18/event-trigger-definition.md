---
title: "38.1. Aperçu du fonctionnement des triggers sur événement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Aperçu du fonctionnement des triggers sur événement</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/event-trigger-definition.html">17</a> / <a href="../16/event-trigger-definition.html">16</a> / <a href="../15/event-trigger-definition.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="event-triggers.html" title="Chapitre 38. Triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 38. Triggers sur événement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="event-triggers.html" title="Chapitre 38. Triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/event-trigger-definition.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="event-trigger-interface.html" title="38.2. Écrire des fonctions trigger sur événement en C">38.2. Écrire des fonctions trigger sur événement en C <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.1\. Aperçu du fonctionnement des triggers sur événement { id="EVENT-TRIGGER-DEFINITION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-LOGIN">38.1.1. login</a></span></dt><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-DDL_COMMAND_START">38.1.2. ddl_command_start</a></span></dt><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-DDL_COMMAND_END">38.1.3. ddl_command_end</a></span></dt><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-SQL_DROP">38.1.4. sql_drop</a></span></dt><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-TABLE_REWRITE">38.1.5. table_rewrite</a></span></dt><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-ABORTED-TRANSACTIONS">38.1.6. Triggers d'événements dans les transactions annulées</a></span></dt><dt><span class="sect2"><a href="event-trigger-definition.html#EVENT-TRIGGER-CREATING">38.1.7. Création de triggers d'événements</a></span></dt></dl></div><p>
   Un trigger sur événement se déclenche chaque fois que l'événement qui lui
   est associé se déclenche sur la base qui lui est définie. Pour le moment,
   les événements supportés sont
   <code class="literal">login</code>,
   <code class="literal">ddl_command_start</code>,
   <code class="literal">ddl_command_end</code>,
   <code class="literal">table_rewrite</code>
   et <code class="literal">sql_drop</code>.
   Le support pour des événements additionnels pourrait être ajouté dans
   des versions ultérieures.
  </p></div>

### 38\.1\.1\. login { id="EVENT-TRIGGER-LOGIN" }

<div class="pgContent"><p>
   L'événement <code class="literal">login</code> survient quand un utilisateur
   authentifié se connecte au système. Tout bug dans la procédure du trigger
   pour cet événement pourrait empêcher une connexion réussie au système. De
   tels bugs peuvent être contournés en configurant <a class="xref" href="runtime-config-client.html#GUC-EVENT-TRIGGERS">event_triggers</a> à <code class="literal">false</code>, soit dans une
   chaîne de connexion soit dans un fichier de configuration. Vous pouvez
   aussi redémarrer le système en mode simple-utilisateur (les triggers sur
   événement sont désactivés dans ce cas). Voir la page de référence de <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a> pour des détails sur l'utilisation du mode
   simple-utilisateur. L'événement <code class="literal">login</code> se déclenchera
   aussi sur les serveurs secondaires. Pour empêcher les serveurs de devenir
   inaccessibles, de tels triggers doivent éviter d'écrire quoi que ce soit
   dans la base s'ils sont exécutés sur un serveur secondaire. De plus, il
   est recommandé d'éviter les requêtes longues à exécuter dans des triggers
   sur événement <code class="literal">login</code>. Notez que, par exemple, annuler
   une connexion dans <span class="application">psql</span> n'annulera pas le
   trigger <code class="literal">login</code> en cours d'exécution.
  </p><p>
    Pour un exemple sur la façon d'utiliser le trigger d'événement
    <code class="literal">login</code>, voir <a class="xref" href="event-trigger-database-login-example.html" title="38.5. Exemple de trigger sur événement de connexion">Section 38.5</a>.
  </p></div>

### 38\.1\.2\. ddl\_command\_start { id="EVENT-TRIGGER-DDL_COMMAND_START" }

<div class="pgContent"><p>
   L'événement <code class="literal">ddl_command_start</code> se déclenche juste avant
   l'exécution d'une commande DDL. Les commandes DDL dans ce contexte sont :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><code class="literal">CREATE</code></p></li><li class="listitem"><p><code class="literal">ALTER</code></p></li><li class="listitem"><p><code class="literal">DROP</code></p></li><li class="listitem"><p><code class="literal">COMMENT</code></p></li><li class="listitem"><p><code class="literal">GRANT</code></p></li><li class="listitem"><p><code class="literal">IMPORT FOREIGN SCHEMA</code></p></li><li class="listitem"><p><code class="literal">REINDEX</code></p></li><li class="listitem"><p><code class="literal">REFRESH MATERIALIZED VIEW</code></p></li><li class="listitem"><p><code class="literal">REVOKE</code></p></li><li class="listitem"><p><code class="literal">SECURITY LABEL</code></p></li></ul></div><p>
   <code class="literal">ddl_command_start</code> se produit également juste avant
   l'exécution d'une commande <code class="literal">SELECT INTO</code>, car cela est
   équivalent à <code class="literal">CREATE TABLE AS</code>.
  </p><p>
   À titre d'exception, cet événement ne se produit pas pour les commandes DDL
   ciblant des objets partagés :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>bases de données</p></li><li class="listitem"><p>rôles (définitions de rôles et appartenances aux rôles)</p></li><li class="listitem"><p>tablespaces</p></li><li class="listitem"><p>droits sur les paramètres</p></li><li class="listitem"><p><code class="command">ALTER SYSTEM</code></p></li></ul></div><p>
   Cet événement ne se produit pas non plus pour les commandes ciblant les
   triggers d'événement eux-mêmes.
 </p><p>
   Aucune vérification de l'existence ou de l'inexistence de l'objet affecté
   n'est effectuée avant le déclenchement du trigger d'événement.
 </p></div>

### 38\.1\.3\. ddl\_command\_end { id="EVENT-TRIGGER-DDL_COMMAND_END" }

<div class="pgContent"><p>
   L'événement <code class="literal">ddl_command_end</code> se déclenche juste après
   l'exécution de ces même ensembles de commandes que <code class="literal">ddl_command_start</code>. Pour obtenir
   plus de détails sur les opérations <acronym class="acronym">DDL</acronym> qui
   interviennent, utilisez la fonction renvoyant un ensemble de lignes
   <code class="literal">pg_event_trigger_ddl_commands()</code> à partir du code du
   trigger répondant à l'événement <code class="literal">ddl_command_end</code>
   (voir <a class="xref" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d'événement">Section 9.30</a>). Notez que le trigger
   est exécuté après les actions qui sont intervenues (mais avant
   les validations de transactions), aussi les catalogues systèmes qui
   peuvent être lus ont déjà été modifiés.
  </p></div>

### 38\.1\.4\. sql\_drop { id="EVENT-TRIGGER-SQL_DROP" }

<div class="pgContent"><p>
   L'événement <code class="literal">sql_drop</code> se déclenche juste avant le trigger
   sur événement <code class="literal">ddl_command_end</code> pour toute opération qui
   supprime des objets de la base. Notez qu'outre les commandes
   <code class="literal">DROP</code> évidentes, certaines commandes
   <code class="literal">ALTER</code> peuvent également déclencher un événement
   <code class="literal">sql_drop</code>.
  </p><p>
   Pour lister les objets qui ont été supprimés,
   utilisez la fonction retournant des ensembles d'objets <code class="literal">pg_event_trigger_dropped_objects()</code>
   depuis le code du trigger sur événement <code class="literal">sql_drop</code>
   (voir <a class="xref" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d'événement">Section 9.30</a>). Notez que le trigger est
   exécuté après que les objets aient été supprimés du catalogue système, il
   n'est donc plus possible de les examiner.
  </p></div>

### 38\.1\.5\. table\_rewrite { id="EVENT-TRIGGER-TABLE_REWRITE" }

<div class="pgContent"><p>
   L'événement <code class="literal">table_rewrite</code> se déclenche juste
   avant qu'une table soit modifiée par certaines actions des commandes
   <code class="literal">ALTER TABLE</code> et <code class="literal">ALTER TYPE</code>. Il
   existe d'autres commandes qui permettent de modifier une table, tel
   que <code class="literal">CLUSTER</code> et <code class="literal">VACUUM</code>, mais
   l'événement <code class="literal">table_rewrite</code> n'est pas déclenché
   pour eux.
   Pour trouver l'OID de la table qui a été réécrite, utilisez la fonction
    <code class="literal">pg_event_trigger_table_rewrite_oid()</code>, to discover the
    reason(s) for the rewrite, use the function
    <code class="literal">pg_event_trigger_table_rewrite_reason()</code> (see <a class="xref" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d'événement">Section 9.30</a>).
   </p></div>

### 38\.1\.6\. Triggers d'événements dans les transactions annulées { id="EVENT-TRIGGER-ABORTED-TRANSACTIONS" }

<div class="pgContent"><p>
   Les triggers sur événement (comme les autres fonctions) ne peuvent être
   exécutés dans une transaction annulée. Ainsi, si une commande DDL échoue
   avec une erreur, tout trigger <code class="literal">ddl_command_end</code> associé
   ne sera pas exécuté. Inversement, si un trigger <code class="literal">ddl_command_start</code>
   échoue avec une erreur, aucun autre trigger sur événement ne se déclenchera,
   et aucune tentative ne sera faite pour exécuter la commande elle-même. De
   la même façon, si une commande <code class="literal">ddl_command_end</code> échoue
   avec une erreur, les effets de la commande DDL seront annulés, comme elles
   l'auraient été dans n'importe quel autre cas où la transaction qui la contient
   est annulée.
  </p></div>

### 38\.1\.7\. Création de triggers d'événements { id="EVENT-TRIGGER-CREATING" }

<div class="pgContent"><p>
   Les triggers sur événement sont créés en utilisant la commande <a class="xref" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER"><span class="refentrytitle">CREATE EVENT TRIGGER</span></a>.
   Afin de créer un trigger sur événement, vous devez d'abord créer une
   fonction avec le type de retour spécial <code class="literal">event_trigger</code>.
   Cette fonction n'a pas besoin (et ne devrait pas) retourner de valeur ; le
   type de retour sert uniquement comme signal pour que la fonction soit
   appelée comme un trigger sur événement.
  </p><p>
   Si plus d'un trigger sur événement est défini pour un événement particulier,
   ils seront déclenchés par ordre alphabétique de leur nom.
  </p><p>
   Une définition de trigger peut également spécifier une condition
   <code class="literal">WHEN</code> pour que, par exemple, un trigger
   <code class="literal">ddl_command_start</code> ne soit déclenché que pour des commandes
   particulières que l'utilisateur souhaite intercepter. Une utilisation typique
   de tels triggers serait de restreindre la portée des opérations DDL que les
   utilisateurs peuvent exécuter.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="event-triggers.html" title="Chapitre 38. Triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 38. Triggers sur événement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="event-triggers.html" title="Chapitre 38. Triggers sur événement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/event-trigger-definition.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="event-trigger-interface.html" title="38.2. Écrire des fonctions trigger sur événement en C">38.2. Écrire des fonctions trigger sur événement en C <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/event-trigger-definition.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/event-trigger.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
