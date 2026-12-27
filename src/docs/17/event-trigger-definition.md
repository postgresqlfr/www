---
title: "38.1. Aperçu du fonctionnement des triggers sur événement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Aperçu du fonctionnement des triggers sur événement</span><div class="supported-versions">Supported Versions: <a href="../18/event-trigger-definition.html">18</a> / <strong>17</strong> / <a href="../16/event-trigger-definition.html">16</a> / <a href="../15/event-trigger-definition.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-matrix.html" title="38.2. Matrice de déclenchement des triggers sur événement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 38. Triggers sur événement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.2. Matrice de déclenchement des triggers sur événement</td></tr></table></div></div>

## 38\.1\. Aperçu du fonctionnement des triggers sur événement { id="EVENT-TRIGGER-DEFINITION" }

<div class="pgContent"><p>
   Un trigger sur événement se déclenche chaque fois que l'événement qui lui
   est associé se déclenche sur la base qui lui est définie. Pour le moment,
   les seuls événements supportés sont
   <code class="literal">login</code>,
   <code class="literal">ddl_command_start</code>,
   <code class="literal">ddl_command_end</code>,
   <code class="literal">table_rewrite</code>
   et <code class="literal">sql_drop</code>.
   Le support pour des événements additionnels pourrait être ajouté dans
   des versions ultérieures.
  </p><p>
   L'événement <code class="literal">login</code> survient quand un utilisateur
   authentifié se connecte au système. Tout bug dans la procédure du trigger
   pour cet événement pourrait empêcher une connexion réussie au système. De
   tels bugs peuvent être contournés en configurant <a class="xref" href="runtime-config-client.html#GUC-EVENT-TRIGGERS">event_triggers</a> à <code class="literal">false</code>, soit dans une
   chaîne de connexion soit dans un fichier de configuration. Vous pouvez
   aussi redémarrer le système en mode simple-utilisateur(les triggers sur
   événement sont désactivés dans ce cas). Voir la page de référence de <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a> pour des détails sur l'utilisation du mode
   simple-utilisateur. L'événement <code class="literal">login</code> se déclenchera
   aussi sur les serveurs secondaires. Pour empêcher les serveurs de devenir
   inaccessibles, de tels triggers doivent éviter d'écrire quoi que ce soit
   dans la base s'ils sont exécutés sur un serveur secondaire. De plus, il
   est recommendé d'éviter les requêtes longues à exéciter dans des triggers
   sur événement <code class="literal">login</code>. Notez que, par exemple, annuler
   une connexion dans <span class="application">psql</span> n'annulera pas le
   trigger <code class="literal">login</code> en cours d'exécution.
  </p><p>
   L'événement <code class="literal">ddl_command_start</code> se déclenche juste avant
   l'exécution d'une commande <code class="literal">CREATE</code>, <code class="literal">ALTER</code>,
   <code class="literal">DROP</code>, <code class="literal">SECURITY LABEL</code>,
   <code class="literal">COMMENT</code>, <code class="literal">GRANT</code> ou
   <code class="literal">REVOKE</code>. Aucune vérification n'est effectuée sur
   l'existence ou non de l'objet avant de déclencher le trigger sur événement.
   Attention, cet événement ne se déclenche pas
   pour les commandes DDL visant les objets partagés  --  bases de données, rôles,
   et tablespaces  --  ou pour les commandes visant les triggers sur événement
   eux-même. Le mécanisme de trigger sur événement ne supporte pas ces types
   d'objets.
   <code class="literal">ddl_command_start</code> se déclenche également juste avant
   l'exécution d'une commande <code class="literal">SELECT INTO</code>, celle-ci étant
   l'équivalent de <code class="literal">CREATE TABLE AS</code>.
  </p><p>
   L'événement <code class="literal">ddl_command_end</code> se déclenche juste après
   l'exécution de ces même ensembles de commandes. Pour obtenir
   plus de détails sur les opérations <acronym class="acronym">DDL</acronym> qui
   interviennent, utilisez la fonction renvoyant un ensemble de lignes
   <code class="literal">pg_event_trigger_ddl_commands()</code> à partir du code du
   trigger répondant à l'événement <code class="literal">ddl_command_end</code>
   (voir <a class="xref" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d'événement">Section 9.30</a>). Notez que le trigger
   est exécuté après les actions qui sont intervenues (mais avant
   les validations de transactions), aussi les catalogues systèmes qui
   peuvent être lus ont déjà été modifiés.
  </p><p>
   L'événement <code class="literal">sql_drop</code> se déclenche juste avant le trigger
   sur événement <code class="literal">ddl_command_end</code> pour toute opération qui
   supprime des objets de la base. Pour lister les objets qui ont été supprimés,
   utilisez la fonction retournant des ensembles d'objets <code class="literal">pg_event_trigger_dropped_objects()</code>
   depuis le code du trigger sur événement <code class="literal">sql_drop</code>
   (voir <a class="xref" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d'événement">Section 9.30</a>). Notez que le trigger est
   exécuté après que les objets aient été supprimés du catalogue système, il
   n'est donc plus possible de les examiner.
  </p><p>
   L'événement <code class="literal">table_rewrite</code> se déclenche juste
   avant qu'une table soit modifiée par certaines actions des commandes
   <code class="literal">ALTER TABLE</code> et <code class="literal">ALTER TYPE</code>. Il
   existe d'autres commandes qui permettent de modifier une table, tel
   que <code class="literal">CLUSTER</code> et <code class="literal">VACUUM</code>, mais
   l'événement <code class="literal">table_rewrite</code> n'est pas déclenché
   pour eux.
   Pour trouver l'OID de la table qui a été réécrite, utilisez la fonction
   <code class="literal">pg_event_trigger_table_rewrite_oid()</code> (voir
   <a class="xref" href="functions-event-triggers.html" title="9.30. Fonctions de trigger d'événement">Section 9.30</a>). Pour trouver la raison de la
   réécriture, utilisez la fonction
   <code class="literal">pg_event_trigger_table_rewrite_reason()</code>.
  </p><p>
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
  </p><p>
   Pour une liste complète des commandes supportées par le mécanisme des
   triggers sur événement, voir
   <a class="xref" href="event-trigger-matrix.html" title="38.2. Matrice de déclenchement des triggers sur événement">Section 38.2</a>.
  </p><p>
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
