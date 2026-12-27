---
title: "29.3. Failover en réplication logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Failover en réplication logique</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-failover.html">17</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-subscription.html" title="29.2. Abonnement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.2. Abonnement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.4. Filtres de lignes</td></tr></table></div></div>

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
</p><pre class="programlisting">
/* primary # */ SELECT array_agg(quote_literal(r.slot_name)) AS slots
               FROM pg_replication_slots r
               WHERE r.failover AND NOT r.temporary;
 slots
-------
 {'sub1','sub2','sub3', 'pg_16394_sync_16385_7394666715149055164'}
(1 row)
</pre><p>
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
  </p><pre class="programlisting">
/* primary # */ SELECT array_agg(quote_literal(r.slot_name)) AS slots
               FROM pg_replication_slots r
               WHERE r.failover AND NOT r.temporary;
 slots
-------
 {'sub1','sub2','sub3', 'pg_16394_sync_16385_7394666715149055164'}
(1 row)
  </pre></div>
