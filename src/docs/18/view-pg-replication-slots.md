---
title: "53.20. pg_replication_slots"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_replication_slots</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-replication-slots.html">17</a> / <a href="../16/view-pg-replication-slots.html">16</a> / <a href="../15/view-pg-replication-slots.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-replication-origin-status.html" title="53.19. pg_replication_origin_status"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.19. pg_replication_origin_status</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 53. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/view-pg-replication-slots.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-roles.html" title="53.21. pg_roles">53.21. pg_roles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.20\. <code class="structname">pg\_replication\_slots</code> { id="VIEW-PG-REPLICATION-SLOTS" }

<div class="pgContent"><a id="id-1.10.5.24.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_replication_slots</code> fournit une liste de
   tous les slots de réplication qui existent actuellement sur l'instance, avec
   leur état courant.
  </p><p>
   Pour plus d'informations sur les slots de réplication, voir <a class="xref" href="warm-standby.html#STREAMING-REPLICATION-SLOTS" title="26.2.6. Slots de réplication">Section 26.2.6</a> et <a class="xref" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47</a>.
  </p><div class="table" id="id-1.10.5.24.5"><p class="title"><strong>Tableau 53.20. Colonnes de <code class="structname">pg_replication_slots</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_replication_slots" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">slot_name</code> <code class="type">name</code>
       </p>
       <p>
        Un identifiant unique au niveau de l'instance pour le slot de
        réplication
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">plugin</code> <code class="type">name</code>
       </p>
       <p>
        Le nom de base de l'objet partagé contenant le plugin en sortie
        que ce slot logique utilise, NULL pour les slots physiques
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">slot_type</code> <code class="type">text</code>
       </p>
       <p>
        Le type du slot - <code class="literal">physical</code> ou <code class="literal">logical</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-database.html" title="52.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de la base de données avec laquelle ce slot est associée, ou
        NULL. Seuls les slots logiques ont une base de données associée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">database</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-database.html" title="52.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">datname</code>)
       </p>
       <p>
        Le nom de la base de données avec laquelle ce slot est associée, ou
        NULL. Seuls les slots logiques ont une base de données associée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">temporary</code> <code class="type">bool</code>
       </p>
       <p>
        True si c'est un slot de réplication temporaire. Les slots
        temporaires ne sont pas sauvegardés sur disque et sont automatiquement
        supprimés lors d'une erreur ou lorsque la session est terminée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">active</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si ce slot est actuellement en diffusion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">active_pid</code> <code class="type">int4</code>
       </p>
       <p>
        L'ID du processus de la session diffusant des données pour ce slot.
        <code class="literal">NULL</code> si inactif.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">xmin</code> <code class="type">xid</code>
       </p>
       <p>
        La plus ancienne transaction dont ce slot a besoin, et que le
        serveur doit donc conserver. <code class="literal">VACUUM</code> ne peut pas
        traiter des lignes supprimées par des transactions plus récentes.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">catalog_xmin</code> <code class="type">xid</code>
       </p>
       <p>
        La plus ancienne transaction affectant les catalogues systèmes dont
        ce slot a besoin et que le serveur doit donc conserver.
        <code class="literal">VACUUM</code> ne peut pas traiter des lignes du catalogues
        supprimées par des transactions plus récentes.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">restart_lsn</code> <code class="type">pg_lsn</code>
       </p>
       <p>
        L'adresse (<code class="literal">LSN</code>) du plus ancien journal de
        transactions toujours requis par le consommateur de ce slot et qui, de
        ce fait, ne pourra plus être automatiquement supprimé pendant les
        checkpoints sauf si ce LSN est en retard de plus de <a class="xref" href="runtime-config-replication.html#GUC-MAX-SLOT-WAL-KEEP-SIZE">max_slot_wal_keep_size</a> à partir du LSN courant.
        <code class="literal">NULL</code> si le <code class="literal">LSN</code> de ce slot n'a
        jamais été réservé.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confirmed_flush_lsn</code> <code class="type">pg_lsn</code>
       </p>
       <p>
        L'adresse (<code class="literal">LSN</code>) jusqu'où le consommateur de
        la réplication logique a confirmé avoir reçu les données. Les données
        correspondant aux transactions validées avant ce <code class="literal">LSN</code>
        ne sont plus disponibles. <code class="literal">NULL</code> pour
        les slots physiques.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">wal_status</code> <code class="type">text</code>
       </p>
       <p>
        Disponibilité des journaux de transactions nécessaires à ce slot.
        Les valeurs possibles sont :
        </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><code class="literal">reserved</code> signifie que les journaux nécessaires
           sont contenus dans <code class="varname">max_wal_size</code>.</p></li><li class="listitem"><p><code class="literal">extended</code> signifie que
           <code class="varname">max_wal_size</code> est dépassé mais que les fichiers
           sont toujours retenus, soit par un slot de réplication soit
           par <code class="varname">wal_keep_size</code>.</p></li><li class="listitem"><p>
           <code class="literal">unreserved</code> signifie que le slot ne contient plus
           les fichiers nécessaires et que certains seront supprimés au
           prochain checkpoint.
           Ceci survient typiquement quand
           <a class="xref" href="runtime-config-replication.html#GUC-MAX-SLOT-WAL-KEEP-SIZE">max_slot_wal_keep_size</a> est configuré à une
           valeur positive ou nulle.
           Cet état peut renvoyer soit
           <code class="literal">reserved</code> soit <code class="literal">extended</code>.
          </p></li><li class="listitem"><p><code class="literal">lost</code> signifie que le slot ne peut plus être
          utilisé.</p></li></ul></div><p>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">safe_wal_size</code> <code class="type">pg_lsn</code>
       </p>
       <p>
        Le nombre d'octets à écrire dans les WAL pour que ce slot ne soit pas
        en danger de passer dans l'état lost. Il vaut NULL pour les slots dans
        l'état lost, ainsi que si  <code class="varname">max_slot_wal_keep_size</code>
        vaut <code class="literal">-1</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">two_phase</code> <code class="type">bool</code>
      </p>
      <p>
       True si le slot est activé pour décoder les transactions préparées.
       Toujours false pour les slots physiques.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">two_phase_at</code> <code class="type">pg_lsn</code>
      </p>
      <p>
       L'adresse (<code class="literal">LSN</code>) à partir de laquelle le décodage des
       transactions préparées est activé. <code class="literal">NULL</code> pour les slots
       logiques où <code class="structfield">two_phase</code> vaut false et pour les
       slots physiques.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">inactive_since</code> <code class="type">timestamptz</code>
      </p>
      <p>
       Horodatage du moment où le slot est devenu inactif.
       <code class="literal">NULL</code> si le slot est en cours de diffusion. Si le slot
       devient invalide, cette valeur ne sera jamais mise à jour. Pour les
       slots sur un serveur secondaire qui sont synchronisés à partir du
       serveur primaire (donc dont le champ <code class="structfield">synced</code>
       vaut <code class="literal">true</code>), le champ
       <code class="structfield">inactive_since</code> indique le moment d'où la
       synchronisation du slot (voir <a class="xref" href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS-SYNCHRONIZATION" title="47.2.3. Synchronisation du slot de réplication">Section 47.2.3</a>) s'est
       arrêtée pour la dernière fois. <code class="literal">NULL</code> si le slot a
       toujours été synchronisé. Ceci aide à tracer les slots sur les standbys
       quand la synchronisation a été interrompue.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">conflicting</code> <code class="type">bool</code>
      </p>
      <p>
       True si ce slot logique est entré en conflit avec la restauration (et
       est donc maintenant invalidé). Quand cette colonne vaut true, vérifiez
       la colonne <code class="structfield">invalidation_reason</code> pour
       connaître la raison du conflit. Toujours à NULL pour les slots
       physiques.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">invalidation_reason</code> <code class="type">text</code>
      </p>
      <p>
       La raison de l'invalidation du slot. Il est utilisé pour les slots
       logiques et physiques. <code class="literal">NULL</code> si le slot n'est pas
       invalidé. Les valeurs possibles sont :
       </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">wal_removed</code> signifie que le WAL nécessaire a
          été supprimé.
         </p></li><li class="listitem"><p>
          <code class="literal">rows_removed</code> signifie que les lignes requises ont
          été supprimées. Il est mis à jour uniquement pour les slots
          logiques.
         </p></li><li class="listitem"><p>
          <code class="literal">wal_level_insufficient</code> signifie que le serveur
          primaire n'a pas une configuration correcte du paramètre
          <a class="xref" href="runtime-config-wal.html#GUC-WAL-LEVEL">wal_level</a> pour réaliser un décodage logique.
          Il est mis à jour seulement pour les slots logiques.
         </p></li><li class="listitem"><p>
          <code class="literal">idle_timeout</code> signifie que le slot est resté inactif
          plus longtemps que la durée configurée dans le paramètre
          <a class="xref" href="runtime-config-replication.html#GUC-IDLE-REPLICATION-SLOT-TIMEOUT">idle_replication_slot_timeout</a>.
         </p></li></ul></div><p>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">failover</code> <code class="type">bool</code>
      </p>
      <p>
       True si ce slot logique doit être synchronisé vers les serveurs
       secondaires pour que la réplication logique puisse continuer à partir
       du nouveau primaire suite à une bascule de type failover. Toujours
       false pour les slots physiques.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">synced</code> <code class="type">bool</code>
      </p>
      <p>
       True si c'est un slot logique qui a été synchronisé à partir d'un
       serveur primaire. Sur un serveur secondaire en <span class="foreignphrase"><em class="foreignphrase">Hot
       Standby</em></span>, les slots dont la colonne synced vaut
       true ne peuvent être ni utilisés pour du décodage logique ni
       supprimés manuellement. La valeur de cette colonne n'a pas de
       signification sur le serveur primaire ; la valeur de la colonne
       sur le primaire vaut false pour tous les slots mais pourrait (dans le
       cas d'un secondaire promu) valoir aussi true.
      </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-replication-origin-status.html" title="53.19. pg_replication_origin_status"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.19. pg_replication_origin_status</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 53. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/view-pg-replication-slots.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-roles.html" title="53.21. pg_roles">53.21. pg_roles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/view-pg-replication-slots.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
