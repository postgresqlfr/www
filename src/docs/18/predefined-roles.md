---
title: "21.5. Rôles prédéfinis"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Rôles prédéfinis</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/predefined-roles.html">17</a> / <a href="../16/predefined-roles.html">16</a> / <a href="../15/predefined-roles.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="role-removal.html" title="21.4. Supprimer des rôles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="perm-functions.html" title="21.6. Sécurité des fonctions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.4. Supprimer des rôles </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.6. Sécurité des fonctions</td></tr></table></div></div>

## 21\.5\. Rôles prédéfinis { id="PREDEFINED-ROLES" }

<div class="pgContent"><a id="id-1.6.8.9.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> fournit un ensemble de rôles prédéfinis
   qui permettent d'accéder à certaines fonctionnalités et informations
   privilégiées, couramment nécessaires. Les administrateurs (y compris les
   rôles qui ont le privilège <code class="literal">CREATEROLE</code>) peuvent
   octroyer (<code class="command">GRANT</code>) ces rôles aux utilisateurs et/ou à
   d'autres rôles dans leur environnement, fournissant à ces utilisateurs un
   accès aux fonctionnalités et informations spécifiées. Par exemple :

</p><pre class="programlisting">
GRANT pg_signal_backend TO admin_user;
</pre><p>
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
  </p></div>
