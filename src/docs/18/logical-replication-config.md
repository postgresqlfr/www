---
title: "29.12. Paramètres de configuration"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Paramètres de configuration</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-config.html">17</a> / <a href="../16/logical-replication-config.html">16</a> / <a href="../15/logical-replication-config.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-security.html" title="29.11. Sécurité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-upgrade.html" title="29.13. Mise à jour">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.11. Sécurité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.13. Mise à jour</td></tr></table></div></div>

## 29\.12\. Paramètres de configuration { id="LOGICAL-REPLICATION-CONFIG" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-config.html#LOGICAL-REPLICATION-CONFIG-PUBLISHER">29.12.1. Publieurs</a></span></dt><dt><span class="sect2"><a href="logical-replication-config.html#LOGICAL-REPLICATION-CONFIG-SUBSCRIBER">29.12.2. Abonnés</a></span></dt></dl></div><p>
   La réplication logique requiert de nombreuses configurations pour
   fonctionner. Ces options ne sont pertinentes que d'un côté de la réplication.
  </p></div>

### 29\.12\.1\. Publieurs { id="LOGICAL-REPLICATION-CONFIG-PUBLISHER" }

<div class="pgContent"><p>
    <a class="link" href="runtime-config-wal.html#GUC-WAL-LEVEL"><code class="varname">wal_level</code></a> doit être
    mis à <code class="literal">logical</code>.
   </p><p>
    <a class="link" href="runtime-config-replication.html#GUC-MAX-REPLICATION-SLOTS"><code class="varname">max_replication_slots</code></a>
    doit être mis au moins au nombre d'abonnements attendus de se connecter, plus
    une réserve pour la synchronisation des tables.
   </p><p>
    Les slots de réplication logique sont aussi affectés par
    <a class="link" href="runtime-config-replication.html#GUC-IDLE-REPLICATION-SLOT-TIMEOUT"><code class="varname">idle_replication_slot_timeout</code></a>.
   </p><p>
    <a class="link" href="runtime-config-replication.html#GUC-MAX-WAL-SENDERS"><code class="varname">max_wal_senders</code></a>
    doit être mis à au moins la même valeur que <code class="varname">max_replication_slots</code>, plus le nombre de
    réplicas physiques qui sont connectés en même temps.
   </p><p>
    Le walsender de réplication logique est aussi impacté par
    <a class="link" href="runtime-config-replication.html#GUC-WAL-SENDER-TIMEOUT"><code class="varname">wal_sender_timeout</code></a>.
   </p></div>

### 29\.12\.2\. Abonnés { id="LOGICAL-REPLICATION-CONFIG-SUBSCRIBER" }

<div class="pgContent"><p>
    <a class="link" href="runtime-config-replication.html#GUC-MAX-ACTIVE-REPLICATION-ORIGINS"><code class="varname">max_active_replication_origins</code></a>
    doit être mis à au moins le nombre d'abonnements qui seront ajoutés à l'abonné, plus une réserve
    pour la synchronisation des tables.
   </p><p>
    <a class="link" href="runtime-config-replication.html#GUC-MAX-LOGICAL-REPLICATION-WORKERS"><code class="varname">max_logical_replication_workers</code></a>
    doit être mis à au moins le nombre d'abonnements (pour les processus apply leader),
    plus une réserve pour les processus de synchronisation des tables et les processus apply parallèles.
   </p><p>
    <a class="link" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES"><code class="varname">max_worker_processes</code></a>
    peut être ajusté pour accommoder les processus de réplication, au moins
    (<a class="link" href="runtime-config-replication.html#GUC-MAX-LOGICAL-REPLICATION-WORKERS"><code class="varname">max_logical_replication_workers</code></a>
    <code class="literal">1</code>). Notez que certaines extensions et requêtes parallèles puisent aussi
    des slots de processus dans <code class="varname">max_worker_processes</code>.
   </p><p>
    <a class="link" href="runtime-config-replication.html#GUC-MAX-SYNC-WORKERS-PER-SUBSCRIPTION"><code class="varname">max_sync_workers_per_subscription</code></a>
    contrôle la quantité de parallélisme lors de la copie initiale des données lors de
    l'initialisation de l'abonnement ou quand des nouvelles tables sont ajoutées.
   </p><p>
    <a class="link" href="runtime-config-replication.html#GUC-MAX-PARALLEL-APPLY-WORKERS-PER-SUBSCRIPTION"><code class="varname">max_parallel_apply_workers_per_subscription</code></a>
    contrôle la quantité de parallélisme pour le flux des transaction en cours avec
    le paramètre d'abonnement <code class="literal">streaming = parallel</code>.
   </p><p>
    Les processus de réplication logique sont aussi affectés par
    <a class="link" href="runtime-config-replication.html#GUC-WAL-RECEIVER-TIMEOUT"><code class="varname">wal_receiver_timeout</code></a>,
    <a class="link" href="runtime-config-replication.html#GUC-WAL-RECEIVER-STATUS-INTERVAL"><code class="varname">wal_receiver_status_interval</code></a> et
    <a class="link" href="runtime-config-replication.html#GUC-WAL-RETRIEVE-RETRY-INTERVAL"><code class="varname">wal_retrieve_retry_interval</code></a>.
   </p></div>
