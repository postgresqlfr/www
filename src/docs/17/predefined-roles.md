---
title: "21.5. Rôles prédéfinis"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Rôles prédéfinis</span><div class="supported-versions">Supported Versions: <a href="../18/predefined-roles.html">18</a> / <strong>17</strong> / <a href="../16/predefined-roles.html">16</a> / <a href="../15/predefined-roles.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="role-removal.html" title="21.4. Supprimer des rôles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.4. Supprimer des rôles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/predefined-roles.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="perm-functions.html" title="21.6. Sécurité des fonctions">21.6. Sécurité des fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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

   </p></div>

```sql
GRANT pg_signal_backend TO admin_user;
   
```

<div class="pgContent"><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="role-removal.html" title="21.4. Supprimer des rôles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.4. Supprimer des rôles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/predefined-roles.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="perm-functions.html" title="21.6. Sécurité des fonctions">21.6. Sécurité des fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/predefined-roles.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/user-manag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
