---
title: "21.5. Rôles prédéfinis"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Rôles prédéfinis</span><div class="supported-versions">Supported Versions: <a href="../18/predefined-roles.html">18</a> / <strong>17</strong> / <a href="../16/predefined-roles.html">16</a> / <a href="../15/predefined-roles.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="role-removal.html" title="21.4. Supprimer des rôles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="perm-functions.html" title="21.6. Sécurité des fonctions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.4. Supprimer des rôles </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.6. Sécurité des fonctions</td></tr></table></div></div>

## 21\.5\. Rôles prédéfinis { id="PREDEFINED-ROLES" }

<div class="pgContent"><a id="id-1.6.8.9.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> fournit un ensemble de rôles prédéfinis
   qui permettent d'accéder à certaines fonctionnalités et informations
   privilégiées, couramment nécessaires. Les administrateurs (y compris les
   rôles qui ont le privilège <code class="literal">CREATEROLE</code>) peuvent
   octroyer (<code class="command">GRANT</code>) ces rôles aux utilisateurs et/ou à
   d'autres rôles dans leur environnement, fournissant à ces utilisateurs un
   accès aux fonctionnalités et informations spécifiées.
  </p><p>
   Les rôles prédéfinis sont décrits dans <a class="xref" href="predefined-roles.html#PREDEFINED-ROLES-TABLE" title="Tableau 21.1. Rôles prédéfinis">Tableau 21.1</a>.
   Notez que les autorisations spécifiques pour chacun des rôles peuvent changer
   à l'avenir à mesure que des fonctionnalités supplémentaires sont ajoutées.
   Les administrateurs doivent surveiller les notes de version pour les
   changements.
  </p><div class="table" id="PREDEFINED-ROLES-TABLE"><p class="title"><strong>Tableau 21.1. Rôles prédéfinis</strong></p><div class="table-contents"><table class="table" summary="Rôles prédéfinis" border="1"><colgroup><col class="col1" /><col class="col2" /></colgroup><thead><tr><th>Rôle</th><th>Accès autorisé</th></tr></thead><tbody><tr><td>pg_read_all_data</td><td>Lit toutes les données (tables, vues, séquences), comme si le
       rôle avait le droit <code class="command">SELECT</code> sur ces objets, et le
       droit <code class="command">USAGE</code> sur tous les schémas, même sans les
       avoir explicitement. Ce rôle n'a pas l'attribut
       <code class="literal">BYPASSRLS</code> de configuré. Si RLS est utilisé, un
       administrateur pourrait vouloir ajouter <code class="literal">BYPASSRLS</code>
       sur les rôles ayant cet accès.</td></tr><tr><td>pg_write_all_data</td><td>Écrit toutes les données (tables, vues, séquences), comme si le
       rôle avait les droits <code class="command">INSERT</code>,
       <code class="command">UPDATE</code>, and <code class="command">DELETE</code> sur ces
       objets, et le droit <code class="command">USAGE</code> sur tous les schémas,
       même sans les avoir explicitement. Ce rôle n'a pas l'attribut
       <code class="literal">BYPASSRLS</code> de configuré. Si RLS est utilisé, un
       administrateur pourrait vouloir ajouter <code class="literal">BYPASSRLS</code>
       sur les rôles ayant cet accès.</td></tr><tr><td>pg_read_all_settings</td><td>Lit toutes les variables de configuration, y compris celles
       normalement visibles des seuls superutilisateurs.</td></tr><tr><td>pg_read_all_stats</td><td>Lit toutes les vues pg_stat_* et utilise plusieurs extensions
       relatives aux statistiques, y compris celles normalement visibles des
       seuls superutilisateurs.</td></tr><tr><td>pg_database_owner</td><td>None.  Membership consists, implicitly, of the current database owner.</td></tr><tr><td>pg_stat_scan_tables</td><td>Exécute des fonctions de monitoring pouvant prendre des verrous
       <code class="literal">ACCESS SHARE</code> sur les tables, potentiellement
       pour une longue durée.</td></tr><tr><td>pg_monitor</td><td>Lit et exécute plusieurs vues et fonctions de monitoring.
       Ce rôle est membre de <code class="literal">pg_read_all_settings</code>,
       <code class="literal">pg_read_all_stats</code> et
       <code class="literal">pg_stat_scan_tables</code>.</td></tr><tr><td>pg_signal_backend</td><td>Envoie un signal à un autre processus serveur (par exemple pour
       annuler une requête ou fermer une session).</td></tr><tr><td>pg_read_server_files</td><td>Autoriser la lecture de fichiers sur tous les emplacements
       accessibles par le serveur de bases de données avec COPY et les autres
       fonctions d'accès de fichiers.</td></tr><tr><td>pg_write_server_files</td><td>Autoriser l'écriture de fichiers sur tous les emplacements
       accessibles par le serveur de bases de données avec COPY et les autres
       fonctions d'accès de fichiers.</td></tr><tr><td>pg_execute_server_program</td><td>Autoriser l'exécution de programmes sur le serveur de bases de
       données en tant que l'utilisateur qui exécute le moteur de bases de
       données, avec COPY et les autres fonctions qui permettent l'exécution
       d'un programme sur le serveur.</td></tr><tr><td>pg_checkpoint</td><td>Autoriser l'exécution de la commande
      <a class="link" href="sql-checkpoint.html" title="CHECKPOINT"><code class="command">CHECKPOINT</code></a>.</td></tr><tr><td>pg_maintain</td><td>Autoriser l'exécution de
       <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>,
       <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>,
       <a class="link" href="sql-cluster.html" title="CLUSTER"><code class="command">CLUSTER</code></a>,
       <a class="link" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><code class="command">REFRESH MATERIALIZED VIEW</code></a>,
       <a class="link" href="sql-reindex.html" title="REINDEX"><code class="command">REINDEX</code></a>,
       et <a class="link" href="sql-lock.html" title="LOCK"><code class="command">LOCK TABLE</code></a> sur
       toutes les relations, comme si le rôle avait le droit
       <code class="literal">MAINTAIN</code> sur ces objets, même sans l'avoir
       explicitement.</td></tr><tr><td>pg_use_reserved_connections</td><td>Autorise l'utilisation des slots de connexion réservés via
      <a class="xref" href="runtime-config-connection.html#GUC-RESERVED-CONNECTIONS">reserved_connections</a>.</td></tr><tr><td>pg_create_subscription</td><td>Donne le droit <code class="literal">CREATE</code> sur la base de données
      pour exécuter
      <a class="link" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><code class="command">CREATE SUBSCRIPTION</code></a>.</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les rôles <code class="literal">pg_monitor</code>,
   <code class="literal">pg_read_all_settings</code>,
   <code class="literal">pg_read_all_stats</code> et
   <code class="literal">pg_stat_scan_tables</code> ont pour but de permettre aux
   administrateurs de configurer aisément un rôle en vue de superviser le
   serveur de base de données. Ils accordent un ensemble de privilèges
   permettant au rôle de lire plusieurs paramètres de configuration,
   statistiques et information système normalement réservés aux
   superutilisateurs.
  </p><p>
   Le rôle <code class="literal">pg_database_owner</code> a un membre implicite, à savoir
   le propriétaire de la base de données en cours. Comme tout rôle, il peut être
   propriétaire des objets et recevoir des autorisations d'accès.  En
   conséquence, une fois que <code class="literal">pg_database_owner</code> a des droits
   dans une base modèle, chaque propriétaire d'une base créée à partir de ce
   modèle peut exercer ces droits.  <code class="literal">pg_database_owner</code> ne peut
   pas être un membre d'un autre rôle, et il ne peut pas avoir de membres non
   implicites. Au départ, ce rôle est le propriétaire du schéma
   <code class="literal">public</code>, pour que chaque propriétaire de base gouverne
   l'utilisation locale de ce schéma.
  </p><p>
   Le rôle <code class="literal">pg_signal_backend</code> a pour but de permettre aux
   administrateurs d'autoriser des rôles de confiance mais non
   superutilisateurs à envoyer des signaux à d'autres processus. Actuellement,
   ce rôle active l'envoi de signaux pour annuler une requête exécutée par un
   autre processus ou pour terminer une session. Néanmoins, un utilisateur
   membre de ce rôle ne peut pas envoyer ce type de signaux à un processus
   appartenant à un superutilisateur. Voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL" title="9.28.2. Fonctions d'envoi de signaux">Section 9.28.2</a>.
  </p><p>
   Les rôles <code class="literal">pg_read_server_files</code>,
   <code class="literal">pg_write_server_files</code> et
   <code class="literal">pg_execute_server_program</code> ont pour but de permettre aux
   administrateurs de disposer de rôles de confiance, mais non
   superutilisateur, capables d'accéder à des fichiers et d'exécuter des
   programmes sur le serveur de bases de données en tant que l'utilisateur qui
   exécute le moteur de bases de données. Comme ces rôles sont capables
   d'accéder à tout fichier sur le système de fichiers du serveur, ils
   contournent toutes les vérifications d'accès au niveau de la base de
   données lors d'accès directs aux fichiers. Ils peuvent utiliser cela pour
   obtenir un accès de niveau superutilisateur. De ce fait, une attention
   toute particulière doit être prise lors de l'affectation de ces rôles aux
   utilisateurs.
  </p><p>
   On portera une attention particulière en accordant ces rôles afin de
   garantir qu'ils ne sont utilisés qu'en cas de nécessiter et en comprenant
   que ces rôles donnent accès à des informations importantes.
  </p><p>
   Les administrateurs peuvent autoriser l'accès à ces rôles aux utilisateurs en utilisant
   la commande <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a> :

   </p><pre class="programlisting">
GRANT pg_signal_backend TO admin_user;
   </pre><p>
  </p></div>
