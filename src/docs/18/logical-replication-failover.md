---
title: "29.3. Failover en réplication logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Failover en réplication logique</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-failover.html">17</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication-subscription.html" title="29.2. Abonnement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.2. Abonnement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-failover.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">29.4. Filtres de lignes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.3\. Failover en réplication logique { id="LOGICAL-REPLICATION-FAILOVER" }

<div class="pgContent"><p>
   Pour permettre à des nœuds abonnés de continuer de répliquer les
   données du nœud publieur même quand ce dernier tombe, il doit y
   avoir un secondaire physique correspondant au nœud publieur. Les
   slots logique du serveur primaire correspondant aux souscriptions
   peuvent être synchronisés sur le serveur secondaire en précisant
   <code class="literal">failover = true</code> lors de la création de la souscription.
   Voir <a class="xref" href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS-SYNCHRONIZATION" title="47.2.3. Synchronisation du slot de réplication">Section 47.2.3</a>
   pour les détails. Activer le paramètre
   <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-FAILOVER"><code class="literal">failover</code></a>
   assure une transition directe de ces souscriptions après la promotion
   du secondaire. Ils peuvent continuer à souscrire aux publications du
   nouveau serveur primaire.
  </p><p>
   Comme la logique de synchronisation du slot copie de façon asynchrone,
   il est nécessaire de confirmer que les slots de réplication doivent être
   synchronisés vers le serveur secondaire avant l'exécution du failover.
   Pour s'assurer d'un failover réussi, le serveur secondaire doit être en avance sur l'abonné. Ceci peut se faire en configurant
   <a class="link" href="runtime-config-replication.html#GUC-SYNCHRONIZED-STANDBY-SLOTS"><code class="varname">synchronized_standby_slots</code></a>.
  </p><p>
   Pour confirmer que le serveur secondaire est prêt pour un failover pour
   un abonné précis, suivez ces étapes pour vérifier que tous les slots de
   réplication logique requis pour cet abonné ont bien été synchronisés sur
   le serveur secondaire :
  </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
     Sur le nœud abonné, utilisez la requête SQL suivante pour identifier
     les slots de réplication devant être synchronisés sur le secondaire que
     nous souhaitons promouvoir. Cette requête renverra les slots de
     réplication adéquats avec les souscriptions dont l'option failover est
     activée.
     </p><pre class="programlisting">
/* sub # */ SELECT
               array_agg(quote_literal(s.subslotname)) AS slots
           FROM  pg_subscription s
           WHERE s.subfailover AND
                 s.subslotname IS NOT NULL;
 slots
-------
 {'sub1','sub2','sub3'}
(1 row)
</pre></li><li class="step"><p>
     Sur le nœud abonné, utilisez la requête SQL suivante pour identifier
     les slots de synchronisation qui doivent être synchronisés sur le secondaire
     que nous planifions de promouvoir. Cette requête a besoin d'être exécutée
     sur chaque base qui inclut les souscriptions dont l'option failover a été
     activée. Notez que le slot de synchronisation de table doit être synchronisé
     vers le serveur secondaire seulement si la copie de table est terminée
     (Voir <a class="xref" href="catalog-pg-subscription-rel.html" title="52.55. pg_subscription_rel">Section 52.55</a>).
     Nous n'avons pas besoin de nous assurer que les slots de synchronisation
     de table sont synchronisés dans les autres scénarios car ceux-là seront
     soit supprimés soit re-créés sur le nouveau serveur primaire.
</p><pre class="programlisting">
/* sub # */ SELECT
               array_agg(quote_literal(slot_name) AS slots
           FROM
           (
               SELECT CONCAT('pg_', srsubid, '_sync_', srrelid, '_', ctl.system_identifier) AS slot_name
               FROM pg_control_system() ctl, pg_subscription_rel r, pg_subscription s
               WHERE r.srsubstate = 'f' AND s.oid = r.srsubid AND s.subfailover
           );
 slots
-------
 {'pg_16394_sync_16385_7394666715149055164'}
(1 row)
</pre></li><li class="step"><p>
     Vérifiez que les slots de réplication logique identifiés ci-dessus
     existent sur le serveur secondaire et sont prêt pour un failover.
</p><pre class="programlisting">
/* standby # */ SELECT slot_name, (synced AND NOT temporary AND NOT conflicting) AS failover_ready
               FROM pg_replication_slots
               WHERE slot_name IN
                   ('sub1','sub2','sub3', 'pg_16394_sync_16385_7394666715149055164');
  slot_name                                 | failover_ready
--------------------------------------------+----------------
  sub1                                      | t
  sub2                                      | t
  sub3                                      | t
  pg_16394_sync_16385_7394666715149055164   | t
(4 rows)
</pre></li></ol></div><p>
   Si tous les slots sont présents sur le serveur secondaire et que le
   résultat (<code class="literal">failover_ready</code>) de la requête SQL ci-dessus
   vaut <code class="literal">true</code>, alors les souscriptions existantes
   pourront continuer leur travail avec les publications sur le nouveau
   serveur primaire.
  </p><p>
   Les deux premières étapes dans la procédure ci-dessus ont pour cible un
   abonné <span class="productname">PostgreSQL</span>. Il est recommandé d'exécuter
   ces étapes sur chaque nœud abonné, qui sera servi par le secondaire désigné
   après la bascule, pour obtenir la liste complète des slots de réplication.
   Cette liste peut ensuite être vérifiée à l'étape 3 pour s'assurer que la
   bascule est prête. Concernant les abonnées non
   <span class="productname">PostgreSQL</span>, ils peuvent utiliser leur propre
   méthode pour identifier les slots de réplication utilisés par leurs
   abonnements respectifs.
  </p><p>
   Dans certains cas, comme une bascule planifiée, il est nécessaire de
   confirmer que tous les abonnées, <span class="productname">PostgreSQL</span> ou
   autres, seront capables de continuer la réplication après la bascule d'un
   serveur secondaire donné. Dans de tels cas, utilisez la requête suivante
   au lieu de réaliser les deux premières étapes ci-dessus, pour identifier les
   slots de réplication du primaire qui ont besoin d'être synchronisés sur le
   secondaire qui sera promu. Cette requête renvoie les slots de réplication
   adéquats associés avec tous les abonnements dont l'option failover est
   activée.
  </p><p>
</p></div>

```sql
/* primary # */ SELECT array_agg(quote_literal(r.slot_name)) AS slots
               FROM pg_replication_slots r
               WHERE r.failover AND NOT r.temporary;
 slots
-------
 {'sub1','sub2','sub3', 'pg_16394_sync_16385_7394666715149055164'}
(1 row)
```

<div class="pgContent"><p>
   Les deux premières étapes de la procédure ci-dessus sont destinées à un
   abonné <span class="productname">PostgreSQL</span>. Il est recommandé
   d'exécuter ces étapes sur chaque nœud abonné, qui seront utilisés par
   le secondaire désigné après le failover, pour obtenir la liste des slots
   de réplication. Cette liste peut ensuite être vérifiée à l'étape 3 pour
   s'assurer de la disponibilité du failover. D'un autre côté, les abonnés
   autres que <span class="productname">PostgreSQL</span> peuvent utiliser leur
   propre méthode pour identifier les slots de réplication utilisés par
   leurs abonnements respectifs.
  </p><p>
   Dans certains cas, comme un failover planifié, il est nécessaire de
   confirmer que tous les abonnés, <span class="productname">PostgreSQL</span> ou
   autres, seront capables de continuer après le failover vers un serveur
   secondaire donné. Dans de tels cas, utilisez le SQL suivant au lieu de
   réaliser les deux premières étapes ci-dessus, pour identifier les slots
   de réplication que le primaire doit synchronisé sur le secondaire qui
   sera promu. Cette requête renvoie les slots de réplication en question
   associés avec tous les abonnements avec l'option failover activée.
  </p></div>

```sql
/* primary # */ SELECT array_agg(quote_literal(r.slot_name)) AS slots
               FROM pg_replication_slots r
               WHERE r.failover AND NOT r.temporary;
 slots
-------
 {'sub1','sub2','sub3', 'pg_16394_sync_16385_7394666715149055164'}
(1 row)
  
```

<div class="pgContent"><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication-subscription.html" title="29.2. Abonnement"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.2. Abonnement</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-failover.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">29.4. Filtres de lignes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/logical-replication-failover.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
