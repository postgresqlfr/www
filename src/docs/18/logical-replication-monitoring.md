---
title: "29.10. Supervision"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Supervision</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-monitoring.html">17</a> / <a href="../16/logical-replication-monitoring.html">16</a> / <a href="../15/logical-replication-monitoring.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-architecture.html" title="29.9. Architecture">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-security.html" title="29.11. Sécurité">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.9. Architecture </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.11. Sécurité</td></tr></table></div></div>

## 29\.10\. Supervision { id="LOGICAL-REPLICATION-MONITORING" }

<div class="pgContent"><p>
   Puisque la réplication logique est basée sur une architecture similaire à la
   <a class="link" href="warm-standby.html#STREAMING-REPLICATION" title="26.2.5. Réplication en flux">réplication physique en flux</a>, la
   supervision d'une instance publication est similaire à la supervision d'une
   instance primaire dans la réplication physique (voir <a class="xref" href="warm-standby.html#STREAMING-REPLICATION-MONITORING" title="26.2.5.2. Supervision">Section 26.2.5.2</a>).
  </p><p>
   Les informations des abonnements sont consultables dans la vue <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-SUBSCRIPTION" title="27.2.8. pg_stat_subscription"><code class="structname">pg_stat_subscription</code></a>.
   Cette vue contient une ligne pour chaque processus d'abonnement. Un
   abonnement peut avoir zéro ou plusieurs processus abonnés, selon son état.
  </p><p>
   Normalement il y a un seul processus apply démarré pour un abonnement actif.
   Un abonnement désactivé ou une publication effondrée n'aura pas de ligne dans
   cette vue. Si la synchronisation initiale d'une table est en cours, il y
   aura des processus supplémentaires pour les tables en cours de
   synchronisation. En outre, si la transaction
   <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-STREAMING"><code class="literal">streaming</code></a>
   est appliquée en parallèle, il y aura des processus apply parallèles supplémentaires.
  </p></div>
