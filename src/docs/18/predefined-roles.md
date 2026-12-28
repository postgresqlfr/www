---
title: "21.5. Rôles prédéfinis"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Rôles prédéfinis</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/predefined-roles.html">17</a> / <a href="../16/predefined-roles.html">16</a> / <a href="../15/predefined-roles.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="role-removal.html" title="21.4. Supprimer des rôles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.4. Supprimer des rôles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/predefined-roles.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="perm-functions.html" title="21.6. Sécurité des fonctions">21.6. Sécurité des fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.5\. Rôles prédéfinis { id="PREDEFINED-ROLES" }

<div class="pgContent"><a id="id-1.6.8.9.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> fournit un ensemble de rôles prédéfinis
   qui permettent d'accéder à certaines fonctionnalités et informations
   privilégiées, couramment nécessaires. Les administrateurs (y compris les
   rôles qui ont le privilège <code class="literal">CREATEROLE</code>) peuvent
   octroyer (<code class="command">GRANT</code>) ces rôles aux utilisateurs et/ou à
   d'autres rôles dans leur environnement, fournissant à ces utilisateurs un
   accès aux fonctionnalités et informations spécifiées. Par exemple :

</p></div>

```sql
GRANT pg_signal_backend TO admin_user;
```

<div class="pgContent"><p>
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Il est important de faire attention quand on donne ces rôles à s'assurer
    qu'ils sont uniquement utilisés si nécessaire et avec la compréhension que
    ces rôles donnent accès à des informations importantes.
   </p></div><p>
   Les rôles prédéfinis sont décrits ci-dessous.
   Notez que les autorisations spécifiques pour chacun des rôles peuvent changer
   à l'avenir à mesure que des fonctionnalités supplémentaires sont ajoutées.
   Les administrateurs doivent surveiller les notes de version pour les
   changements.
   </p><div class="variablelist"><dl class="variablelist"><dt id="PREDEFINED-ROLE-PG-CHECKPOINT"><span class="term"><code class="varname">pg_checkpoint</code></span> <a href="#PREDEFINED-ROLE-PG-CHECKPOINT" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_checkpoint</code> permet l'exécution de la commande
       <a class="link" href="sql-checkpoint.html" title="CHECKPOINT"><code class="command">CHECKPOINT</code></a>.
      </p></dd><dt id="PREDEFINED-ROLE-PG-CREATE-SUBSCRIPTION"><span class="term"><code class="varname">pg_create_subscription</code></span> <a href="#PREDEFINED-ROLE-PG-CREATE-SUBSCRIPTION" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_create_subscription</code> donne à ses membres le droit
       <code class="literal">CREATE</code> sur la base pour lancer un
       <a class="link" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><code class="command">CREATE SUBSCRIPTION</code></a>.
      </p></dd><dt id="PREDEFINED-ROLE-PG-DATABASE-OWNER"><span class="term"><code class="varname">pg_database_owner</code></span> <a href="#PREDEFINED-ROLE-PG-DATABASE-OWNER" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_database_owner</code> a toujours exactement un
       membre : le propriétaire actuel de la base de données. Ce droit
       ne peut pas être donné. Néanmoins, comme tout autre rôle, il peut
       posséder des objets et avoir des droits d'accès. En conséquence, une fois
       que <code class="literal">pg_database_owner</code> a des droits dans une base
       modèle, chaque propriétaire d'une base créée avec ce modèle possèdera ces
       droits. Initialement, ce rôle est propriétaire du schéma
       <code class="literal">public</code>, donc chaque propriétaire de base impose
       l'utilisation locale de ce schéma.
      </p></dd><dt id="PREDEFINED-ROLE-PG-MAINTAIN"><span class="term"><code class="varname">pg_maintain</code></span> <a href="#PREDEFINED-ROLE-PG-MAINTAIN" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_maintain</code> permet l'exécution des commandes
       <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>,
       <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>,
       <a class="link" href="sql-cluster.html" title="CLUSTER"><code class="command">CLUSTER</code></a>,
       <a class="link" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><code class="command">REFRESH MATERIALIZED VIEW</code></a>,
       <a class="link" href="sql-reindex.html" title="REINDEX"><code class="command">REINDEX</code></a>
       et <a class="link" href="sql-lock.html" title="LOCK"><code class="command">LOCK TABLE</code></a> sur
       toutes les relations, comme si le rôle avait le droit
       <code class="literal">MAINTAIN</code> sur ces objets.
      </p></dd><dt id="PREDEFINED-ROLE-PG-MONITOR"><span class="term"><code class="varname">pg_monitor</code><br /></span><span class="term"><code class="varname">pg_read_all_settings</code><br /></span><span class="term"><code class="varname">pg_read_all_stats</code><br /></span><span class="term"><code class="varname">pg_stat_scan_tables</code></span> <a href="#PREDEFINED-ROLE-PG-MONITOR" class="id_link">#</a></dt><dd><p>
       Ces rôles permettent à des administrateurs de configurer facilement un
       rôle dans le but de superviser le serveur de bases de données. Ils
       donnent un ensemble de droits permettant au rôle de lire différents
       paramètre de configuration, différentes statistiques, et autres
       informations systèmes normalement restreintes aux superutilisateurs.
      </p><p>
       <code class="literal">pg_monitor</code> permet la lecture de différentes vues
       systèmes de supervisions ainsi que l'exécution de fonctions de
       supervision. Ce rôle est un membre de
       <code class="literal">pg_read_all_settings</code>,
       <code class="literal">pg_read_all_stats</code> et
       <code class="literal">pg_stat_scan_tables</code>.
      </p><p>
       <code class="literal">pg_read_all_settings</code> permet la lecture des paramètres
       de configuration, même ceux normalement visibles qu'aux
       superutilisateurs.
      </p><p>
       <code class="literal">pg_read_all_stats</code> permet la lecture des vues pg_stat_*
       et l'utilisation d'extensions relatives à la supervision, même celles
       normalement visibles que par les superutilisateurs.
      </p><p>
       <code class="literal">pg_stat_scan_tables</code> permet l'exécution de fonctions
       de supervision qui pourraient prendre des verrous de niveau
       <code class="literal">ACCESS SHARE</code> sur les tables,
       potentiellement sur un temps long (c'est-à-dire
       <code class="function">pgrowlocks(text)</code>
       dans l'extension <a class="xref" href="pgrowlocks.html" title="F.31. pgrowlocks -- afficher des informations sur le verrouillage d'une table">pgrowlocks</a>).
      </p></dd><dt id="PREDEFINED-ROLE-PG-READ-ALL-DATA"><span class="term"><code class="varname">pg_read_all_data</code><br /></span><span class="term"><code class="varname">pg_write_all_data</code></span> <a href="#PREDEFINED-ROLE-PG-READ-ALL-DATA" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_read_all_data</code> autorise la lecture de toutes les
       données (tables, vues et séquences) comme si le rôle avait le droit
       <code class="command">SELECT</code> sur ces objets et le droit
       <code class="literal">USAGE</code> sur tous les schémas. Ce rôle ne peut pas
       contourner les politiques de sécurité au niveau ligne (RLS). Si RLS
       est utilisé, un administrateur pourrait vouloir configurer
       <code class="literal">BYPASSRLS</code> pour les rôles membres du rôle
       <code class="literal">pg_read_all_data</code>.
      </p><p>
       <code class="literal">pg_read_all_data</code> autorise la lecture de toutes les
       données (tables, vues et séquences) comme si le rôle avait les droits
       <code class="command">INSERT</code>, <code class="command">UPDATE</code> et
       <code class="command">DELETE</code> sur ces objets et le droit
       <code class="literal">USAGE</code> sur tous les schémas. Ce rôle ne peut pas
       contourner les politiques de sécurité au niveau ligne (RLS). Si RLS est
       utilisé, un administrateur pourrait vouloir configurer
       <code class="literal">BYPASSRLS</code> pour les rôles membres du rôle
       <code class="literal">pg_read_all_data</code>.
      </p></dd><dt id="PREDEFINED-ROLE-PG-READ-SERVER-FILES"><span class="term"><code class="varname">pg_read_server_files</code><br /></span><span class="term"><code class="varname">pg_write_server_files</code><br /></span><span class="term"><code class="varname">pg_execute_server_program</code></span> <a href="#PREDEFINED-ROLE-PG-READ-SERVER-FILES" class="id_link">#</a></dt><dd><p>
       Ces rôles ont pour but de permettre à des administrateurs d'avoir des
       rôles de confiance, non superutilisateurs, pouvant accéder à des
       fichiers et lancer des programmes sur le serveur de bases de données
       en tant que l'utilisateur qui exécute les processus serveurs. Ils
       contournent toutes les vérifications de droits au niveau base lors de
       l'accès aux fichiers et peuvent être utiliser pour obtenir un accès
       superutilisater. De ce fait, une attention doit être portée aux personnes
       à qui ces droits sont donnés.
      </p><p>
       <code class="literal">pg_read_server_files</code> permet de lire des fichiers
       dans tout répertoire auquel le serveur de bases de données a accès en
       utilisant <code class="command">COPY</code> et d'autres fonctions d'accès aux
       fichiers.
      </p><p>
       <code class="literal">pg_write_server_files</code> permet d'écrire dans des
       fichiers dans tout répertoire auquel le serveur a accès en utilisant
       <code class="command">COPY</code> et d'autres fonctions d'accès aux fichiers.
      </p><p>
       <code class="literal">pg_execute_server_program</code> permet d'exécuter des
       programmes sur le serveur en tant que l'utilisateur qui exécute le
       serveur, en utilisant <code class="command">COPY</code> et d'autres fonctions qui
       permettent l'exécution de programmes sur le serveur.
      </p></dd><dt id="PREDEFINED-ROLE-PG-SIGNAL-AUTOVACUUM-WORKER"><span class="term"><code class="varname">pg_signal_autovacuum_worker</code></span> <a href="#PREDEFINED-ROLE-PG-SIGNAL-AUTOVACUUM-WORKER" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_signal_autovacuum_worker</code> permet de signaler des
       workers d'autovacuum pour annuler le nettoyage par VACUUM de la table
       ou pour terminer sa session. Voir
       <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL" title="9.28.2. Fonctions d'envoi de signaux">Section 9.28.2</a>.
      </p></dd><dt id="PREDEFINED-ROLE-PG-SIGNAL-BACKEND"><span class="term"><code class="varname">pg_signal_backend</code></span> <a href="#PREDEFINED-ROLE-PG-SIGNAL-BACKEND" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_signal_backend</code> permet de signaler un autre
       processus serveur pour annuler une requête ou terminer sa session.
       Notez que ce rôle n'a pas le droit de signaler des processus où un
       superutilisateur est connecté. Voir
       <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL" title="9.28.2. Fonctions d'envoi de signaux">Section 9.28.2</a>.
      </p></dd><dt id="PREDEFINED-ROLE-PG-USE-RESERVED-CONNECTIONS"><span class="term"><code class="varname">pg_use_reserved_connections</code></span> <a href="#PREDEFINED-ROLE-PG-USE-RESERVED-CONNECTIONS" class="id_link">#</a></dt><dd><p>
       <code class="literal">pg_use_reserved_connections</code> autorise l'utilisation de
       slots de connexion réservés via <a class="xref" href="runtime-config-connection.html#GUC-RESERVED-CONNECTIONS">reserved_connections</a>.
      </p></dd></dl></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="role-removal.html" title="21.4. Supprimer des rôles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.4. Supprimer des rôles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/predefined-roles.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="perm-functions.html" title="21.6. Sécurité des fonctions">21.6. Sécurité des fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/predefined-roles.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/user-manag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
