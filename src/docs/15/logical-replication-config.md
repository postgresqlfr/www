---
title: "31.10. Paramètres de configuration"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Paramètres de configuration</span><div class="supported-versions">Supported Versions: <a href="../18/logical-replication-config.html">18</a> / <a href="../17/logical-replication-config.html">17</a> / <a href="../16/logical-replication-config.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-security.html" title="31.9. Sécurité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-quick-setup.html" title="31.11. Démarrage rapide">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">31.9. Sécurité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 31.11. Démarrage rapide</td></tr></table></div></div>

## 31\.10\. Paramètres de configuration { id="LOGICAL-REPLICATION-CONFIG" }

<div class="pgContent"><p>
   La réplication logique requiert de nombreuses configurations pour
   fonctionner.
  </p><p>
   Du côté de l'éditeur, <code class="varname">wal_level</code> doit être positionné à
   <code class="literal">logical</code>, et <code class="varname">max_replication_slots</code> doit
   être positionné au minimum au nombre d'abonnements que l'on va connecter,
   plus quelques-uns que l'on réservera pour les synchronisations des tables.
   Le paramètre <code class="varname">max_wal_senders</code> devrait être positionné au
   minimum à la même valeur que <code class="varname">max_replication_slots</code> en plus
   du nombre de réplicats physiques qui pourraient être connectés au même
   moment.
  </p><p>
   <code class="varname">max_replication_slots</code> doit aussi être configuré sur
   l'abonné. Il doit être configuré à au moins la valeur du nombre de
   souscriptions qui seront ajoutés par le souscripteur, plus une réserve pour
   la synchronisation des tables.
   <code class="varname">max_logical_replication_workers</code> doit être configuré à au
   moins la valeur du nombre de souscriptions, plus, là-aussi, une réserve pour
   la synchronisation des tables. En supplément, le paramètre
   <code class="varname">max_worker_processes</code> peut devoir être ajusté pour
   s'accorder au nombre de processus de réplication,
   (<code class="varname">max_logical_replication_workers</code> + <code class="literal">1</code>).
   Notez que certaines extensions et les requêtes parallélisées prennent elles
   aussi des unités de la réserve de <code class="varname">max_worker_processes</code>.
  </p></div>
