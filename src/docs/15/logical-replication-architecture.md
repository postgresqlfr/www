---
title: "31.7. Architecture"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Architecture</span><div class="supported-versions">Supported Versions: <a href="../18/logical-replication-architecture.html">18</a> / <a href="../17/logical-replication-architecture.html">17</a> / <a href="../16/logical-replication-architecture.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-restrictions.html" title="31.6. Restrictions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-monitoring.html" title="31.8. Supervision">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">31.6. Restrictions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 31.8. Supervision</td></tr></table></div></div>

## 31\.7\. Architecture { id="LOGICAL-REPLICATION-ARCHITECTURE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-architecture.html#LOGICAL-REPLICATION-SNAPSHOT">31.7.1. Instantané initial</a></span></dt></dl></div><p>
   La réplication logique démarre en copiant un instantané des données sur la
   base de publication. Une fois cette étape réalisée, les modifications sur la
   base de publication sont envoyées à la base de données abonnée au fil de
   l'eau. La base abonnée applique les modifications sur les données dans
   l'ordre dans lequel les validations ont été effectuées sur la base éditeur de
   manière à ce que la cohérence transactionnelle soit respectée pour les
   publications vis à vis de tous les abonnements.
  </p><p>
   La réplication se construit de façon similaire à la réplication physique en
   flux (<span class="foreignphrase"><em class="foreignphrase">Streaming Replication</em></span>, voir <a class="xref" href="warm-standby.html#STREAMING-REPLICATION" title="27.2.5. Réplication en flux">Section 27.2.5</a>). Ceci est implémenté par les processus
   <span class="quote">« <span class="quote">walsender</span> »</span> et <span class="quote">« <span class="quote">apply</span> »</span>. Le processus walsender
   démarre le décodage logique (décrit dans la section <a class="xref" href="protocol-logical-replication.html" title="55.5. Logical Streaming Replication Protocol">Section 55.5</a>) des fichiers WAL et charge le
   plugin de décodage logique standard (<code class="literal">pgoutput</code>). Ce plugin
   transforme les
   changements lus depuis les fichiers WAL vers le protocole de réplication
   logique (voir <a class="xref" href="protocol-logical-replication.html" title="55.5. Logical Streaming Replication Protocol">Section 55.5</a>) et filtre les
   données en fonction des spécificités des publications. Les données sont
   envoyées au fil de l'eau au processus apply, qui met en relation les données
   vers les tables locales et applique les changements individuels au moment où
   ils sont reçus, dans le bon ordre transactionnel.
  </p><p>
   Le processus apply sur l'instance de la base abonnée fonctionne toujours
   avec le paramètre <a class="link" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE"><code class="varname">session_replication_role</code></a>
   défini à la valeur <code class="literal">replica</code>. Ceci signifie que, par
   défaut, les triggers et règles ne se déclencheront pas sur un abonné. Les
   utilisateurs peuvent choisir en option d'activer les triggers et les règles
   sur une table en utilisant la commande
   <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a>
   et les clauses <code class="literal">ENABLE TRIGGER</code> et <code class="literal">ENABLE
   RULE</code>.
  </p><p>
   Le processus apply de la réplication logique déclenche actuellement des
   triggers de ligne, et non pas des triggers de requêtes. Néanmoins, la
   synchronisation initiale des tables est implémentée comme une commande
   <code class="command">COPY</code>, ce qui peut déclencher les triggers
   <code class="command">INSERT</code> en mode ligne et requête.
  </p></div>

### 31\.7\.1\. Instantané initial { id="LOGICAL-REPLICATION-SNAPSHOT" }

<div class="pgContent"><p>
    Les données initiales présentes dans des tables abonnées sont photographiées
    et copiées dans une instance parallèle qui utilise un type particulier de
    processus apply. Ce processus va créer son propre slot de réplication et
    copier les données existantes. Dès que la copie est terminée, le contenu de
    la table deviendra visible aux autres processus. Une fois les données
    existantes copiées, le processus passe en mode de synchronisation, qui
    assure que la table est amenée vers un état synchronisé avec le processus
    apply principal, ceci en transférant toutes les modifications survenues
    pendant la copie initiale des données, réalisée avec le système de
    réplication logique standard. Lors de cette phase de synchronisation, les
    changements sont appliqués et validés dans le même ordre que sur le
    publieur. Une fois la synchronisation terminée, le contrôle de la
    réplication de la table est rendu au processus apply principal et la
    réplication continue telle quelle.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Le paramètre de publication <code class="literal">publish</code> affecte uniquement
     les opérations DML qui seront répliquées. La synchronisation initiale des
     données ne prend pas ce paramètre en compte lors de la copie des données
     existantes de la table.
    </p></div></div>
