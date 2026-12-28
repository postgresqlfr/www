---
title: "9.28. Fonctions d'administration système"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions d'administration système</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/functions-admin.html">17</a> / <a href="../16/functions-admin.html">16</a> / <a href="../15/functions-admin.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-info.html" title="9.27. Fonctions et opérateurs d&#x27;information sur le système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.27. Fonctions et opérateurs d&#x27;information sur le système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-admin.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-trigger.html" title="9.29. Fonctions trigger">9.29. Fonctions trigger <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.28\. Fonctions d'administration système { id="FUNCTIONS-ADMIN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADMIN-SET">9.28.1. Fonctions de configuration</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL">9.28.2. Fonctions d'envoi de signaux</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADMIN-BACKUP">9.28.3. Fonctions de contrôle de la sauvegarde</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-RECOVERY-CONTROL">9.28.4. Fonctions de contrôle de la restauration</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION">9.28.5. Fonctions de synchronisation d'image</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-REPLICATION">9.28.6. Fonctions de gestion de la réplication</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADMIN-DBOBJECT">9.28.7. Fonctions de gestion des objets de la base</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADMIN-INDEX">9.28.8. Fonctions de maintenance des index</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADMIN-GENFILE">9.28.9. Fonctions génériques d'accès aux fichiers</a></span></dt><dt><span class="sect2"><a href="functions-admin.html#FUNCTIONS-ADVISORY-LOCKS">9.28.10. Fonctions sur les verrous consultatifs</a></span></dt></dl></div><p>
Les fonctions décrites dans cette section sont utilisées pour contrôler
et superviser une installation <span class="productname">PostgreSQL</span>.
</p></div>

### 9\.28\.1\. Fonctions de configuration { id="FUNCTIONS-ADMIN-SET" }

<div class="pgContent"><a id="id-1.5.8.34.3.2" class="indexterm"></a><a id="id-1.5.8.34.3.3" class="indexterm"></a><a id="id-1.5.8.34.3.4" class="indexterm"></a><p>
 <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SET-TABLE" title="Tableau 9.95. Fonctions de configuration">Tableau 9.95</a> liste les fonctions
 disponibles pour requêter et modifier les paramètres de
 configuration.
</p><div class="table" id="FUNCTIONS-ADMIN-SET-TABLE"><p class="title"><strong>Tableau 9.95. Fonctions de configuration</strong></p><div class="table-contents"><table class="table" summary="Fonctions de configuration" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p>
     <p>
      Exemple(s)
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.3.6.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">current_setting</code> ( <em class="parameter"><code>setting_name</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>missing_ok</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie la valeur actuelle du paramètre
      <em class="parameter"><code>setting_name</code></em>. Si ce paramètre n'existe pas,
      <code class="function">current_setting</code> renvoie une erreur sauf si
      <em class="parameter"><code>missing_ok</code></em> est renseigné et vaut
      <code class="literal">true</code> (auquel cas NULL est renvoyé). Cette fonction
      correspond à la commande <acronym class="acronym">SQL</acronym> <a class="xref" href="sql-show.html" title="SHOW"><span class="refentrytitle">SHOW</span></a>.
     </p>
     <p>
      <code class="literal">current_setting('datestyle')</code>
      → <code class="returnvalue">ISO, MDY</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.3.6.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">set_config</code> (
      <em class="parameter"><code>setting_name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>new_value</code></em> <code class="type">text</code>,
      <em class="parameter"><code>is_local</code></em> <code class="type">boolean</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Configure le paramètre <em class="parameter"><code>setting_name</code></em> à
      <em class="parameter"><code>new_value</code></em>, et renvoie cette valeur. Si
      <em class="parameter"><code>is_local</code></em> vaut <code class="literal">true</code>, la
      nouvelle valeur s'appliquera uniquement durant la transaction en cours.
      Si vous voulez que la nouvelle valeur s'applique pour le reste de la
      session courante, utilisez <code class="literal">false</code> à la place. Cette
      fonction correspond à la commande SQL <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>.
     </p>
     <p>
      <code class="function">set_config</code> accepte la valeur NULL pour
      <em class="parameter"><code>new_value</code></em>, mais comme les paramètres ne peuvent pas
      être NULL, c'est interprété comme une requête pour réinitialiser un paramètre
      à sa valeur par défaut.
     </p>
     <p>
      <code class="literal">set_config('log_statement_stats', 'off', false)</code>
      → <code class="returnvalue">off</code>
     </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### 9\.28\.2\. Fonctions d'envoi de signaux { id="FUNCTIONS-ADMIN-SIGNAL" }

<div class="pgContent"><a id="id-1.5.8.34.4.2" class="indexterm"></a><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL-TABLE" title="Tableau 9.96. Fonctions d'envoi de signaux">Tableau 9.96</a>
 envoient des signaux de contrôle aux autres processus serveur.
 L'utilisation de ces fonctions est restreinte aux superutilisateurs par
 défaut, mais un accès peut être fourni aux utilisateurs en utilisant la
 commande <code class="command">GRANT</code>, avec quelques exceptions notables.
</p><p>
 Chacune de ces fonctions renvoient <code class="literal">true</code> si le signal
 a bien été envoyé et <code class="literal">false</code> si l'envoi du signal a échoué.
</p><div class="table" id="FUNCTIONS-ADMIN-SIGNAL-TABLE"><p class="title"><strong>Tableau 9.96. Fonctions d'envoi de signaux</strong></p><div class="table-contents"><table class="table" summary="Fonctions d'envoi de signaux" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.4.5.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_cancel_backend</code> ( <em class="parameter"><code>pid</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Annule la requête en cours de la session du processus serveur dont
      l'identifiant de processus a été donné. Ceci est aussi autorisé si le
      rôle appelant est un membre de <code class="literal">pg_signal_backend</code>.
      Néanmoins, seuls les superutilisateurs peuvent annuler les processus
      des superutilisateurs.
      Comme exception, les rôles ayant le droit
      <code class="literal">pg_signal_autovacuum_worker</code> ont le droit d'annuler les
      requêtes des processus <span class="foreignphrase"><em class="foreignphrase">autovacuum worker</em></span>,
      qui sont autrement considérés comme des processus de superutilisateur.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.4.5.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">pg_log_backend_memory_contexts</code> ( <em class="parameter"><code>pid</code></em> <code class="type">integer</code> )
     → <code class="returnvalue">boolean</code>
    </p>
    <p>
     Demande le traçage des contextes mémoire du processus dont l'identifiant
     est spécifié. Cette fonction doit envoyer la demande aux processus serveur
     sauf le logger. Ces contextes mémoire seront tracés au niveau
     <code class="literal">LOG</code>. Ils apparaîtront dans les traces du serveur selon
     la configuration (voir <a class="xref" href="runtime-config-logging.html" title="19.8. Remonter et tracer les erreurs">Section 19.8</a> pour plus
     d'informations), mais ne seront pas envoyés au client, comme indiqué dans
     <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a>.  Seul un superutilisateur peut
     demander le traçage des contextes mémoire.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.4.5.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_reload_conf</code> ()
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Cause le rechargement des fichiers de configurations par tous les
      processus du serveur <span class="productname">PostgreSQL</span>. (Ceci se
      fait en envoyant un signal <span class="systemitem">SIGHUP</span> au
      processus postmaster qui, à son tour, envoie un signal
      <span class="systemitem">SIGHUP</span> à chacun de ses processus fils.)
      Vous pouvez utiliser les vues
      <a class="link" href="view-pg-file-settings.html" title="53.8. pg_file_settings"><code class="structname">pg_file_settings</code></a> et
      <a class="link" href="view-pg-hba-file-rules.html" title="53.10. pg_hba_file_rules"><code class="structname">pg_hba_file_rules</code></a>
      <a class="link" href="view-pg-ident-file-mappings.html" title="53.11. pg_ident_file_mappings"><code class="structname">pg_ident_file_mappings</code></a>
      pour vérifier d'éventuelles erreurs dans les fichiers de configuration, avant leur rechargement.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.4.5.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_rotate_logfile</code> ()
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Signale au collecteur de traces qu'il doit changer de fichier de trace
      immédiatement. Ceci fonctionne seulement quand le collecteur de trace
      natif est en cours d'exécution.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.4.5.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_terminate_backend</code> ( <em class="parameter"><code>pid</code></em> <code class="type">integer</code>, <em class="parameter"><code>timeout</code></em> <code class="type">bigint</code> <code class="literal">DEFAULT</code> <code class="literal">0</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Termine la session pour le processus serveur dont l'identifiant de
      processus a été donné. Ceci est aussi autorisé si le rôle appelant est
      un membre du rôle dont le processus est en cours d'arrêt ou si le rôle
      appelant est membre de <code class="literal">pg_signal_backend</code>.
      Néanmoins, seuls les superutilisateurs peuvent terminer les processus
      des superutilisateurs.
      Comme exception, les rôles ayant le droit
      <code class="literal">pg_signal_autovacuum_worker</code> ont le droit de stopper les
      sessions des processus <span class="foreignphrase"><em class="foreignphrase">autovacuum worker</em></span>,
      qui sont autrement considérés comme des processus de superutilisateur.
     </p>
     <p>
      Si <em class="parameter"><code>timeout</code></em> n'est pas précisé ou vaut zéro, cette
      fonction renvoie <code class="literal">true</code>, que le processus actuel
      se termine ou pas, confirmant simplement l'envoi correct du signal.
      Si <em class="parameter"><code>timeout</code></em> est précisé (en millisecondes)
      et que sa valeur est supérieure à zéro, la fonction attend que le processus
      se termine effectivement ou que le temps soit dépassé.
      Si le processus est terminé, la fonction retourne
      <code class="literal">true</code>. Si le temps est dépassé, un avertissement
      est émis et la fonction retourne <code class="literal">false</code>.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 <code class="function">pg_cancel_backend</code> et
 <code class="function">pg_terminate_backend</code> envoient des signaux
 (respectivement <span class="systemitem">SIGINT</span> et
 <span class="systemitem">SIGTERM</span>) aux processus serveurs identifiés par
 leur PID. Le PID d'un processus serveur actif est disponible dans la
 colonne <code class="structfield">pid</code> de la vue
 <code class="structname">pg_stat_activity</code> ou en listant les processus
 <code class="command">postgres</code> sur le serveur (en utilisant
 <span class="application">ps</span> sur Unix ou le <span class="application">Task
  Manager</span> sur <span class="productname">Windows</span>). Le rôle
 d'un processus serveur actif est disponible dans la colonne
 <code class="structfield">usename</code> de la vue
 <code class="structname">pg_stat_activity</code>.
</p><p>
    <code class="function">pg_log_backend_memory_contexts</code> peut être utilisée
    pour tracer les contextes mémoires de processus en arrière-plan. Par exemple :
</p><pre class="programlisting">
postgres=# SELECT pg_log_backend_memory_contexts(pg_backend_pid());
 pg_log_backend_memory_contexts
--------------------------------
 t
(1 row)
</pre><p>
Un message pour chaque contexte mémoire sera tracé. Par exemple :
</p><pre class="screen">
LOG:  logging memory contexts of PID 10377
STATEMENT:  SELECT pg_log_backend_memory_contexts(pg_backend_pid());
LOG:  level: 1; TopMemoryContext: 80800 total in 6 blocks; 14432 free (5 chunks); 66368 used
LOG:  level: 2; pgstat TabStatusArray lookup hash table: 8192 total in 1 blocks; 1408 free (0 chunks); 6784 used
LOG:  level: 2; TopTransactionContext: 8192 total in 1 blocks; 7720 free (1 chunks); 472 used
LOG:  level: 2; RowDescriptionContext: 8192 total in 1 blocks; 6880 free (0 chunks); 1312 used
LOG:  level: 2; MessageContext: 16384 total in 2 blocks; 5152 free (0 chunks); 11232 used
LOG:  level: 2; Operator class cache: 8192 total in 1 blocks; 512 free (0 chunks); 7680 used
LOG:  level: 2; smgr relation table: 16384 total in 2 blocks; 4544 free (3 chunks); 11840 used
LOG:  level: 2; TransactionAbortContext: 32768 total in 1 blocks; 32504 free (0 chunks); 264 used
...
LOG:  level: 2; ErrorContext: 8192 total in 1 blocks; 7928 free (3 chunks); 264 used
LOG:  Grand total: 1651920 bytes in 201 blocks; 622360 free (88 chunks); 1029560 used
</pre><p>
    S'il y a plus de 100 contextes fils sous le même parent, les 100 premiers
    contextes fils sont tracés, le reste des contextes étant résumé.
    Notez que des appels fréquents à cette fonction peut produire une surchage significative,
    parce qu'elle génère un grand nombre de messages dans les traces.
   </p></div>

### 9\.28\.3\. Fonctions de contrôle de la sauvegarde { id="FUNCTIONS-ADMIN-BACKUP" }

<div class="pgContent"><a id="id-1.5.8.34.5.2" class="indexterm"></a><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-BACKUP-TABLE" title="Tableau 9.97. Fonctions de contrôle de la sauvegarde">Tableau 9.97</a>
 aident à la réalisation de sauvegardes en ligne. Ces fonctions ne peuvent
 pas être exécutées lors de la restauration (sauf pour
 <code class="function">pg_backup_start</code>,
 <code class="function">pg_backup_stop</code>,
 <code class="function">pg_wal_lsn_diff</code>).
</p><p>
 Pour les détails sur l'utilisation correcte de ces fonctions, voir
 <a class="xref" href="continuous-archiving.html" title="25.3. Archivage continu et récupération d'un instantané (PITR)">Section 25.3</a>.
</p><div class="table" id="FUNCTIONS-ADMIN-BACKUP-TABLE"><p class="title"><strong>Tableau 9.97. Fonctions de contrôle de la sauvegarde</strong></p><div class="table-contents"><table class="table" summary="Fonctions de contrôle de la sauvegarde" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_create_restore_point</code> ( <em class="parameter"><code>name</code></em> <code class="type">text</code> )
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Crée un enregistrement marqueur nommé dans le journal de transactions.
      Ce marqueur peut ensuite être utilisé comme cible de restauration et
      renvoie l'emplacement correspondant dans le journal de transactions.
      Le nom donné peut être utilisé avec <a class="xref" href="runtime-config-wal.html#GUC-RECOVERY-TARGET-NAME">recovery_target_name</a> pour indiquer le point final de
      restauration. Évitez de créer plusieurs points de restauration de même
      nom car la restauration s'arrêtera au premier marqueur rencontré dont
      le nom correspond à la cible de restauration.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_current_wal_flush_lsn</code> ()
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie l'emplacement actuel de vidage du journal de transaction
      (voir les notes ci-dessous).
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_current_wal_insert_lsn</code> ()
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie l'emplacement actuel d'insertion du journal de transaction
      (voir les notes ci-dessous).
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_current_wal_lsn</code> ()
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie l'emplacement actuel d'écriture du journal de transaction
      (voir les notes ci-dessous).
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_backup_start</code> (
      <em class="parameter"><code>label</code></em> <code class="type">text</code>
      [<span class="optional">, <em class="parameter"><code>fast</code></em> <code class="type">boolean</code>
      </span>] )
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Prépare le serveur à commencer une sauvegarde en ligne. Le seul
      paramètre requis est un label arbitraire défini par l'utilisateur.
      (Typiquement, ce serait nom sous lequel le fichier de sauvegarde sera
      stocké.) Si le deuxième paramètre optionnel est donné à
      <code class="literal">true</code>, il demande l'exécution aussi rapide que
      possible de <code class="function">pg_backup_start</code>. Ceci force un
      checkpoint immédiat ce qui va cause un pic dans les opérations
      disques, ralentissant les requêtes en cours d'exécution.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.6.1.1.1" class="indexterm"></a>
      <code class="function">pg_backup_stop</code> (
      [<span class="optional"><em class="parameter"><code>wait_for_archive</code></em> <code class="type">boolean</code>
      </span>] )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code>,
      <em class="parameter"><code>labelfile</code></em> <code class="type">text</code>,
      <em class="parameter"><code>spcmapfile</code></em> <code class="type">text</code> )
     </p>
     <p>
      Termine l'exécution d'une sauvegarde en ligne. Le contenu désiré du
      fichier de label et du fichier de correspondance des tablespaces est
      renvoyé comme résultat de la fonction, et doit être écrit dans des
      fichiers dans l'aire de sauvegarde. Ces fichiers ne doivent pas être
      écrits dans le répertoire actuel des données (le faire pour causer l'échec
      de redémarrage de PostgreSQL dans le cas d'un crash).
     </p>
     <p>
      Il existe un paramètre optionnel de type
      <code class="type">boolean</code>. À false, la fonction se terminera immédiatement
      après la fin de sauvegarde, sans attendre l'archivage des journaux de
      transactions. Ce comportement est seulement utile pour les logiciels
      de sauvegarde qui surveillent indépendamment l'archivage des journaux
      de transactions. Sinon, les journaux requis pour rendre la sauvegarde
      cohérente pourraient manquer et rendre la sauvegarde inutilisable. Par
      défaut ou quand ce paramètre vaut true,
      <code class="function">pg_backup_stop</code> attendra l'archivage des journaux
      de transactions si l'archivage est activé. (Sur un serveur secondaire,
      cela signifie qu'elle attendra que si <code class="varname">archive_mode</code>
      est configuré à <code class="literal">always</code>. Si l'activité en écriture
      est faible sur le serveur primaire, il pourrait être utile d'exécuter
      un <code class="function">pg_switch_wal</code> sur le serveur primaire pour
      forcer un changement de journal.)
     </p>
     <p>
      Lors d'une exécution sur un serveur primaire, cette option crée aussi
      un fichier d'historique de sauvegarde dans la zone d'archivage des
      journaux de transactions. Le fichier d'historique inclut un label
      donné par <code class="function">pg_backup_start</code>, les emplacements de
      début et de fin de la sauvegarde, et les dates et heures de début et
      de fin de la sauvegarde. Après l'enregistrement de l'emplacement de
      fin, le point d'insertion actuel dans les journaux de transactions est
      automatiquement avancé au prochain journal, pour que le journal de fin
      de sauvegarde soit immédiatement archivé pour terminer la sauvegarde.
     </p>
     <p>
      Le résultat de la fonction est un simple enregistrement. La colonne
      <em class="parameter"><code>lsn</code></em> détient l'emplacement de la fin de la
      sauvegarde dans les journaux de transactions (qui peut de nouveau être
      ignoré). La deuxième colonne renvoie le contenu du fichier de label, et la
      troisième colonne le contenu du fichier de correspondance des tablespaces.
      Elles doivent être enregistrées comme faisant partie de la sauvegarde et
      sont requises pour le traitement de la restauration.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.7.1.1.1" class="indexterm"></a>
      <code class="function">pg_switch_wal</code> ()
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Force le serveur à utiliser un nouveau journal de transactions, ce qui
      permet au journal actuel d'être archivé (en supposant que vous
      utilisez l'archivage continu). Le résultat est l'emplacement de fin du
      journal plus 1 dans le journal tout juste terminé. S'il n'y a pas eu
      d'activité d'écriture depuis le dernier changement de journal,
      <code class="function">pg_switch_wal</code> ne fait rien et renvoie
      l'emplacement de début du journal actuellement utilisé.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">pg_walfile_name</code> ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Convertit un emplacement d'un journal de transaction par le nom du fichier
      du journal de transaction détenant cet emplacement.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">pg_walfile_name_offset</code> ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>file_name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>file_offset</code></em> <code class="type">integer</code> )
     </p>
     <p>
      Convertit un emplacement d'un journal de transaction par le nom du fichier
      du journal de transaction détenant cet emplacement et le décalage en octets
      pour aller sur cet emplacement.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.5.5.2.2.10.1.1.1" class="indexterm"></a>
     <code class="function">pg_split_walfile_name</code> ( <em class="parameter"><code>file_name</code></em> <code class="type">text</code> )
     → <code class="returnvalue">record</code>
     ( <em class="parameter"><code>segment_number</code></em> <code class="type">numeric</code>,
     <em class="parameter"><code>timeline_id</code></em> <code class="type">bigint</code> )
    </p>
    <p>
     Extrait le numéro de séquence et l'identifiant de timeline à partir du nom
     d'un fichier WAL.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.5.5.2.2.11.1.1.1" class="indexterm"></a>
      <code class="function">pg_wal_lsn_diff</code> ( <em class="parameter"><code>lsn1</code></em> <code class="type">pg_lsn</code>, <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn2</code> )
      → <code class="returnvalue">numeric</code>
     </p>
     <p>
      Calcule la différence en octets (<em class="parameter"><code>lsn1</code></em> -
      <em class="parameter"><code>lsn2</code></em>) entre deux emplacements dans les journaux
      de transactions. Cette fonction peut être utilisée avec
      <code class="structname">pg_stat_replication</code> ou certaines des fonctions
      listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-BACKUP-TABLE" title="Tableau 9.97. Fonctions de contrôle de la sauvegarde">Tableau 9.97</a> pour obtenir
      le retard de réplication.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 <code class="function">pg_current_wal_lsn</code> affiche l'emplacement actuel
 d'écriture dans le journal de transaction en cours, dans le même format
 que celui utilisé par les fonctions ci-dessus. De même,
 <code class="function">pg_current_wal_insert_lsn</code> affiche l'emplacement
 d'insertion actuel et <code class="function">pg_current_wal_flush_lsn</code>
 affiche l'emplacement de vidage actuel. L'emplacement d'insertion est la
 fin <span class="quote">« <span class="quote">logiqie</span> »</span> du journal de transaction à n'importe quel
 moment, alors que l'emplacement d'écriture est la fin de ce qui a été
 réellement écrit à partir des caches internes du serveur, et l'emplacement
 de vidage est le dernier emplacement connu pour avoir été réellement écrit
 sur disque. L'emplacement d'écriture est la fin de ce qui doit être
 examiné en dehors du serveur et est habituellement ce que vous voulez si
 vous êtes intéressé par l'archivage des journaux partiellement complets.
 Les emplacements d'insertion et de vidage sont rendus disponibles
 principalement dans un but de débogage. Ce sont des opérations de lecture
 seule et ne nécessite pas l'attribut superutilisateur.
</p><p>
 Vous pouvez utiliser <code class="function">pg_walfile_name_offset</code> pour
 extrait le nom du fichier et le décalage en octet du journal de
 transaction correspondant à partir d'une valeur <code class="type">pg_lsn</code>. Par
 exemple :
 </p><pre class="programlisting">
postgres=# SELECT * FROM pg_walfile_name_offset((pg_backup_stop()).lsn);
        file_name         | file_offset
--------------------------+-------------
 00000001000000000000000D |     4039624
(1 row)
 </pre><p>
 De la même façon, <code class="function">pg_walfile_name</code> extrait juste le
 nom du fichier du journal de transactions.
</p><p>
    <code class="function">pg_split_walfile_name</code> est utile pour calculer le
    <acronym class="acronym">LSN</acronym> à partir d'un déclage de fichier et du nom d'un
    journal de transactions. Par exemple :
</p><pre class="programlisting">
postgres=# \set file_name '000000010000000100C000AB'
postgres=# \set offset 256
postgres=# SELECT '0/0'::pg_lsn + pd.segment_number * ps.setting::int + :offset AS lsn
  FROM pg_split_walfile_name(:'file_name') pd,
       pg_show_all_settings() ps
  WHERE ps.name = 'wal_segment_size';
      lsn
---------------
 C001/AB000100
(1 row)
</pre><p>
   </p></div>

### 9\.28\.4\. Fonctions de contrôle de la restauration { id="FUNCTIONS-RECOVERY-CONTROL" }

<div class="pgContent"><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-RECOVERY-INFO-TABLE" title="Tableau 9.98. Fonctions d'information sur la restauration">Tableau 9.98</a>
 fournissent des informations sur le statut actuel d'un serveur secondaire.
 Ces fonctions peuvent être exécutées pendant une restauration et pendant
 une exécution normale.
</p><div class="table" id="FUNCTIONS-RECOVERY-INFO-TABLE"><p class="title"><strong>Tableau 9.98. Fonctions d'information sur la restauration</strong></p><div class="table-contents"><table class="table" summary="Fonctions d'information sur la restauration" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.3.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_is_in_recovery</code> ()
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Renvoie true si la restauration est toujours en cours.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.3.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_last_wal_receive_lsn</code> ()
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie le dernier emplacement des journaux de transactions, reçu et
      synchronisé sur disque par la réplication en flux. Tant que la
      réplication en flux est en cours, ceci augmentera de façon monotique.
      Si la restauration s'est terminée, alors cela restera statique à
      l'emplacement du dernier enregistrement reçu et synchronisé sur disque
      lors de la restauration. Si la réplication en flux est désactivée ou
      qu'elle n'a pas commencé, la fonction renvoie <code class="literal">NULL</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.3.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_last_wal_replay_lsn</code> ()
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie le dernier emplacement des journaux de transactions, rejoué
      lors de la restauration. Si la restauration est toujours en cours,
      ceci augmentera de façon monotique. Si la restauration s'est terminée,
      alors cela restera statique à l'emplacement du dernier enregistrement
      appliqué lors de la restauration. Quand le serveur a été démarré
      normalement sans restauration, la fonction renvoie
      <code class="literal">NULL</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.3.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_last_xact_replay_timestamp</code> ()
      → <code class="returnvalue">timestamp with time zone</code>
     </p>
     <p>
      Renvoie l'horodatage de la dernière transaction rejouée pendant la
      restauration. C'est le moment où l'enregistrement de validation ou
      d'annulation a été généré sur le serveur promaire. Si aucune
      transaction n'a été rejouée pendant la restauration, la fonction
      renvoie <code class="literal">NULL</code>. Sinon, si la restauration est
      toujours en cours, ceci augmentera de façon monotonique. Si la
      restauration s'est terminée, alors cela restera statique à partir du
      moment de la dernière transaction appliquée à la restauration. Quand
      le serveur est démarré normalement sans restauration, la fonction
      renvoie <code class="literal">NULL</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.6.3.2.2.5.1.1.1" class="indexterm"></a>
     <code class="function">pg_get_wal_resource_managers</code> ()
     → <code class="returnvalue">setof record</code>
     ( <em class="parameter"><code>rm_id</code></em> <code class="type">integer</code>,
     <em class="parameter"><code>rm_name</code></em> <code class="type">text</code>,
     <em class="parameter"><code>rm_builtin</code></em> <code class="type">boolean</code> )
    </p>
    <p>
     Renvoie les gestionnaires de ressource WAL actuellement chargés dans le
     système. La colonne <em class="parameter"><code>rm_builtin</code></em> indique s'il s'agit
     d'un gestionnaire de ressources interne ou d'un gestionnaire de ressources
     personnalisé chargé par une extension.
    </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-RECOVERY-CONTROL-TABLE" title="Tableau 9.99. Fonctions de contrôle de la restauration">Tableau 9.99</a> contrôlent la progression de
 la restauration. Ces fonctions peuvent seulement être exécutées lors d'une
 restauration.
</p><div class="table" id="FUNCTIONS-RECOVERY-CONTROL-TABLE"><p class="title"><strong>Tableau 9.99. Fonctions de contrôle de la restauration</strong></p><div class="table-contents"><table class="table" summary="Fonctions de contrôle de la restauration" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.5.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_is_wal_replay_paused</code> ()
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Renvoie true si la pause de la restauration est demandée.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.5.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_get_wal_replay_pause_state</code> ()
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie l'état de la pause de restauration. Les valeurs retournées
      sont <code class="literal">not paused</code> si aucune pause n'est requise,
      <code class="literal">pause requested</code> si une pause est requise,
      mais que la restauration n'est pas en pause, et <code class="literal">paused</code>
      si la restauration est effectivement en pause.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.5.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_promote</code> ( <em class="parameter"><code>wait</code></em> <code class="type">boolean</code> <code class="literal">DEFAULT</code> <code class="literal">true</code>, <em class="parameter"><code>wait_seconds</code></em> <code class="type">integer</code> <code class="literal">DEFAULT</code> <code class="literal">60</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Promeut un serveur secondaire au statut primaire. Avec
      <em class="parameter"><code>wait</code></em> configuré à <code class="literal">true</code> (la
      valeur par défaut), la fonction attend jusqu'à ce que la promotion
      soit terminée ou jusqu'à ce que <em class="parameter"><code>wait_seconds</code></em> se
      soient écoulées, et renvoie <code class="literal">true</code> si la promotion a
      réussi. Elle renvoie <code class="literal">false</code> dans les autres cas. Si
      <em class="parameter"><code>wait</code></em> est configuré à <code class="literal">false</code>,
      la fonction renvoie <code class="literal">true</code> immédiatement après avoir
      envoyé le signal <code class="literal">SIGUSR1</code> au postmaster pour
      déclencher sa promotion.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.5.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_wal_replay_pause</code> ()
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Demande la mise en pause de la restauration. Une demande ne signifie pas
      que la restauration va effectivement s'arrêter. Si vous voulez vérifier
      que la restauration s'est effectivement arrêtée, vous devez vérifier
      l'état de la pause de restauration retournée par
      <code class="function">pg_get_wal_replay_pause_state()</code>. Notez que
      <code class="function">pg_is_wal_replay_paused()</code> retourne si oui ou non une
      demande est faite. Pendant que la restauration est en pause, plus aucune
      modification ne peut être faite sur la base de données.  Si aucun hot
      standby n'est actif, toutes les requêtes verront le même instantané
      consistant de la base de données, et plus aucun conflit de requête ne sera
      généré jusqu'à ce que la restauration redémarre.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs, mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.6.5.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_wal_replay_resume</code> ()
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Relance la restauration si elle était en pause.
     </p>
     <p>
      Cette fonction est par défaut restreinte aux superutilisateurs mais
      les autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      exécuter cette fonction.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 <code class="function">pg_wal_replay_pause</code> et
 <code class="function">pg_wal_replay_resume</code> ne peuvent pas être exécutés
 quand une promotion est en cours. Si une promotion est déclenchée alors
 que la restauration est en pause, l'état de pause se termine et la
 promotion continue.
</p><p>
 Si la réplication en flux est désactivé, l'état de pause peut continuer
 indéfiniment sans problème. Si la réplication en flux est en cours, alors
 les enregistrements des journaux de transactions continuent à être rçus,
 ce qui finira par remplir l'espace disque disponible, suivant la durée de
 la pause, le taux de génération des journaux de transactions et l'espace
 disque disponible.
</p></div>

### 9\.28\.5\. Fonctions de synchronisation d'image { id="FUNCTIONS-SNAPSHOT-SYNCHRONIZATION" }

<div class="pgContent"><p>
 <span class="productname">PostgreSQL</span> permet aux sessions des bases de
 données de synchroniser leur image de base. Une image de base (ou
 <em class="firstterm">snapshot</em>) détermine les données visibles pour la
 transaction utilisant l'image. Les images synchronisées sont nécessaires
 quand deux sessions ou plus ont besoin de voir un contenu identique de la
 base de données. Si deux sessions démarrent leur transaction
 indépendamment, il existe toujours une possibilité qu'une autre
 transaction valid entre l'exécution des deux commandes <code class="command">START
  TRANSACTION</code>, de telle façon qu'une session voit l'effet de cette
 transaction alors que l'autre ne la voit pas.
</p><p>
 Pour résoudre ce problème, <span class="productname">PostgreSQL</span> autorise
 une transaction à <em class="firstterm">exporter</em> l'image qu'elle utilise.
 Tant que la transaction exportée reste ouverte, les autres transactions
 peuvent <em class="firstterm">importer</em> son image et, de ce fait, garantir
 qu'elles partagent exactement la même vue de la base que la première
 transaction. Mais notez que tout changement effectué par une de ces
 transactions reste invisible aux autres transactions, comme d'habitude
 pour les modifications réalisées par des transactions non validées. Donc
 les transactions sont synchronisées suivant les données pré-existantes,
 mais agissent normalement pour les modifications qu'elles réalisent.
</p><p>
 Les images sont exportées avec la fonction
 <code class="function">pg_export_snapshot</code>, affichée dans <a class="xref" href="functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION-TABLE" title="Tableau 9.100. Fonctions de synchronisation d'image">Tableau 9.100</a>, et importées avec la
 commande <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>.
</p><div class="table" id="FUNCTIONS-SNAPSHOT-SYNCHRONIZATION-TABLE"><p class="title"><strong>Tableau 9.100. Fonctions de synchronisation d'image</strong></p><div class="table-contents"><table class="table" summary="Fonctions de synchronisation d'image" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.7.5.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_export_snapshot</code> ()
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Sauvegarde l'image actuelle de la transaction et renvoie une donnée de
      type <code class="type">text</code> identifiant l'image. Cette chaîne doit être
      fournie (en dehors de la base) aux clients qui veulent importer
      l'image. L'image est disponible à l'import seulement jusqu'à la fin de
      la transaction qui l'a exporté.
     </p>
     <p>
      Une transaction peut exporter plus d'une image, si nécessaire. Notez
      que faire cela n'est utile que pour les transactions en niveau
      <code class="literal">READ COMMITTED</code> car, dans les niveaux d'isolation
      <code class="literal">REPEATABLE READ</code> et supérieurs, les transactions
      utilisent la même image tout au long de leur vie. Une fois qu'une
      transaction a export une image, elle ne peut pas être préparée avec
      <a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.7.5.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">pg_log_standby_snapshot</code> ()
     → <code class="returnvalue">pg_lsn</code>
    </p>
    <p>
     Prend une image des transactions en cours et les écrit dans les WAL,
     sans attendre que le bgwriter ou le checkpointer le fassent. C'est utile
     pour le décodage logique sur un standby, car la création d'un slot logique
     doit attendre qu'un tel enregistrement soit rejoué sur le secondaire.
    </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### 9\.28\.6\. Fonctions de gestion de la réplication { id="FUNCTIONS-REPLICATION" }

<div class="pgContent"><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-REPLICATION-TABLE" title="Tableau 9.101. Fonctions de gestion de la réplication">Tableau 9.101</a>
 sont pour le contrôle et l'interaction avec les fonctionnalités de
 réplication. Voir <a class="xref" href="warm-standby.html#STREAMING-REPLICATION" title="26.2.5. Réplication en flux">Section 26.2.5</a>, <a class="xref" href="warm-standby.html#STREAMING-REPLICATION-SLOTS" title="26.2.6. Slots de réplication">Section 26.2.6</a> et <a class="xref" href="replication-origins.html" title="Chapitre 48. Tracer la progression de la réplication">Chapitre 48</a> pour des informations sur les
 fonctionnalités sous-jacentes. L'utilisation de fonctions pour l'origine
 de réplication est seulement autorisée aux superutilisateurs par défaut,
 mais peut être autorisée aux autres utilisateurs en utilisant la commande
 <code class="literal">GRANT</code>. L'utilisation des fonctions pour les slots de
 réplication est restreinte aux superutilisateurs et aux utilisateurs ayant
 l'attribut <code class="literal">REPLICATION</code>.
</p><p>
 La plupart de ces fonctions ont des commandes équivalentes dans le
 protocole de réplication ; voir <a class="xref" href="protocol-replication.html" title="54.4. Protocole de réplication en flux">Section 54.4</a>.
</p><p>
 Les fonctions décrites dans
 <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-BACKUP" title="9.28.3. Fonctions de contrôle de la sauvegarde">Section 9.28.3</a>,
 <a class="xref" href="functions-admin.html#FUNCTIONS-RECOVERY-CONTROL" title="9.28.4. Fonctions de contrôle de la restauration">Section 9.28.4</a> et
 <a class="xref" href="functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION" title="9.28.5. Fonctions de synchronisation d'image">Section 9.28.5</a>
 sont aussi adéquates pour la réplication.
</p><div class="table" id="FUNCTIONS-REPLICATION-TABLE"><p class="title"><strong>Tableau 9.101. Fonctions de gestion de la réplication</strong></p><div class="table-contents"><table class="table" summary="Fonctions de gestion de la réplication" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_create_physical_replication_slot</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code> [<span class="optional">, <em class="parameter"><code>immediately_reserve</code></em> <code class="type">boolean</code>, <em class="parameter"><code>temporary</code></em> <code class="type">boolean</code>, <em class="parameter"><code>twophase</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>,
      <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
     </p>
     <p>
      Crée un nouveau slot de réplication physique nommé
      <em class="parameter"><code>slot_name</code></em>. Le deuxième paramètre, optionnel,
      indique, quand il vaut <code class="literal">true</code>, que le
      <acronym class="acronym">LSN</acronym> pour ce slot de réplication doit être réservé
      immédiatement. Dans le cas contraire, le <acronym class="acronym">LSN</acronym> est
      réservé lors de la première connexion à partir d'un client de
      réplication de flux. Les changements en flux d'un slot de réplication
      sont seulement possible avec le protocole de réplication de flux
       --  voir <a class="xref" href="protocol-replication.html" title="54.4. Protocole de réplication en flux">Section 54.4</a>. Le troisième
      argument, optionnel, nommé <em class="parameter"><code>temporary</code></em>, indique,
      quand il vaut true, que le slot ne doit pas être enregistré de façon
      permanente sur disque et qu'il a seulement pour but d'être utilisé
      dans la session en cours. Les slots temporaires sont aussi supprimés
      dès qu'une erreur survient. Le quatrième paramètre optionnel,
      <em class="parameter"><code>twophase</code></em>, quand il vaut true, indique
      que le décodage des transactions préparées est autorisé pour ce
      slot. Cette fonction correspond à la commande
      <code class="literal">CREATE_REPLICATION_SLOT ... PHYSICAL</code> du protocole
      de réplication.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_drop_replication_slot</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Supprime le slot de réplication physique ou logique nommé
      <em class="parameter"><code>slot_name</code></em>. Elle est identique à la commande
      <code class="literal">DROP_REPLICATION_SLOT</code> du protocole de réplication.
     </p></td></tr><tr><td id="PG-CREATE-LOGICAL-REPLICATION-SLOT" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_create_logical_replication_slot</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>plugin</code></em> <code class="type">name</code> [<span class="optional">, <em class="parameter"><code>temporary</code></em> <code class="type">boolean</code>, <em class="parameter"><code>twophase</code></em> <code class="type">boolean</code>, <em class="parameter"><code>failover</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>,
      <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
     </p>
     <p>
      Crée un nouveau slot de réplication logique (décodage) nommé
      <em class="parameter"><code>slot_name</code></em> en utilisant le plugin de sortie
      <em class="parameter"><code>plugin</code></em>. Le troisième paramètre, optionnel, nommé
      <em class="parameter"><code>temporary</code></em> indique, quand il vaut true, que le
      slot ne devrait pas être stockée de façon permanente sur disque et a
      seulement pour but d'être utilisé par la session en cours. Les slots
      temporaires sont aussi supprimés en cas d'erreur. Le cinquième
      paramètre optionnel, <em class="parameter"><code>failover</code></em>, lorsqu'il vaut
      true, spécifie que cet emplacement est activé pour être synchronisé
      avec les serveurs de secours afin que la réplication logique puisse
      reprendre après un basculement. Un appel à cette fonction a le même
      effet que la commande <code class="literal">CREATE_REPLICATION_SLOT ...
      LOGICAL</code> du protocole de réplication.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_copy_physical_replication_slot</code> ( <em class="parameter"><code>src_slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>dst_slot_name</code></em> <code class="type">name</code> [<span class="optional">, <em class="parameter"><code>temporary</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>,
      <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
     </p>
     <p>
      Copie un slot de réplication physique existant, nommé
      <em class="parameter"><code>src_slot_name</code></em>, en un slot de réplication
      physique nommé <em class="parameter"><code>dst_slot_name</code></em>. Le slot physique
      copié commencera à réserver les journaux de transactions à partir du
      même <acronym class="acronym">LSN</acronym> que celui du slot copié. Le paramètre
      <em class="parameter"><code>temporary</code></em> est en option. Si
      <em class="parameter"><code>temporary</code></em> est omis, la valeur du slot source
      est utilisée. La copie d'un slot invalide n'est pas autorisée.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_copy_logical_replication_slot</code> ( <em class="parameter"><code>src_slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>dst_slot_name</code></em> <code class="type">name</code> [<span class="optional">, <em class="parameter"><code>temporary</code></em> <code class="type">boolean</code> [<span class="optional">, <em class="parameter"><code>plugin</code></em> <code class="type">name</code> </span>]</span>] )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>,
      <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
     </p>
     <p>
      Copie un slot existant de réplication logique nommé named
      <em class="parameter"><code>src_slot_name</code></em> en un slot de réplication logique
      nommé <em class="parameter"><code>dst_slot_name</code></em>, en changeant en option son
      plugin de sortie et sa persistence. Le slot logique copié commence à
      partir du même <acronym class="acronym">LSN</acronym> que celui du slot logique
      source. Les paramètres <em class="parameter"><code>temporary</code></em> et
      <em class="parameter"><code>plugin</code></em> sont optionnels ; s'ils sont omis,
      leur valeur sur le slot source est utilisée. La copie d'un slot invalide
      n'est pas autorisée.
     </p></td></tr><tr><td id="PG-LOGICAL-SLOT-GET-CHANGES" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.6.1.1.1" class="indexterm"></a>
      <code class="function">pg_logical_slot_get_changes</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>upto_lsn</code></em> <code class="type">pg_lsn</code>, <em class="parameter"><code>upto_nchanges</code></em> <code class="type">integer</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>options</code></em> <code class="type">text[]</code> )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code>,
      <em class="parameter"><code>xid</code></em> <code class="type">xid</code>,
      <em class="parameter"><code>data</code></em> <code class="type">text</code> )
     </p>
     <p>
      Renvoie les changements dans le slot <em class="parameter"><code>slot_name</code></em>,
      en commençant à partir du point où les changements ont été consommés
      en dernier. Si <em class="parameter"><code>upto_lsn</code></em> et
      <em class="parameter"><code>upto_nchanges</code></em> sont NULL, le décodage logique
      continuera jusqu'à la fin des journaux de transactions. Si
      <em class="parameter"><code>upto_lsn</code></em> n'est pas NULL, le décodage incluera
      seulement les transactions dont la validation date d'avant le LSN
      indiqué. Si <em class="parameter"><code>upto_nchanges</code></em> n'est pas NULL, le
      décodage stoppera quand le nombre de lignes produites par le décodage
      dépasse la valeur indiquée. Cependant, notez que le nombre réel de
      lignes renvoyées pourrait être plus important car cette limite est
      seulement vérifiée après l'ajout des lignes produites lors du décodage
      de chaque nouvelle validation de transaction.
      Si le slot spécifié est un slot de bascule logique, la fonction ne
      renverra pas de résultat tant que tous les slots physiques spécifiés
      dans <a class="link" href="runtime-config-replication.html#GUC-SYNCHRONIZED-STANDBY-SLOTS"><code class="varname">synchronized_standby_slots</code></a>
      n'auront pas confirmé la réception du WAL
     </p></td></tr><tr><td id="PG-LOGICAL-SLOT-PEEK-CHANGES" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.7.1.1.1" class="indexterm"></a>
      <code class="function">pg_logical_slot_peek_changes</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>upto_lsn</code></em> <code class="type">pg_lsn</code>, <em class="parameter"><code>upto_nchanges</code></em> <code class="type">integer</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>options</code></em> <code class="type">text[]</code> )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code>,
      <em class="parameter"><code>xid</code></em> <code class="type">xid</code>,
      <em class="parameter"><code>data</code></em> <code class="type">text</code> )
     </p>
     <p>
      Se comporte comme la fonction
      <code class="function">pg_logical_slot_get_changes()</code>, sauf que les
      changements ne sont pas consommés ; autrement dit, ils sont de
      nouveau renvoyés lors des prochains appels.
     </p></td></tr><tr><td id="PG-LOGICAL-SLOT-GET-BINARY-CHANGES" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">pg_logical_slot_get_binary_changes</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>upto_lsn</code></em> <code class="type">pg_lsn</code>, <em class="parameter"><code>upto_nchanges</code></em> <code class="type">integer</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>options</code></em> <code class="type">text[]</code> )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code>,
      <em class="parameter"><code>xid</code></em> <code class="type">xid</code>,
      <em class="parameter"><code>data</code></em> <code class="type">bytea</code> )
     </p>
     <p>
      Se comporte comme la fonction
      <code class="function">pg_logical_slot_get_changes()</code>, sauf que les
      changements sont renvoyés comme des <code class="type">bytea</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">pg_logical_slot_peek_binary_changes</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>upto_lsn</code></em> <code class="type">pg_lsn</code>, <em class="parameter"><code>upto_nchanges</code></em> <code class="type">integer</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>options</code></em> <code class="type">text[]</code> )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code>,
      <em class="parameter"><code>xid</code></em> <code class="type">xid</code>,
      <em class="parameter"><code>data</code></em> <code class="type">bytea</code> )
     </p>
     <p>
      Se comporte comme la fonction
      <code class="function">pg_logical_slot_peek_changes()</code>, sauf que les
      modifications sont renvoyées sous la forme de <code class="type">bytea</code>.
     </p></td></tr><tr><td id="PG-REPLICATION-SLOT-ADVANCE" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.10.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_slot_advance</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>, <em class="parameter"><code>upto_lsn</code></em> <code class="type">pg_lsn</code> )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>slot_name</code></em> <code class="type">name</code>,
      <em class="parameter"><code>end_lsn</code></em> <code class="type">pg_lsn</code> )
     </p>
     <p>
      Avance la position confirmée actuelle pour le slot de réplication
      nommé <em class="parameter"><code>slot_name</code></em>. Le slot ne sera pas déplacé en
      arrière, et il ne sera pas déplacé après l'emplacement d'insertion
      actuel. Renvoie le nom du slot et la position où il a été réellement
      avancé. L'information mise à jour de position du slot est écrite dans
      le prochain checkpoint si l'avance a été possible. Dans le cas d'un
      crash, le slot pourrait retourner à une position précédente.
      Si le slot spécifié est un slot de bascule logique, la fonction ne
      renverra pas de résultat tant que tous les slots physiques spécifiés
      dans
      <a class="link" href="runtime-config-replication.html#GUC-SYNCHRONIZED-STANDBY-SLOTS"><code class="varname">synchronized_standby_slots</code></a>
      n'auront pas confirmé la réception du WAL
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-CREATE" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.11.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_create</code> ( <em class="parameter"><code>node_name</code></em> <code class="type">text</code> )
      → <code class="returnvalue">oid</code>
     </p>
     <p>
      Crée une origine de réplication avec le nom externe donné, et renvoie
      l'identifiant interne qui lui a été affecté.
      Le nom a une taille maximale de 512 octets.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-DROP" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.12.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_drop</code> ( <em class="parameter"><code>node_name</code></em> <code class="type">text</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Supprime une origine de réplication précédemment créée, incluant toute
      progression de rejeu associée.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.13.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_oid</code> ( <em class="parameter"><code>node_name</code></em> <code class="type">text</code> )
      → <code class="returnvalue">oid</code>
     </p>
     <p>
      Recherche une origine de réplication par son nom et renvoie son
      identifiant interne. Si cette origine de réplication n'existe pas,
      <code class="literal">NULL</code> est renvoyée.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-SESSION-SETUP" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.14.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_session_setup</code> ( <em class="parameter"><code>node_name</code></em> <code class="type">text</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Marque la session en cours comme rejouant à partir de l'origine
      donnée, en autorisant le traçage de la progression du rejeu. Peut
      seulement être utilisée si aucune origine n'est actuellement
      sélectionnée. Utilisez
      <code class="function">pg_replication_origin_session_reset</code> pour annuler.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.15.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_session_reset</code> ()
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Annule les effets de
      <code class="function">pg_replication_origin_session_setup()</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.16.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_session_is_setup</code> ()
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Renvoie true si une origine de réplication a été sélectionnée dans la
      session en cours.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-SESSION-PROGRESS" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.17.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_session_progress</code> ( <em class="parameter"><code>flush</code></em> <code class="type">boolean</code> )
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie l'emplacement de rejeu pour l'origine de réplication
      sélectionnée dans la session en cours. Le paramètre
      <em class="parameter"><code>flush</code></em> détermine si la transaction locale
      correspondance sera garantie d'être vidée sur disque ou pas.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-XACT-SETUP" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.18.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_xact_setup</code> ( <em class="parameter"><code>origin_lsn</code></em> <code class="type">pg_lsn</code>, <em class="parameter"><code>origin_timestamp</code></em> <code class="type">timestamp with time zone</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Marque la transaction en cours comme rejouant une transaction qui a
      été validée au <acronym class="acronym">LSN</acronym> et à l'horodatage donnés. Peut
      être appelé quand une origine de réplication a été sélectionnée en
      utilisant <code class="function">pg_replication_origin_session_setup</code>.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-XACT-RESET" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.19.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_xact_reset</code> ()
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Annule les effets de
      <code class="function">pg_replication_origin_xact_setup()</code>.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-ADVANCE" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.20.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_advance</code> ( <em class="parameter"><code>node_name</code></em> <code class="type">text</code>, <em class="parameter"><code>lsn</code></em> <code class="type">pg_lsn</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Configure la progression de la réplication pour le nœud donné à
      l'emplacement donné. Ceci est principalement utile pour configurer
      l'emplacement initial ou pour configurer un nouvel emplacement après
      des changements de configuration ou similaires. Faites attention
      qu'une mauvaise utilisation de cette fonction peut amener à des
      données répliquées de façon incohérente.
     </p></td></tr><tr><td id="PG-REPLICATION-ORIGIN-PROGRESS" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.21.1.1.1" class="indexterm"></a>
      <code class="function">pg_replication_origin_progress</code> ( <em class="parameter"><code>node_name</code></em> <code class="type">text</code>, <em class="parameter"><code>flush</code></em> <code class="type">boolean</code> )
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Renvoie l'emplacement de rejeu pour l'origine de réplication donnée.
      Le paramètre <em class="parameter"><code>flush</code></em> détermine si la transaction
      locale correspondante sera garantie d'être vidée sur disque ou pas.
     </p></td></tr><tr><td id="PG-LOGICAL-EMIT-MESSAGE" class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.8.5.2.2.22.1.1.1" class="indexterm"></a>
      <code class="function">pg_logical_emit_message</code> ( <em class="parameter"><code>transactional</code></em> <code class="type">boolean</code>, <em class="parameter"><code>prefix</code></em> <code class="type">text</code>, <em class="parameter"><code>content</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>flush</code></em> <code class="type">boolean</code> <code class="literal">DEFAULT</code> <code class="literal">false</code></span>] )
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_logical_emit_message</code> ( <em class="parameter"><code>transactional</code></em> <code class="type">boolean</code>, <em class="parameter"><code>prefix</code></em> <code class="type">text</code>, <em class="parameter"><code>content</code></em> <code class="type">bytea</code> [<span class="optional">, <em class="parameter"><code>flush</code></em> <code class="type">boolean</code> <code class="literal">DEFAULT</code> <code class="literal">false</code></span>] )
      → <code class="returnvalue">pg_lsn</code>
     </p>
     <p>
      Émet un message de décodage logique. Cela peut être utilisé pour
      passer des messages génériques aux plugins de décodage logique via les
      journaux de transactions. Le paramètre
      <em class="parameter"><code>transactional</code></em> indique si le message devrait
      faire partie de la transaction en cours ou s'il devrait être écrit
      immédiatement et décodé dès que le décodeur logique lit
      l'enregistrement. Le paramètre <em class="parameter"><code>prefix</code></em> est un
      préfixe textuel qui peut être utilisé par les plugins de décodage
      logique pour reconnaître facilement les messages qui les intéressent.
      Le paramètre <em class="parameter"><code>content</code></em> est le contenu du message,
      donné soit au format texte soit au format binaire.
      Le paramètre <em class="parameter"><code>flush</code></em> (par défaut défini
      à <code class="literal">false</code>) contrôle si le message est immédiatement
      vidé dans le WAL ou non. <em class="parameter"><code>flush</code></em> n'a aucun effet
      avec <em class="parameter"><code>transactional</code></em>, car l'enregistrement WAL du
      message est vidé en même temps que sa transaction.
     </p></td></tr><tr><td id="PG-SYNC-REPLICATION-SLOTS" class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.34.8.5.2.2.23.1.1.1" class="indexterm"></a>
        <code class="function">pg_sync_replication_slots</code> ()
        → <code class="returnvalue">void</code>
       </p>
       <p>
        Synchronise les slots de réplication logique de bascule du serveur
        primaire vers le serveur secondaire. Cette fonction ne peut être
        exécutée que sur le serveur secondaire. Les slots temporaires
        synchronisés, le cas échéant, ne peuvent pas être utilisés pour le
        décodage logique et doivent être supprimés après la promotion. Voir
        <a class="xref" href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS-SYNCHRONIZATION" title="47.2.3. Synchronisation du slot de réplication">Section 47.2.3</a>
        pour plus de détails. Notez que cette fonction cible les besoins de
        test et de débuggage, et doit être utilisée avec une grande attention.
        De plus, elle ne peut pas être exécutée si <a class="link" href="runtime-config-replication.html#GUC-SYNC-REPLICATION-SLOTS"><code class="varname">sync_replication_slots</code></a>
        est activé et si le worker de synchronisation des slots est déjà en
        cours d'exécution pour réaliser la synchronisation des slots.
       </p>
       <div class="caution"><h3 class="title">Attention</h3><p>
         Si, après avoir exécuté la fonction, <a class="link" href="runtime-config-replication.html#GUC-HOT-STANDBY-FEEDBACK">
         <code class="varname">hot_standby_feedback</code></a> est désactivé sur le
         serveur en attente ou si l'emplacement physique configuré dans <a class="link" href="runtime-config-replication.html#GUC-PRIMARY-SLOT-NAME"><code class="varname">primary_slot_name</code></a>
         est supprimé, alors il est possible que les lignes nécessaires du
         slot synchronisé soient supprimées par le processus VACUUM sur le
         serveur primaire, rendant ainsi le slot synchronisé invalide.
        </p></div>
      </td></tr></tbody></table></div></div><br class="table-break" /></div>

### 9\.28\.7\. Fonctions de gestion des objets de la base { id="FUNCTIONS-ADMIN-DBOBJECT" }

<div class="pgContent"><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-DBSIZE" title="Tableau 9.102. Fonctions de taille des objets">Tableau 9.102</a>
 calculent l'utilisation de l'espace disque des objets de la base, ou
 assistent dans la présentation ou la compréhension de ces résultats.
 Les résultats du type <code class="literal">bigint</code> correspondent à la
 taille mesurée en octets. <code class="literal">NULL</code> est renvoyé
 si un OID qui ne représente pas un objet existant est fourni à une de ces
 fonctions.
</p><div class="table" id="FUNCTIONS-ADMIN-DBSIZE"><p class="title"><strong>Tableau 9.102. Fonctions de taille des objets</strong></p><div class="table-contents"><table class="table" summary="Fonctions de taille des objets" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_column_size</code> ( <code class="type">"any"</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Affiche le nombre d'octets utilisés pour enregistrer une valeur
      individuelle. Si elle est appliquée directement à une valeur d'une
      colonne de la table, cela représente la compression effectuée.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.9.3.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">pg_column_compression</code> ( <code class="type">"any"</code> )
     → <code class="returnvalue">text</code>
    </p>
    <p>
     Montre l'algorithme de compression utilisé pour compresser une
     valeur individuelle. Retourne <code class="literal">NULL</code>
     si la valeur n'est pas compressée.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.9.3.2.2.3.1.1.1" class="indexterm"></a>
     <code class="function">pg_column_toast_chunk_id</code> ( <code class="type">"any"</code> )
     → <code class="returnvalue">oid</code>
    </p>
    <p>
     Affiche the <code class="structfield">chunk_id</code> d'une valeur
     <acronym class="acronym">TOAST</acronym> sur disque. Renvoie <code class="literal">NULL</code> si
     la valeur n'est pas un <acronym class="acronym">TOAST</acronym> ou n'est pas sur disque.
     Voir <a class="xref" href="storage-toast.html" title="66.2. TOAST">Section 66.2</a> pour plus d'informations sur
     <acronym class="acronym">TOAST</acronym>.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_database_size</code> ( <code class="type">name</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_database_size</code> ( <code class="type">oid</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule l'espace disque total utilisé par la base dont le nom ou l'OID
      est indiqué. Pour utiliser cette fonction, vous devez avoir le droit
      <code class="literal">CONNECT</code> sur la base (qui est donné par défaut) ou
      être un membre du rôle <code class="literal">pg_read_all_stats</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_indexes_size</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule l'espace disque total utilisé par les index attachés à une
      table spécifique.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.6.1.1.1" class="indexterm"></a>
      <code class="function">pg_relation_size</code> ( <em class="parameter"><code>relation</code></em> <code class="type">regclass</code> [<span class="optional">, <em class="parameter"><code>fork</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule l'espace disque utilisé par un <span class="quote">« <span class="quote">élément</span> »</span> de la
      relation indiquée. (Notez que, dans la plupart des cas, il est
      préférable d'utiliser les fonctions
      <code class="function">pg_total_relation_size</code> et
      <code class="function">pg_table_size</code>, qui additionnent les tailles de
      tous les éléments d'une relation.) Avec un argument, ceci renvoie la
      taille de l'élément principal de la relation. Le second argument
      permet de préciser l'élément à examiner :
      </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
         <code class="literal">main</code> renvoie la taille de l'élément principal de
         la relation.
        </p></li><li class="listitem"><p>
         <code class="literal">fsm</code> renvoie la taille de la carte des espaces
         libres (voir <a class="xref" href="storage-fsm.html" title="66.3. Carte des espaces libres">Section 66.3</a>) associée à cette
         relation.
        </p></li><li class="listitem"><p>
         <code class="literal">vm</code> renvoie la taille de la carte de visibilité
         (voir <a class="xref" href="storage-vm.html" title="66.4. Carte de visibilité">Section 66.4</a>) associée à cette relation.
        </p></li><li class="listitem"><p>
         <code class="literal">init</code> renvoie la taille de l'élément
         d'initialisation, si elle existe, associée à cette relation.
        </p></li></ul></div><p>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.7.1.1.1" class="indexterm"></a>
      <code class="function">pg_size_bytes</code> ( <code class="type">text</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Convertit la taille indiquée dans un format lisible par un humain
      (tel qu'il est donné par <code class="function">pg_size_pretty</code>) en un
      nombre d'octets. Les unités valides sont
      <code class="literal">bytes</code>, <code class="literal">B</code>, <code class="literal">kB</code>,
      <code class="literal">MB</code>, <code class="literal">GB</code>, <code class="literal">TB</code>
      et <code class="literal">PB</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">pg_size_pretty</code> ( <code class="type">bigint</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_size_pretty</code> ( <code class="type">numeric</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Convertit une taille indiquée en octets dans un format plus facilement
      lisible par un humain avec des unités (bytes, kB, MB, GB, TB ou PB suivant
      le cas). Notez que les unités sont des puissances de 2, plutôt que des
      puissances de 10, donc 1kB vaut 1024 octets,
      1MB vaut 1024<sup>2</sup> = 1048576 octets, et ainsi
      de suite.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">pg_table_size</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule l'espace disque utilisé par la table indiquée, en excluant les
      index (mais en incluant la table TOAST si elle existe, la carte des
      espaces libres et la carte de visibilité).
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.10.1.1.1" class="indexterm"></a>
      <code class="function">pg_tablespace_size</code> ( <code class="type">name</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_tablespace_size</code> ( <code class="type">oid</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule l'espace disque total utilisé dans le tablespace indiqué par
      son nom ou son OID. Pour utiliser cette fonction, vous devez avoir le
      droit <code class="literal">CREATE</code> sur le tablespace ou être un membre du
      rôle <code class="literal">pg_read_all_stats</code>, sauf s'il s'agit du
      tablespace par défaut de la base actuelle.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.3.2.2.11.1.1.1" class="indexterm"></a>
      <code class="function">pg_total_relation_size</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule l'espace disque utilisé par la table indiquée, en incluant
      tous les index et les données <acronym class="acronym">TOAST</acronym>. Le résultat
      est équivalent à <code class="function">pg_table_size</code>
      <code class="literal">+</code> <code class="function">pg_indexes_size</code>.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 Les fonctions ci-dessus qui opèrent sur les tables et sur les index acceptent
 un argument <code class="type">regclass</code>, qui est simplement l'OID de la table ou
 de l'index dans le catalogue système <code class="structname">pg_class</code>.
 Néanmoins, vous n'avez pas besoin de rechercher manuellement l'OID comme le
 convertisseur en entrée du type de données <code class="type">regclass</code> fera ce
 travail pour vous. Voir <a class="xref" href="datatype-oid.html" title="8.19. Types identifiant d'objet">Section 8.19</a> pour les détails.
</p><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-DBLOCATION" title="Tableau 9.103. Fonctions d'emplacement des objets de la base">Tableau 9.103</a>
 assistent à l'identification des fichiers spécifiques associés aux objets
 de la base.
</p><div class="table" id="FUNCTIONS-ADMIN-DBLOCATION"><p class="title"><strong>Tableau 9.103. Fonctions d'emplacement des objets de la base</strong></p><div class="table-contents"><table class="table" summary="Fonctions d'emplacement des objets de la base" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.6.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_relation_filenode</code> ( <em class="parameter"><code>relation</code></em> <code class="type">regclass</code> )
      → <code class="returnvalue">oid</code>
     </p>
     <p>
      Renvoie le numéro <span class="quote">« <span class="quote">filenode</span> »</span> actuellement affecté à la
      relation indiquée. Ce numéro est le composant de base du nom du
      fichier utilisé pour la relation (voir <a class="xref" href="storage-file-layout.html" title="66.1. Emplacement des fichiers de la base de données">Section 66.1</a> pour plus d'informations). Pour la
      plupart des relations, le résultat est identique à
      <code class="structname">pg_class</code>.<code class="structfield">relfilenode</code>,
      mais pour certains catalogues systèmes, le
      <code class="structfield">relfilenode</code> vaut zéro et cette fonction
      doit être utilisée pour obtenir la valeur correcte. La fonction
      renvoie NULL si on lui passe une relation qui n'a pas de stockage,
      comme une vue.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.6.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_relation_filepath</code> ( <em class="parameter"><code>relation</code></em> <code class="type">regclass</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie le chemin complet avec le nom du fichier pour cette relation
      (chemin relatif au répertoire principal des données de l'instance,
      <code class="varname">PGDATA</code>).
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.6.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_filenode_relation</code> ( <em class="parameter"><code>tablespace</code></em> <code class="type">oid</code>, <em class="parameter"><code>filenode</code></em> <code class="type">oid</code> )
      → <code class="returnvalue">regclass</code>
     </p>
     <p>
      Renvoie l'OID d'une relation d'après l'OID de son tablespace et son
      filenode. Ceci est la correspondance inverse de
      <code class="function">pg_relation_filepath</code>. Pour une relation dans le
      tablespace par défaut de la base, le tablespace peut être indiqué par
      un zéro. Renvoie <code class="literal">NULL</code> si aucune relation n'est
      associée aux valeurs données dans la base en cours ou si la relation
      est temporaire.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-COLLATION" title="Tableau 9.104. Fonctions de gestion des collations">Tableau 9.104</a> liste les fonctions utilisées
 pour gérer les collations.
</p><div class="table" id="FUNCTIONS-ADMIN-COLLATION"><p class="title"><strong>Tableau 9.104. Fonctions de gestion des collations</strong></p><div class="table-contents"><table class="table" summary="Fonctions de gestion des collations" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.8.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_collation_actual_version</code> ( <code class="type">oid</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie la version actuelle de l'objet collation tel qu'il est installé
      sur le système d'exploitation. S'il est différent de la valeur dans
      <code class="structname">pg_collation</code>.<code class="structfield">collversion</code>,
      alors les objets dépendant de la collation doivent être reconstruits. Voir
      aussi <a class="xref" href="sql-altercollation.html" title="ALTER COLLATION"><span class="refentrytitle">ALTER COLLATION</span></a>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.9.8.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">pg_database_collation_actual_version</code> ( <code class="type">oid</code> )
     → <code class="returnvalue">text</code>
    </p>
    <p>
     Renvoie la version actuelle de la collation de la base de données tel
     qu'elle est actuellement installée dans le système d'exploitation. Si c'est
     différent de la valeur dans
     <code class="structname">pg_database</code>.<code class="structfield">datcollversion</code>,
     alors les objets dépendants de la collation pourraient avoir besoin d'être
     reconstruits. Voir aussi <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a>.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.8.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_import_system_collations</code> ( <em class="parameter"><code>schema</code></em> <code class="type">regnamespace</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Ajoute des collations dans le catalogue système
      <code class="structname">pg_collation</code> basé sur toutes les locales
      trouvées dans le système d'exploitation. Ceci est ce que
      <code class="command">initdb</code> utilise ; voir <a class="xref" href="collation.html#COLLATION-MANAGING" title="23.2.2. Gestion des collations">Section 23.2.2</a> pour plus de détails. Si les locales
      supplémentaires sont installées plus tard dans le système
      d'exploitation, cette fonction doit être de nouveau exécutée pour
      ajouter des collations pour les nouvelles locales. Les locales
      correspondant à des entrées existantes dans
      <code class="structname">pg_collation</code> seront ignorées. (Mais les
      objets de collation basés sur des locales qui ne sont plus présentes
      au niveau du système d'exploitation ne sont pas supprimées par cette
      fonction.) Le paramètre <em class="parameter"><code>schema</code></em> sera typiquement
      <code class="literal">pg_catalog</code>, mais ce n'est pas obligatoire ;
      les collations peuvent être installés dans d'autres schémas. La
      fonction renvoie le nombre des nouveaux objets collations créés.
      L'utilisation de cette fonction est restreinte aux superutilisateurs.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
    <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-STATSMOD" title="Tableau 9.105. Fonctions de manipulation des statistiques des objets de la base">Tableau 9.105</a> liste les fonctions utilisées pour
    manipuler les statistiques. Ces fonctions ne peuvent pas être exécutées pendant
    une restauration.
    </p><div class="warning"><h3 class="title">Avertissement</h3><p>
      Les changements fait par ces fonctions de manipulation des statistiques
      ont de fortes chances d'être surchargés par le résultat des <a class="link" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">autovacuum</a> (ou des <code class="command">VACUUM</code> ou
      <code class="command">ANALYZE</code> manuels) et doivent être considérés comme
      temporaires.
     </p></div><p>
   </p><div class="table" id="FUNCTIONS-ADMIN-STATSMOD"><p class="title"><strong>Tableau 9.105. Fonctions de manipulation des statistiques des objets de la base</strong></p><div class="table-contents"><table class="table" summary="Fonctions de manipulation des statistiques des objets de la base" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.34.9.10.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">pg_restore_relation_stats</code> (
        <code class="literal">VARIADIC</code> <em class="parameter"><code>kwargs</code></em> <code class="type">"any"</code> )
        → <code class="returnvalue">boolean</code>
       </p>
        <p>
         Met à jour les statistiques sur la table. D'ordinaire, ces statistiques
         sont récupérées automatiquement ou mises à jour suite à des <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> ou <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a>, donc il n'est pas
         nécessaire d'appeler cette fonction. Néanmoins, il est utile après une
         restauration pour activer l'optimiseur à choisir de meilleurs plans si
         <code class="command">ANALYZE</code> n'a pas encore été exécuté.
        </p>
        <p>
         Les statistiques tracées pourraient changer d'une version à une autre
         version, pour que les arguments soient passés sous la forme de paire
         <em class="replaceable"><code>argname</code></em> et
         <em class="replaceable"><code>argvalue</code></em> dans la forme :
</p><pre class="programlisting">
SELECT pg_restore_relation_stats(
    '<em class="replaceable"><code>arg1name</code></em>', '<em class="replaceable"><code>arg1value</code></em>'::<em class="replaceable"><code>arg1type</code></em>,
    '<em class="replaceable"><code>arg2name</code></em>', '<em class="replaceable"><code>arg2value</code></em>'::<em class="replaceable"><code>arg2type</code></em>,
    '<em class="replaceable"><code>arg3name</code></em>', '<em class="replaceable"><code>arg3value</code></em>'::<em class="replaceable"><code>arg3type</code></em>);
</pre><p>
        </p>
        <p>
         Par exemple, pour configurer les valeurs
         <code class="structfield">relpages</code> et
         <code class="structfield">reltuples</code> pour la table
         <code class="structname">mytable</code> :
</p><pre class="programlisting">
SELECT pg_restore_relation_stats(
    'schemaname', 'myschema',
    'relname',    'mytable',
    'relpages',   173::integer,
    'reltuples',  10000::real);
</pre><p>
        </p>
        <p>
         Les arguments <code class="literal">schemaname</code> et
         <code class="literal">relname</code> sont requis, et spécifient la table. Les
         autres arguments sont les noms et valeurs des statistiques
         correspondant à certaines colonnes dans <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.
         Les statistiques actuellement supportés sont
         <code class="literal">relpages</code> avec une valeur de type
         <code class="type">integer</code>, <code class="literal">reltuples</code> avec une valeur de
         type <code class="type">real</code>, <code class="literal">relallvisible</code> avec une
         valeur de type <code class="type">integer</code>, et <code class="literal">relallfrozen</code>
         avec une valeur de type <code class="type">integer</code>.
        </p>
        <p>
         En supplément, cette fonction accepte le nom d'argument
         <code class="literal">version</code> de type <code class="type">integer</code>, qui indique la
         version du serveur d'où proviennent les statistiques. Ceci a pour but
         d'être utilisé dans le portage des statistiques à partir des anciennes
         versions de <span class="productname">PostgreSQL</span>.
        </p>
        <p>
         Les erreurs mineures sont reportées sous la forme d'un
         <code class="literal">WARNING</code> et ignorées, et les statistiques restantes
         sont restaurées avec succès. Si toutes les statistiques indiquées sont
         restaurées avec succès, renvoie <code class="literal">true</code>, sinon
         <code class="literal">false</code>.
        </p>
        <p>
         L'appelant doit avoir le droit <code class="literal">MAINTAIN</code> sur la table ou
         être le propriétaire de la base.
        </p>
       </td></tr><tr><td class="func_table_entry">
        <p class="func_signature">
         <a id="id-1.5.8.34.9.10.2.2.2.1.1.1" class="indexterm"></a>
         <code class="function">pg_clear_relation_stats</code> ( <em class="parameter"><code>schemaname</code></em> <code class="type">text</code>, <em class="parameter"><code>relname</code></em> <code class="type">text</code> )
         → <code class="returnvalue">void</code>
        </p>
        <p>
         Efface les statistiques au niveau table pour la table donnée, comme si la
         table venait d'être créée.
        </p>
        <p>
         L'appelant doit avoir le droit <code class="literal">MAINTAIN</code> sur la table
         ou être le propriétaire de la base.
        </p>
       </td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.34.9.10.2.2.3.1.1.1" class="indexterm"></a>
        <code class="function">pg_restore_attribute_stats</code> (
        <code class="literal">VARIADIC</code> <em class="parameter"><code>kwargs</code></em> <code class="type">"any"</code> )
        → <code class="returnvalue">boolean</code>
       </p>
        <p>
         Crée ou modifie les statistiques niveau colonne. D'ordinaire, ces
         statistiques sont récupérées automatiquement ou mises à jour via les
         commandes <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> ou <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a>,
         donc il n'est pas nécessaire d'appeler cette fonction. Néanmoins, cela
         peut être utile après une restauration pour permettre à l'optimiseur de
         choisir de meilleurs plans si <code class="command">ANALYZE</code> n'a pas encore
         été exécuté.
        </p>
        <p>
         Les statistiques tracées pourraient changer d'une version à une autre,
         donc les arguments sont passés sous la forme de paire
         <em class="replaceable"><code>argname</code></em> et
         <em class="replaceable"><code>argvalue</code></em> sous la forme :
</p><pre class="programlisting">
SELECT pg_restore_attribute_stats(
    '<em class="replaceable"><code>arg1name</code></em>', '<em class="replaceable"><code>arg1value</code></em>'::<em class="replaceable"><code>arg1type</code></em>,
    '<em class="replaceable"><code>arg2name</code></em>', '<em class="replaceable"><code>arg2value</code></em>'::<em class="replaceable"><code>arg2type</code></em>,
    '<em class="replaceable"><code>arg3name</code></em>', '<em class="replaceable"><code>arg3value</code></em>'::<em class="replaceable"><code>arg3type</code></em>);
</pre><p>
        </p>
        <p>
         Par exemple, pour configurer les valeurs de
         <code class="structfield">avg_width</code> et
         <code class="structfield">null_frac</code> pour l'attribut
         <code class="structfield">col1</code> de la table
         <code class="structname">mytable</code> :
</p><pre class="programlisting">
SELECT pg_restore_attribute_stats(
    'schemaname', 'myschema',
    'relname',    'mytable',
    'attname',    'col1',
    'inherited',  false,
    'avg_width',  125::integer,
    'null_frac',  0.5::real);
</pre><p>
        </p>
        <p>
         Les arguments requis sont <code class="literal">schemaname</code> et
         <code class="literal">relname</code> avec une valeur de type <code class="type">text</code>
         qui indiquent la table ; soit <code class="literal">attname</code> avec une
         valeur de type <code class="type">text</code> ou <code class="literal">attnum</code> avec
         une valeur de type <code class="type">smallint</code>, qui indique la colonne ;
         et <code class="literal">inherited</code>, qui précise si les statistiques
         incluent des valeurs des tables enfants. Les autres arguments sont les
         noms et valeurs des statistiques correspondant aux colonnes dans <a class="link" href="view-pg-stats.html" title="53.29. pg_stats"><code class="structname">pg_stats</code></a>.
        </p>
        <p>
         De plus, cette fonction accepte un argument de nom
         <code class="literal">version</code> dont la valeur est de type
         <code class="type">integer</code>, précisant la version du serveur à partie duquel
         viennent les statistiques. Ceci a pour but d'être utile pour porter
         des statistiques à partir d'anciennes versions de
         <span class="productname">PostgreSQL</span>.
        </p>
        <p>
         Les erreurs mineures sont reportées sous la forme d'un
         <code class="literal">WARNING</code> et ignorées, et les statistiques restantes
         sont restaurées avec succès. Si toutes les statistiques indiquées sont
         restaurées avec succès, renvoie <code class="literal">true</code>, sinon
         <code class="literal">false</code>.
        </p>
        <p>
         L'appelant doit avoir le droit <code class="literal">MAINTAIN</code> sur la table ou
         être le propriétaire de la base.
        </p>
       </td></tr><tr><td class="func_table_entry">
        <p class="func_signature">
         <a id="id-1.5.8.34.9.10.2.2.4.1.1.1" class="indexterm"></a>
         <code class="function">pg_clear_attribute_stats</code> (
         <em class="parameter"><code>schemaname</code></em> <code class="type">text</code>,
         <em class="parameter"><code>relname</code></em> <code class="type">text</code>,
         <em class="parameter"><code>attname</code></em> <code class="type">text</code>,
         <em class="parameter"><code>inherited</code></em> <code class="type">boolean</code> )
         → <code class="returnvalue">void</code>
        </p>
        <p>
         Efface les statistiques au niveau colonne pour la table et l'attribut
         donnés, comme si la table venait d'être créée.
        </p>
        <p>
         L'appelant doit avoir le droit must <code class="literal">MAINTAIN</code> sur la
         table ou être le propriétaire de la base.
        </p>
       </td></tr></tbody></table></div></div><br class="table-break" /><p>
 <a class="xref" href="functions-admin.html#FUNCTIONS-INFO-PARTITION" title="Tableau 9.106. Fonctions d'information sur le partitionnement">Tableau 9.106</a> liste les fonctions qui
 fournissent des informations sur la structure des tables partitionnées.
</p><div class="table" id="FUNCTIONS-INFO-PARTITION"><p class="title"><strong>Tableau 9.106. Fonctions d'information sur le partitionnement</strong></p><div class="table-contents"><table class="table" summary="Fonctions d'information sur le partitionnement" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.12.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_partition_tree</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>relid</code></em> <code class="type">regclass</code>,
      <em class="parameter"><code>parentrelid</code></em> <code class="type">regclass</code>,
      <em class="parameter"><code>isleaf</code></em> <code class="type">boolean</code>,
      <em class="parameter"><code>level</code></em> <code class="type">integer</code> )
     </p>
     <p>
      Liste les tables ou index dans l'arbre de partitionnement de la table
      ou de l'index partitionné indiqué, avec une ligne pour chaque
      partition. Les informations fournies incluent l'OID de la partition,
      l'OID de son parent immédiat, une valeur booléenne indiquant si la
      partition est une feuille et un entier indiquant son niveau dans la
      hiérarchie. Le niveau 0 correspond à la table ou l'index en entrée, 1
      pour ses partitions immédiates, 2, pour leurs partitions, et ainsi de
      suite. Ne renvoie aucune ligne si la relation n'existe pas ou s'il ne
      s'agit ni d'une table partitionnée ni d'une partition.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.12.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_partition_ancestors</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">setof regclass</code>
     </p>
     <p>
      Liste les relations ancêtres d'une partition donnée, y compris cette
      relation. Ne renvoie aucune ligne si la relation n'existe pas ou s'il
      ne s'agit ni d'une table partitionnée ni d'une partition.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.9.12.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_partition_root</code> ( <code class="type">regclass</code> )
      → <code class="returnvalue">regclass</code>
     </p>
     <p>
      Renvoie le parent de plus haut niveau de l'arbre de partition à
      laquelle appartient la relation donnée. Renvoie
      <code class="literal">NULL</code> si la relation n'existe pas ou s'il ne s'agit
      ni d'une table partitionnée ni d'une partition.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 Par exemple, pour vérifier la taille totale de la donnée contenue dans une
 table partitionnée <code class="structname">measurement</code>, il est possible
 d'utiliser la requête suivante :
 </p></div>

```sql
SELECT pg_size_pretty(sum(pg_relation_size(relid))) AS total_size
  FROM pg_partition_tree('measurement');
 
```

<div class="pgContent"><p>
</p></div>

### 9\.28\.8\. Fonctions de maintenance des index { id="FUNCTIONS-ADMIN-INDEX" }

<div class="pgContent"><p>
 <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-INDEX-TABLE" title="Tableau 9.107. Fonctions de maintenance des index">Tableau 9.107</a> liste les fonctions
 disponibles pour les tâches de maintenance d'index. (Notez que ces tâches
 de maintenance sont normalement réalisés par l'autovacuum ;
 l'utilisation de ces fonctions est seulement requise dans des cas
 particuliers.) Ces fonctions ne peuvent pas être exécutées lors de la
 restauration. L'utilisation de ces fonctions est restreinte aux
 superutilisateurs et au propriétaire de l'index donné.
</p><div class="table" id="FUNCTIONS-ADMIN-INDEX-TABLE"><p class="title"><strong>Tableau 9.107. Fonctions de maintenance des index</strong></p><div class="table-contents"><table class="table" summary="Fonctions de maintenance des index" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.10.3.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">brin_summarize_new_values</code> ( <em class="parameter"><code>index</code></em> <code class="type">regclass</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Parcourt l'index BRIN spécifié pour trouver les intervalles de blocs
      da la table qui ne sont pas actuellement résumés par l'index ;
      pour chaque intervalle, il crée un nouvel enregistrement de résumé
      dans l'index en parcourant ces blocs dans la table. Renvoie le nombre
      de nouveaux résumés d'intervalle de blocs insérés dans l'index.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.10.3.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">brin_summarize_range</code> ( <em class="parameter"><code>index</code></em> <code class="type">regclass</code>, <em class="parameter"><code>blockNumber</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Résume l'intervalle de blocs couvrant le bloc donné, s'il n'est pas
      déjà résumé. Cela ressemble à
      <code class="function">brin_summarize_new_values</code>, sauf qu'il traite
      seulement l'intervalle de blocs qui couvre le numéro de bloc de la
      table donnée.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.10.3.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">brin_desummarize_range</code> ( <em class="parameter"><code>index</code></em> <code class="type">regclass</code>, <em class="parameter"><code>blockNumber</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Supprime l'enregistement de l'index BRIN qui résume l'intervalle de
      blocs couvrant le bloc de la table donnée, s'il y en a un.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.10.3.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">gin_clean_pending_list</code> ( <em class="parameter"><code>index</code></em> <code class="type">regclass</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Supprime la liste <span class="quote">« <span class="quote">pending</span> »</span> de l'index GIN spécifié en
      déplaçant les enregistrements à l'intérieur, en masse, vers la
      structure principale de données GIN. Renvoie le nombre de blocs
      supprimés dans la liste d'attente. Si l'argument est un index GIN
      construit avec l'option <code class="literal">fastupdate</code> désactivée,
      aucun nettoyage ne survient et le résultat vaut zéro car l'index n'a
      pas de liste d'attente. Voir <a class="xref" href="gin.html#GIN-FAST-UPDATE" title="65.4.4.1. Technique GIN de mise à jour rapide">Section 65.4.4.1</a> et
      <a class="xref" href="gin.html#GIN-TIPS" title="65.4.5. Conseils et astuces sur GIN">Section 65.4.5</a> pour les détails sur la liste d'attente et
      l'option <code class="literal">fastupdate</code>.
     </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### 9\.28\.9\. Fonctions génériques d'accès aux fichiers { id="FUNCTIONS-ADMIN-GENFILE" }

<div class="pgContent"><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-GENFILE-TABLE" title="Tableau 9.108. Fonctions génériques d'accès aux fichiers">Tableau 9.108</a>
 fournissent des accès natifs aux fichiers du serveur gérant le serveur.
 Seuls les fichiers à l'intérieur du répertoire d'instance de la base et
 ceux ciblés par le paramètre <code class="varname">log_directory</code> peuvent être
 accédés, que l'utilisateur est un superutilisateur ou s'est vu donné le
 rôle <code class="literal">pg_read_server_files</code>. Utilisez un chemin relatif
 pour les fichiers du répertoire principal des données, et un chemin
 correspondant à la configuration du paramètre
 <code class="varname">log_directory</code> pour les fichiers de trace.
</p><p>
 Notez que donner aux utilisateurs le droit EXECUTE sur
 <code class="function">pg_read_file()</code>, ou les fonctions relatives, les
 autorise à lire tout fichier du serveur que le processus serveur peut
 lire. Ces fonctions contournent toutes les vérifications de droit d'accès
 à la base. Ceci signifie que, pour un exemple, un utilisateur avec un tel
 accès est capable de lire le contenu de la table
 <code class="structname">pg_authid</code> où l'information d'authentification est
 stockée dans les données de la table de la base. De ce fait, donner
 l'accès à ces fonctions devrait être considéré avec attention.
</p><p>
 Lors de l'octroi de droit sur ces fonctions, notez que les entrées des tables
 affichant des paramètres optionnels sont principalement implémentées comme
 plusieurs fonctions physiques avec des listes de paramètres différents. Le droit
 doit être donné séparément pour chacune de ces fonctions, s'il doit être utilisé.
 La commande <code class="command">\df</code> de <span class="application">psql</span> peut
 être utile pour vérifier les signatures réelles des fonctions.
</p><p>
 Certaines de ces fonctions prennent un paramètre
 <em class="parameter"><code>missing_ok</code></em> qui modifie le comportement quand le
 fichier ou le répertoire n'existe pas. Si <code class="literal">true</code>, la
 fonction renvoie <code class="literal">NULL</code> ou un ensemble vide de résultats,
 comme approprié. Si <code class="literal">false</code>, une erreur est levée. (Les
 conditions d'échec autres que <span class="quote">« <span class="quote">file not found</span> »</span> sont renvoyées
 comme des erreurs dans tous les cas.) La
 valeur par défaut est <code class="literal">false</code>.
</p><div class="table" id="FUNCTIONS-ADMIN-GENFILE-TABLE"><p class="title"><strong>Tableau 9.108. Fonctions génériques d'accès aux fichiers</strong></p><div class="table-contents"><table class="table" summary="Fonctions génériques d'accès aux fichiers" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_dir</code> ( <em class="parameter"><code>dirname</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>missing_ok</code></em> <code class="type">boolean</code>, <em class="parameter"><code>include_dot_dirs</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">setof text</code>
     </p>
     <p>
      Renvoie le nom de tous les fichiers (et répertoires et autres fichiers
      spéciaux) dans le répertoire donné. Le paramètre
      <em class="parameter"><code>include_dot_dirs</code></em> indique si les
      pseudo-répertoires <span class="quote">« <span class="quote">.</span> »</span> et <span class="quote">« <span class="quote">..</span> »</span> sont à
      inclure dans le résultat ; par défaut, ils sont exclus. Les
      inclure peut être utile dans <em class="parameter"><code>missing_ok</code></em> vaut
      <code class="literal">true</code> pour distinguer un répertoire vide d'un
      répertoire inexistant.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_logdir</code> ()
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification
      de chaque fichier ordinaire dans le répertoire des traces du serveur.
      Les fichiers dont le nom commence avec un point, les répertoires et
      les autres fichiers spéciaux sont exclus.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs et aux
      utilisateurs membres du rôle <code class="literal">pg_monitor</code>, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_waldir</code> ()
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification
      de chaque fichier ordinaire dans le répertoire des journaux de
      transactions. Les fichiers dont le nom commence avec un point, les
      répertoires et les autres fichiers spéciaux sont exclus.
     </p>
     <p>
      Cette fonction est restreinte aux superutilisateurs et aux rôles ayant les
      droits du rôle <code class="literal">pg_monitor</code> par défaut, mais les autres
      utilisateurs peuvent se voir donner le droit EXECUTE pour exécuter la
      fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_logicalmapdir</code> ()
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification de
      chaque fichier ordinaire dans le répertoire
      <code class="filename">pg_logical/mappings</code>.  Les fichiers dont le nom
      commence avec un point, les répertoires et les autres fichiers spéciaux
      sont exclus.
     </p>
     <p>
      Cette fonction est restreinte aux superutilisateurs et aux rôles ayant les
      droits du rôle <code class="literal">pg_monitor</code> par défaut, mais les autres
      utilisateurs peuvent se voir donner le droit EXECUTE pour exécuter la
      fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_logicalsnapdir</code> ()
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification de
      chaque fichier ordinaire dans le répertoire
      <code class="filename">pg_logical/snapshots</code>.  Les fichiers dont le nom
      commence avec un point, les répertoires et les autres fichiers spéciaux
      sont exclus.
     </p>
     <p>
      Cette fonction est restreinte aux superutilisateurs et aux rôles ayant les
      droits du rôle <code class="literal">pg_monitor</code> par défaut, mais les autres
      utilisateurs peuvent se voir donner le droit EXECUTE pour exécuter la
      fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.6.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_replslotdir</code> ( <em class="parameter"><code>slot_name</code></em> <code class="type">text</code> )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification de
      chaque fichier ordinaire dans le répertoire
      <code class="filename">pg_replslot/slot_name</code>.  Les fichiers dont le nom
      commence avec un point, les répertoires et les autres fichiers spéciaux
      sont exclus.
     </p>
     <p>
      Cette fonction est restreinte aux superutilisateurs et aux rôles ayant les
      droits du rôle <code class="literal">pg_monitor</code> par défaut, mais les autres
      utilisateurs peuvent se voir donner le droit EXECUTE pour exécuter la
      fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.11.6.2.2.7.1.1.1" class="indexterm"></a>
     <code class="function">pg_ls_summariesdir</code> ()
     → <code class="returnvalue">setof record</code>
     ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
     <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
     <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
    </p>
    <p>
     Renvoie le nom, la taille et la date de dernière modification de chaque fichier
     ordinaire dans le répertoire des résumés des journaux de transactions de
     l'instance (<code class="filename">pg_wal/summaries</code>). Les noms de fichiers
     commençant avec un point, les répertoires et autres fichiers spéciaux sont
     exclus.
    </p>
    <p>
     Cette fonction est restreintes aux superutilisateurs et membres du rôle
     <code class="literal">pg_monitor</code> par défaut, mais les autres utilisateurs peuvent
     se voir donner le droit EXECUTE ppour lancer la fonction.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_archive_statusdir</code> ()
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification
      de chaque fichier ordinaire dans le répertoire des statuts d'archivage.
      Les fichiers dont le nom commence avec un point, les répertoires et
      les autres fichiers spéciaux sont exclus.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs et aux
      utilisateurs membres du rôle <code class="literal">pg_monitor</code>, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">

      <a id="id-1.5.8.34.11.6.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">pg_ls_tmpdir</code> ( [<span class="optional"> <em class="parameter"><code>tablespace</code></em> <code class="type">oid</code> </span>] )
      → <code class="returnvalue">setof record</code>
      ( <em class="parameter"><code>name</code></em> <code class="type">text</code>,
      <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code> )
     </p>
     <p>
      Renvoie le nom, la taille et l'horodatage de la dernière modification
      de chaque fichier ordinaire dans le répertoire des fichiers
      temporaires pour le <em class="parameter"><code>tablespace</code></em> indiqué. Si
      <em class="parameter"><code>tablespace</code></em> est omis, le tablespace
      <code class="literal">pg_default</code> est examiné. Les fichiers dont le nom
      commence avec un point, les répertoires et les autres fichiers
      spéciaux sont exclus.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs et aux
      utilisateurs membres du rôle <code class="literal">pg_monitor</code>, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.10.1.1.1" class="indexterm"></a>
      <code class="function">pg_read_file</code> ( <em class="parameter"><code>filename</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>offset</code></em> <code class="type">bigint</code>, <em class="parameter"><code>length</code></em> <code class="type">bigint</code> </span>] [<span class="optional">, <em class="parameter"><code>missing_ok</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie tout ou partie d'un fichier texte, en commençant à l'octet
      indiqué par <em class="parameter"><code>offset</code></em>, en renvoyant au plus
      <em class="parameter"><code>length</code></em> octets (moins si la fin du fichier est
      atteinte avant). Si <em class="parameter"><code>offset</code></em> est négatif, il est
      relatif à la fin du fichier. Si <em class="parameter"><code>offset</code></em> et
      <em class="parameter"><code>length</code></em> sont omis, le fichier entier est
      renvoyé. Les octets lus dans le fichier sont interprétés comme une
      chaîne dans l'encodage de la base ; une erreur est renvoyée s'ils
      ne sont pas valides pour cet encodage.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.11.1.1.1" class="indexterm"></a>
      <code class="function">pg_read_binary_file</code> ( <em class="parameter"><code>filename</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>offset</code></em> <code class="type">bigint</code>, <em class="parameter"><code>length</code></em> <code class="type">bigint</code> </span>] [<span class="optional">, <em class="parameter"><code>missing_ok</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">bytea</code>
     </p>
     <p>
      Renvoie tout ou partie d'un fichier. Cette fonction est identique à
      <code class="function">pg_read_file</code> sauf qu'elle peut lire toute donnée
      binaire, en renvoyant le résultat sous la forme d'un
      <code class="type">bytea</code>, et non pas d'un <code class="type">text</code> ; de ce
      fait, aucune vérification d'encodage n'est réalisée.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p>
     <p>
      En combinant avec la fonction <code class="function">convert_from</code>, cette
      fonction peut être utilisée pour lire un fichier texte dans un
      encodage spécial et le convertir dans l'encodage de la base :
      </p><pre class="programlisting">
SELECT convert_from(pg_read_binary_file('file_in_utf8.txt'), 'UTF8');
      </pre><p>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.11.6.2.2.12.1.1.1" class="indexterm"></a>
      <code class="function">pg_stat_file</code> ( <em class="parameter"><code>filename</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>missing_ok</code></em> <code class="type">boolean</code> </span>] )
      → <code class="returnvalue">record</code>
      ( <em class="parameter"><code>size</code></em> <code class="type">bigint</code>,
      <em class="parameter"><code>access</code></em> <code class="type">timestamp with time zone</code>,
      <em class="parameter"><code>modification</code></em> <code class="type">timestamp with time zone</code>,
      <em class="parameter"><code>change</code></em> <code class="type">timestamp with time zone</code>,
      <em class="parameter"><code>creation</code></em> <code class="type">timestamp with time zone</code>,
      <em class="parameter"><code>isdir</code></em> <code class="type">boolean</code> )
     </p>
     <p>
      Renvoie un enregistement contenant la taille du fichier, son
      horodatage de dernier accès, celui de dernière modification, celui de
      dernier changement de statut (plateformes Unix uniquement),
      l'horodatage de création (Windows uniquement), et un drapeau indiquant
      si c'est un répertoire.
     </p>
     <p>
      Cette fonction est restreinte par défaut aux superutilisateurs, mais
      d'autres utilisateurs peuvent se voir donner le droit EXECUTE pour
      cette fonction.
     </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### 9\.28\.10\. Fonctions sur les verrous consultatifs { id="FUNCTIONS-ADVISORY-LOCKS" }

<div class="pgContent"><p>
 Les fonctions listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADVISORY-LOCKS-TABLE" title="Tableau 9.109. Fonctions pour les verrous informatifs">Tableau 9.109</a> gèrent les verrous
 consultatifs. Pour les détails sur une utilisation correcte de ces
 fonctions, voir <a class="xref" href="explicit-locking.html#ADVISORY-LOCKS" title="13.3.5. Verrous informatifs">Section 13.3.5</a>.
</p><p>
 Toutes ces fonctions ont pour but d'être utilisées pour verrouiller des
 ressources définies par l'application, qui peuvent être identifiées soit
 par une valeur de clé sur 64 bits, soit par deux valeurs de clés sur 32
 bits (notez que ces deux espaces de clés ne se surchargente pas). Si une
 autre session détient déjà un verrou conflictuel sur le même identifiant
 de ressource, les fonctions devront soit attendre que la ressource
 devienne disponible, soit renvoyer un résultat <code class="literal">false</code>,
 comme approprié pour la fonction. Les verrous peuvent être soit partagés
 soit exclusifs ; un verrou partagé n'entre pas en conflit avec
 d'autres verrous partagés sur la même ressource, mais entre en conflit
 avec les verrous exclusifs. Les verrous peuvent se prendre au niveau de la
 session (pour qu'ils soient détenus jusqu'à leur suppression ou jusqu'à la
 fin de la session) ou au niveau de la transaction (pour qu'ils soient
 détenus jusqu'à la fin de la transaction ; il n'existe pas de moyen
 pour les supprimer manuellement). Les demandes multiples de verrou au
 niveau session s'empilent, pour que, si le même identifiant de ressource
 est verrouillé trois fois, alors il doit y avoir trois demandes de
 déverrouillage pour relâcher la ressource avant que la session se termine.
</p><div class="table" id="FUNCTIONS-ADVISORY-LOCKS-TABLE"><p class="title"><strong>Tableau 9.109. Fonctions pour les verrous informatifs</strong></p><div class="table-contents"><table class="table" summary="Fonctions pour les verrous informatifs" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_lock</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_advisory_lock</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Obtient un verrou informatif exclusif niveau session, en attendant si nécessaire.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_lock_shared</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_advisory_lock_shared</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Obtient un verrou informatif partagé niveau session, en attendant si nécessaire.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_unlock</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_advisory_unlock</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Relâche un verrou informatif exclusif niveau session précédemment
      acquis. Renvoie <code class="literal">true</code> si le verrou a été relâché
      avec succès. Si le verrou n'était pas détenu, <code class="literal">false</code>
      est renvoyé et, en plus, un message d'avertissement SQL est reporté au
      serveur.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_unlock_all</code> ()
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Relâche tous les verrous informatifs niveau session détenus par la
      session en cours. (Cette fonction est appelée implicitement à la fin
      d'une session, même si le client s'est mal déconnecté.)
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_unlock_shared</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_advisory_unlock_shared</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Relâche un verrou informatif partagé niveau session précédemment
      acquis. Renvoie <code class="literal">true</code> si le verrou a été relâché
      avec succès. Si le verrou n'était pas détenu, <code class="literal">false</code>
      est renvoyé et, en plus, un message d'avertissement SQL est reporté au
      serveur.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.6.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_xact_lock</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_advisory_xact_lock</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Obtient un verrou informatif exclusif niveau transaction, en attendant
      si nécessaire.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.7.1.1.1" class="indexterm"></a>
      <code class="function">pg_advisory_xact_lock_shared</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_advisory_xact_lock_shared</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">void</code>
     </p>
     <p>
      Obtient un verrou informatif partagé niveau transaction, en attendant
      si nécessaire.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">pg_try_advisory_lock</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_try_advisory_lock</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Obtient un verrou informatif exclusif niveau session si disponible.
      Cela va soit obtenir immédiatement le verrou et renvoyer
      <code class="literal">true</code>, soit renvoyer <code class="literal">false</code> sans
      attendre si le verrou ne peut pas être acquis immédiatement.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">pg_try_advisory_lock_shared</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_try_advisory_lock_shared</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Obtient un verrou informatif partagé niveau session si disponible.
      Cela va soit obtenir immédiatement le verrou et renvoyer
      <code class="literal">true</code>, soit renvoyer <code class="literal">false</code> sans
      attendre si le verrou ne peut pas être acquis immédiatement.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.10.1.1.1" class="indexterm"></a>
      <code class="function">pg_try_advisory_xact_lock</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_try_advisory_xact_lock</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Obtient un verrou informatif exclusif niveau transaction si disponible.
      Cela va soit obtenir immédiatement le verrou et renvoyer
      <code class="literal">true</code>, soit renvoyer <code class="literal">false</code> sans
      attendre si le verrou ne peut pas être acquis immédiatement.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.34.12.4.2.2.11.1.1.1" class="indexterm"></a>
      <code class="function">pg_try_advisory_xact_lock_shared</code> ( <em class="parameter"><code>key</code></em> <code class="type">bigint</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p class="func_signature">
      <code class="function">pg_try_advisory_xact_lock_shared</code> ( <em class="parameter"><code>key1</code></em> <code class="type">integer</code>, <em class="parameter"><code>key2</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Obtient un verrou informatif partagé niveau transaction si disponible.
      Cela va soit obtenir immédiatement le verrou et renvoyer
      <code class="literal">true</code>, soit renvoyer <code class="literal">false</code> sans
      attendre si le verrou ne peut pas être acquis immédiatement.
     </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-info.html" title="9.27. Fonctions et opérateurs d&#x27;information sur le système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.27. Fonctions et opérateurs d&#x27;information sur le système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-admin.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-trigger.html" title="9.29. Fonctions trigger">9.29. Fonctions trigger <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/functions-admin.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-admin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
