---
title: "38.1. Aperçu du fonctionnement des triggers sur événement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Aperçu du fonctionnement des triggers sur événement</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/event-trigger-definition.html">17</a> / <a href="../16/event-trigger-definition.html">16</a> / <a href="../15/event-trigger-definition.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-interface.html" title="38.2. Écrire des fonctions trigger sur événement en C">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 38. Triggers sur événement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.2. Écrire des fonctions trigger sur événement en C</td></tr></table></div></div>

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
   </p></div>
