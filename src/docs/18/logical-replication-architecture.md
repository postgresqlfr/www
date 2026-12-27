---
title: "29.9. Architecture"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Architecture</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-architecture.html">17</a> / <a href="../16/logical-replication-architecture.html">16</a> / <a href="../15/logical-replication-architecture.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-restrictions.html" title="29.8. Restrictions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-monitoring.html" title="29.10. Supervision">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.8. Restrictions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.10. Supervision</td></tr></table></div></div>

## 29\.9\. Architecture { id="LOGICAL-REPLICATION-ARCHITECTURE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-architecture.html#LOGICAL-REPLICATION-SNAPSHOT">29.9.1. Instantané initial</a></span></dt></dl></div><p>
   La réplication se construit de façon similaire à la réplication physique en
   flux (<span class="foreignphrase"><em class="foreignphrase">Streaming Replication</em></span>, voir <a class="xref" href="warm-standby.html#STREAMING-REPLICATION" title="26.2.5. Réplication en flux">Section 26.2.5</a>). Ceci est implémenté par les processus
   <code class="literal">walsender</code> et <code class="literal">apply</code>. Le processus walsender
   démarre le décodage logique (décrit dans la section <a class="xref" href="protocol-logical-replication.html" title="54.5. Protocole de réplication logique en flux">Section 54.5</a>) des fichiers WAL et charge le
   plugin de décodage logique standard (<code class="literal">pgoutput</code>). Ce plugin
   transforme les
   changements lus depuis les fichiers WAL vers le protocole de réplication
   logique (voir <a class="xref" href="protocol-logical-replication.html" title="54.5. Protocole de réplication logique en flux">Section 54.5</a>) et filtre les
   données en fonction des spécificités des publications. Les données sont
   envoyées au fil de l'eau au processus apply, qui met en relation les données
   vers les tables locales et applique les changements individuels au moment où
   ils sont reçus, dans le bon ordre transactionnel.
  </p><p>
   Le processus apply sur l'instance de la base abonnée fonctionne toujours avec
   le paramètre <code class="varname">session_replication_role</code> défini à la valeur
   <code class="literal">replica</code>, qui produit les effets habituels sur les triggers
   et les contraintes.
  </p><p>
   Le processus apply de la réplication logique déclenche actuellement des
   triggers de ligne, et non pas des triggers de requêtes. Néanmoins, la
   synchronisation initiale des tables est implémentée comme une commande
   <code class="command">COPY</code>, ce qui peut déclencher les triggers
   <code class="command">INSERT</code> en mode ligne et requête.
  </p></div>

### 29\.9\.1\. Instantané initial { id="LOGICAL-REPLICATION-SNAPSHOT" }

<div class="pgContent"><p>
    Les données initiales dans les tables abonnées sont copiées dans des
    instances parallélisées d'un type spéciale de processus d'application.
    Ces processus sont des <span class="foreignphrase"><em class="foreignphrase">workers</em></span> dédiés à la
    synchronisation de tables, avec une instance par table à synchroniser.
    Chaque processus de synchronisation de table crée son propre slot de
    réplication et copie les données existantes. Dès que la copie est terminée,
    le contenu de la table devient visible aux autres processus. Une fois les
    données existantes copiées, le processus entre en mode de synchronisation,
    qui s'assure d'amener la table à un état synchronisé avec le processus
    d'application principal en envoyant tout changement survenu pendant la copie
    initiale des données en utilisant la réplication logique standard. Durant
    cette phase de synchronisation, les modifications sont appliquées et
    validées dans le même ordre que sur le publieur. Une fois la synchronisation
    terminée, le contrôle de la réplication de la table est redonné au processus
    principal d'application où la réplication continue normalement.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Le paramètre de publication  <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH"><code class="literal">publish</code></a>
     affecte uniquement
     les opérations DML qui seront répliquées. La synchronisation initiale des
     données ne prend pas ce paramètre en compte lors de la copie des données
     existantes de la table.
    </p></div><div class="note"><h3 class="title">Note</h3><p>
     Si un <span class="foreignphrase"><em class="foreignphrase">worker</em></span> de synchronisation de table
     échoue lors de la copie, le processus d'application détecte l'échec et
     relance un <span class="foreignphrase"><em class="foreignphrase">worker</em></span> de synchronisation de
     table pour continuer le processus de synchronisation. Ce comportement
     s'assure que les erreurs transitoires ne perturbent pas de façon
     permanente la configuration de la réplication. Voir aussi
     <a class="link" href="runtime-config-replication.html#GUC-WAL-RETRIEVE-RETRY-INTERVAL"><code class="varname">wal_retrieve_retry_interval</code></a>.
    </p></div></div>
