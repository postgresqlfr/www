---
title: "29.13. Mise à jour"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Mise à jour</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-config.html" title="29.12. Paramètres de configuration">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-quick-setup.html" title="29.14. Démarrage rapide">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.12. Paramètres de configuration </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.14. Démarrage rapide</td></tr></table></div></div>

## 29\.13\. Mise à jour { id="LOGICAL-REPLICATION-UPGRADE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-upgrade.html#PREPARE-PUBLISHER-UPGRADES">29.13.1. Préparations pour les mises à jour d'un publieur</a></span></dt><dt><span class="sect2"><a href="logical-replication-upgrade.html#PREPARE-SUBSCRIBER-UPGRADES">29.13.2. Préparations pour les mises à jour d'un abonné</a></span></dt><dt><span class="sect2"><a href="logical-replication-upgrade.html#UPGRADING-LOGICAL-REPLICATION-CLUSTERS">29.13.3. Mettre à jour des clusters de réplication logique</a></span></dt></dl></div><p>
   Les migrations d'<a class="glossterm" href="glossary.html#GLOSSARY-LOGICAL-REPLICATION-CLUSTER"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-LOGICAL-REPLICATION-CLUSTER" title="Instance de réplication logique">instances en réplication
   logique</a></em></a> sont possibles seulement quand tous les membres des
   anciennes instances en réplication logique sont en version 17 ou ultérieur.
  </p></div>

### 29\.13\.1\. Préparations pour les mises à jour d'un publieur { id="PREPARE-PUBLISHER-UPGRADES" }

<div class="pgContent"><p>
    <span class="application">pg_upgrade</span> tente de migrer les slots de
    réplication logique. Ceci aide à éviter le besoin de définir manuellement
    les mêmes slots de réplication sur le nouveau publieur. La migration des
    slots de réplication logique est uniquement prise en compte quand l'ancienne
    instance est de version 17 ou ultérieur. Les slots logiques sur des
    instances de version antérieure à la 17 seront ignorés silencieusement.
   </p><p>
    Avant de commencer à mettre à jour l'instance publieur, assurez-vous que
    l'abonnement est désactivé temporairement en exécutant
    <a class="link" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><code class="command">ALTER SUBSCRIPTION ... DISABLE</code></a>.
    Ré-activez l'abonnement après la mise à jour.
   </p><p>
    Il existe quelques prérequis pour que <span class="application">pg_upgrade</span>
    soit capable de mettre à jour les slots logiques. S'ils ne sont pas
    rencontrés, une erreur sera levée.
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      La nouvelle instance doit avoir
      <a class="link" href="runtime-config-wal.html#GUC-WAL-LEVEL"><code class="varname">wal_level</code></a> à
      <code class="literal">logical</code>.
     </p></li><li class="listitem"><p>
      La nouvelle instance doit avoir
      <a class="link" href="runtime-config-replication.html#GUC-MAX-REPLICATION-SLOTS"><code class="varname">max_replication_slots</code></a>
      configuré à une valeur supérieure ou égale au nombre de slots présents
      sur l'ancienne instance.
     </p></li><li class="listitem"><p>
      Les plugins en sortie référencés par les slots de l'ancienne instance
      doivent être installés dans le nouveau répertoire des exécutables de
      PostgreSQL.
     </p></li><li class="listitem"><p>
      L'ancienne instance a répliqué toutes les transactions et tous les
      messages de décodage logique aux abonnés.
     </p></li><li class="listitem"><p>
      Tous les slots de l'ancienne instance doivent être utilisables, donc
      il ne doit y avoir aucun socle pour lequel
      <a class="link" href="view-pg-replication-slots.html" title="53.20. pg_replication_slots">pg_replication_slots</a>.<code class="structfield">conflicting</code>
      ne vaut pas <code class="literal">true</code>.
     </p></li><li class="listitem"><p>
      La nouvelle instance ne doit pas avoir de slots logiques permanents, donc
      il ne doit y avoir aucun slot pour lequel
      <a class="link" href="view-pg-replication-slots.html" title="53.20. pg_replication_slots">pg_replication_slots</a>.<code class="structfield">temporary</code>
      vaut <code class="literal">false</code>.
     </p></li></ul></div></div>

### 29\.13\.2\. Préparations pour les mises à jour d'un abonné { id="PREPARE-SUBSCRIBER-UPGRADES" }

<div class="pgContent"><p>
    Modifier les <a class="link" href="logical-replication-config.html#LOGICAL-REPLICATION-CONFIG-SUBSCRIBER" title="29.12.2. Abonnés">
    configurations de l'abonné</a> vers le nouvel abonné.
    <span class="application">pg_upgrade</span> tente de migrer les dépendances de
    l'abonnement qui incluent les informations des tables abonnées présentes
    dans le catalogue système <a class="link" href="catalog-pg-subscription-rel.html" title="52.55. pg_subscription_rel">pg_subscription_rel</a> ainsi que
    l'origine de la réplication de l'abonnement. Ceci permet à la réplication
    logique sur le nouvel abonné de continuer à partir de l'endroit où
    l'ancien abonné s'était arrêté. La migration des dépendances de l'abonnement
    est seulement prise en compte quand l'ancienne instance est de version 17 ou
    ultérieure. Les dépendances d'abonnement pour des instances antérieures à
    la version 17 sont ignorées silencieusement.
   </p><p>
    Il existe quelques prérequis pour que <span class="application">pg_upgrade</span>
    soit capable de mettre à jour les abonnements. S'ils ne sont pas rencontrés,
    une erreur sera remontée.
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Toutes les tables de l'abonnement sur l'ancien abonné doivent être dans
      l'état <code class="literal">i</code> (initialisation) ou <code class="literal">r</code>
      (prête). Ceci peut se vérifier en regardant
      le champ <code class="structfield">srsubstate</code> de la vue
      <a class="link" href="catalog-pg-subscription-rel.html" title="52.55. pg_subscription_rel">pg_subscription_rel</a>.
     </p></li><li class="listitem"><p>
      L'entrée de l'origine de réplication correspondant à chacun des
      abonnements doit exister dans l'ancienne instance. Ceci peut se vérifier
      en regardant les catalogues systèmes
      <a class="link" href="catalog-pg-subscription.html" title="52.54. pg_subscription">pg_subscription</a> et
      <a class="link" href="catalog-pg-replication-origin.html" title="52.44. pg_replication_origin">pg_replication_origin</a>.
     </p></li><li class="listitem"><p>
      La nouvelle instance doit avoir le paramètre
      <a class="link" href="runtime-config-replication.html#GUC-MAX-ACTIVE-REPLICATION-ORIGINS"><code class="varname">max_active_replication_origins</code></a>
      configuré à une valeur supérieure ou égale au nombre d'abonnements
      présents dans l'ancienne instance.
     </p></li></ul></div></div>

### 29\.13\.3\. Mettre à jour des clusters de réplication logique { id="UPGRADING-LOGICAL-REPLICATION-CLUSTERS" }

<div class="pgContent"><p>
    Lors de la mise à jour d'un abonné, les opérations en écriture peuvent se
    faire sur le publieur. Ces changements seront répliqués sur l'abonné une
    fois la mise à jour de l'abonné terminé.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les restrictions de la réplication logique s'appliquent aussi aux mises à
     jour d'un cluster de réplication logique. Voir
     <a class="xref" href="logical-replication-restrictions.html" title="29.8. Restrictions">Section 29.8</a> pour plus de détails.
    </p><p>
     Les prérequis d'une mise à jour d'un publieur s'appliquent aussi aux mises
     à jour d'un cluster de réplication logique. Voir
     <a class="xref" href="logical-replication-upgrade.html#PREPARE-PUBLISHER-UPGRADES" title="29.13.1. Préparations pour les mises à jour d'un publieur">Section 29.13.1</a> pour plus de détails.
    </p><p>
     Les prérequis d'une mise à jour d'un abonné s'appliquent aussi aux mises
     à jour d'un cluster de réplication logique. Voir
     <a class="xref" href="logical-replication-upgrade.html#PREPARE-SUBSCRIBER-UPGRADES" title="29.13.2. Préparations pour les mises à jour d'un abonné">Section 29.13.2</a> pour plus de détails.
    </p></div><div class="warning"><h3 class="title">Avertissement</h3><p>
     Mettre à jour un cluster de réplication logique requiert la réalisation
     de plusieurs étapes sur plusieurs nœuds. Comme toutes les opérations ne
     sont pas transactionnelles, l'utilisateur est avisé à réaliser des
     sauvegardes comme décrit dans <a class="xref" href="continuous-archiving.html#BACKUP-BASE-BACKUP" title="25.3.2. Réaliser une sauvegarde de base">Section 25.3.2</a>.
    </p></div><p>
    Les étapes pour mettre à jour des clusters de réplication logique sont
    détaillées ci-dessous :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Suivre les étapes indiquées dans
       <a class="xref" href="logical-replication-upgrade.html#STEPS-TWO-NODE-LOGICAL-REPLICATION-CLUSTER" title="29.13.3.1. Étapes pour mettre à jour un cluster de réplication logique à deux nœuds">Section 29.13.3.1</a> pour mettre
       à jour un cluster de réplication logique à deux nœuds.
      </p></li><li class="listitem"><p>
       Suivre les étapes indiquées dans
       <a class="xref" href="logical-replication-upgrade.html#STEPS-CASCADED-LOGICAL-REPLICATION-CLUSTER" title="29.13.3.2. Étapes pour mettre à jour un cluster de réplication logique en cascade">Section 29.13.3.2</a> pour mettre
       à jour un cluster de réplication logique en cascade.
      </p></li><li class="listitem"><p>
       Suivre les étapes indiquées dans
       <a class="xref" href="logical-replication-upgrade.html#STEPS-TWO-NODE-CIRCULAR-LOGICAL-REPLICATION-CLUSTER" title="29.13.3.3. Étapes pour mettre à jour une instance de réplication logique circulaire à 2 nœuds">Section 29.13.3.3</a>
       pour mettre à jour un cluster de réplication logique circulaire à deux
       nœuds.
      </p></li></ul></div><p>
   </p></div>

#### 29\.13\.3\.1\. Étapes pour mettre à jour un cluster de réplication logique à deux nœuds { id="STEPS-TWO-NODE-LOGICAL-REPLICATION-CLUSTER" }

<div class="pgContent"><p>
      Disons que le publieur est sur <code class="literal">node1</code> et l'abonné est
      sur <code class="literal">node2</code>. L'abonné <code class="literal">node2</code> a un
      abonnement <code class="literal">sub1_node1_node2</code> qui récupère les
      changements de <code class="literal">node1</code>.
     </p><div class="procedure"><ol class="procedure" type="1"><li class="step" id="TWO-NODE-CLUSTER-DISABLE-SUBSCRIPTIONS-NODE2"><p>
        Désactivez tous les abonnements sur <code class="literal">node2</code> qui sont
        récupèrent les changements de <code class="literal">node1</code> en utilisant
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-DISABLE"><code class="command">ALTER SUBSCRIPTION ... DISABLE</code></a>,
        par exemple :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 DISABLE;
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur publieur sur <code class="literal">node1</code>, par exemple :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data1 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data1_upgraded</code> en utilisant
        dans la nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur publieur <code class="literal">node1</code> à la nouvelle
        version requise, par exemple :
</p><pre class="programlisting">
pg_upgrade
        --old-datadir "/opt/PostgreSQL/postgres/17/data1"
        --new-datadir "/opt/PostgreSQL/postgres/18/data1_upgraded"
        --old-bindir "/opt/PostgreSQL/postgres/17/bin"
        --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur publieur mis à jour sur <code class="literal">node1</code>,
        par exemple :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data1_upgraded start -l logfile
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur abonné sur <code class="literal">node2</code>, par
        exemple :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data2 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data2_upgraded</code> en utilisant
        la nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur abonné sur <code class="literal">node2</code> à la
        nouvelle version requise, par exemple :
</p><pre class="programlisting">
pg_upgrade
       --old-datadir "/opt/PostgreSQL/postgres/17/data2"
       --new-datadir "/opt/PostgreSQL/postgres/18/data2_upgraded"
       --old-bindir "/opt/PostgreSQL/postgres/17/bin"
       --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur abonné mis à jour sur <code class="literal">node2</code>, par
        exemple :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data2_upgraded start -l logfile
</pre><p>
       </p></li><li class="step"><p>
        Sur <code class="literal">node2</code>, créez toute table qui a été créé sur le
        serveur publieur mis à jour <code class="literal">node1</code> entre
        <a class="xref" href="logical-replication-upgrade.html#TWO-NODE-CLUSTER-DISABLE-SUBSCRIPTIONS-NODE2" title="Étape 1">Étape 1</a>
        et maintenant :
</p><pre class="programlisting">
/* node2 # */ CREATE TABLE distributors (did integer PRIMARY KEY, name varchar(40));
CREATE TABLE
</pre><p>
       </p></li><li class="step"><p>
        Activez tous les abonnements sur <code class="literal">node2</code> qui récupèrent
        des modifications de <code class="literal">node1</code> en utilisant
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-ENABLE"><code class="command">ALTER SUBSCRIPTION ... ENABLE</code></a>,
        donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 ENABLE;
</pre><p>
       </p></li><li class="step"><p>
        Rafraichissez les publications pour les abonnements de
        <code class="literal">node2</code> en utilisant :
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION"><code class="command">ALTER SUBSCRIPTION ... REFRESH PUBLICATION</code></a>,
        donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 REFRESH PUBLICATION;
</pre><p>
       </p></li></ol></div><div class="note"><h3 class="title">Note</h3><p>
       Dans les étapes décrites ci-dessus, le publieur est tout d'abord mis à
       jour, suivi par l'abonné. Autrement, l'utilisateur peut utiliser des
       étapes similaires pour mettre à jour l'abonné dans un premier temps,
       puis mettre à jour le publieur.
      </p></div></div>

#### 29\.13\.3\.2\. Étapes pour mettre à jour un cluster de réplication logique en cascade { id="STEPS-CASCADED-LOGICAL-REPLICATION-CLUSTER" }

<div class="pgContent"><p>
      Disons que nous avons une configuration de réplication logique en cascade
      du type <code class="literal">node1</code>-&gt;<code class="literal">node2</code>-&gt;<code class="literal">node3</code>.
      Ici <code class="literal">node2</code> est abonné aux modifications de
      <code class="literal">node1</code> et <code class="literal">node3</code> est abonné aux
      modifications de <code class="literal">node2</code>. <code class="literal">node2</code> a
      l'abonnement <code class="literal">sub1_node1_node2</code> pour les modifications de
      <code class="literal">node1</code>. <code class="literal">node3</code> a l'abonnement
      <code class="literal">sub1_node2_node3</code> pour les modifications de
      <code class="literal">node2</code>.
     </p><div class="procedure"><ol class="procedure" type="1"><li class="step" id="CASCADED-CLUSTER-DISABLE-SUB-NODE1-NODE2"><p>
        Désactivez tous les abonnements sur <code class="literal">node2</code> qui
        récupèrent les modifications provenant de <code class="literal">node1</code> en
        utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-DISABLE"><code class="command">ALTER
        SUBSCRIPTION ... DISABLE</code></a>, donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 DISABLE;
ALTER SUBSCRIPTION
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur sur <code class="literal">node1</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data1 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data1_upgraded</code> en utilisant
        la nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur de <code class="literal">node1</code> vers la nouvelle
        version requise, donc :
</p><pre class="programlisting">
pg_upgrade
        --old-datadir "/opt/PostgreSQL/postgres/17/data1"
        --new-datadir "/opt/PostgreSQL/postgres/18/data1_upgraded"
        --old-bindir "/opt/PostgreSQL/postgres/17/bin"
        --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur mis à jour sur <code class="literal">node1</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data1_upgraded start -l logfile
</pre><p>
       </p></li><li class="step" id="CASCADED-CLUSTER-DISABLE-SUB-NODE2-NODE3"><p>
        Désactivez tous les abonnements sur <code class="literal">node3</code> qui
        récupèrent les modifications provenant de <code class="literal">node2</code> en
        utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-DISABLE"><code class="command">ALTER
        SUBSCRIPTION ... DISABLE</code></a>, donc :
</p><pre class="programlisting">
/* node3 # */ ALTER SUBSCRIPTION sub1_node2_node3 DISABLE;
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur sur <code class="literal">node2</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data2 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data2_upgraded</code> en utilisant
        la nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur de <code class="literal">node2</code> vers la nouvelle
        version requise, donc :
</p><pre class="programlisting">
pg_upgrade
        --old-datadir "/opt/PostgreSQL/postgres/17/data2"
        --new-datadir "/opt/PostgreSQL/postgres/18/data2_upgraded"
        --old-bindir "/opt/PostgreSQL/postgres/17/bin"
        --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur mis à jour sur <code class="literal">node2</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data2_upgraded start -l logfile
</pre><p>
       </p></li><li class="step"><p>
        Sur <code class="literal">node2</code>, créez toute table qui a été créée sur le
        publieur mis à jour, donc <code class="literal">node1</code>, entre
        <a class="xref" href="logical-replication-upgrade.html#CASCADED-CLUSTER-DISABLE-SUB-NODE1-NODE2" title="Étape 1">Étape 1</a>
        et maintenant, par exemple :
</p><pre class="programlisting">
/* node2 # */ CREATE TABLE distributors (did integer PRIMARY KEY, name varchar(40));
CREATE TABLE
</pre><p>
       </p></li><li class="step"><p>
        Activez tous les abonnements de <code class="literal">node2</code> qui récupèrent
        les modifications sur <code class="literal">node1</code> en utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-ENABLE"><code class="command">ALTER
        SUBSCRIPTION ... ENABLE</code></a>, donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 ENABLE;
</pre><p>
       </p></li><li class="step"><p>
        Rafraichissez les publications des abonnements de
        <code class="literal">node2</code> en utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION"><code class="command">ALTER
        SUBSCRIPTION ... REFRESH PUBLICATION</code></a>, donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 REFRESH PUBLICATION;
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur sur <code class="literal">node3</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data3 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data3_upgraded</code> en utilisant la
        nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur de <code class="literal">node3</code> vers la nouvelle
        version requise, donc :
</p><pre class="programlisting">
pg_upgrade
        --old-datadir "/opt/PostgreSQL/postgres/17/data3"
        --new-datadir "/opt/PostgreSQL/postgres/18/data3_upgraded"
        --old-bindir "/opt/PostgreSQL/postgres/17/bin"
        --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur mis à jour sur <code class="literal">node3</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data3_upgraded start -l logfile
</pre><p>
       </p></li><li class="step"><p>
        Sur <code class="literal">node3</code>, créez toute table qui a été créée sur le
        serveur <code class="literal">node2</code> entre
        <a class="xref" href="logical-replication-upgrade.html#CASCADED-CLUSTER-DISABLE-SUB-NODE2-NODE3" title="Étape 6">Étape 6</a> et maintenant,
        donc :
</p><pre class="programlisting">
/* node3 # */ CREATE TABLE distributors (did integer PRIMARY KEY, name varchar(40));
CREATE TABLE
</pre><p>
       </p></li><li class="step"><p>
        Activez tous les abonnements sur <code class="literal">node3</code> qui récupèrent
        les modifications provenant de <code class="literal">node2</code> en utilisant
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-ENABLE"><code class="command">ALTER
        SUBSCRIPTION ... ENABLE</code></a>, donc :
</p><pre class="programlisting">
/* node3 # */ ALTER SUBSCRIPTION sub1_node2_node3 ENABLE;
</pre><p>
       </p></li><li class="step"><p>
        Rafraichissez les publications des abonnements de
        <code class="literal">node3</code> en utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION"><code class="command">ALTER
        SUBSCRIPTION ... REFRESH PUBLICATION</code></a>, donc :
</p><pre class="programlisting">
/* node3 # */ ALTER SUBSCRIPTION sub1_node2_node3 REFRESH PUBLICATION;
</pre><p>
       </p></li></ol></div></div>

#### 29\.13\.3\.3\. Étapes pour mettre à jour une instance de réplication logique circulaire à 2 nœuds { id="STEPS-TWO-NODE-CIRCULAR-LOGICAL-REPLICATION-CLUSTER" }

<div class="pgContent"><p>
      Disons que nous avons une configuration de réplication logique circulaire
      avec <code class="literal">node1</code>-&gt;<code class="literal">node2</code> et
      <code class="literal">node2</code>-&gt;<code class="literal">node1</code>. Ici,
      <code class="literal">node2</code> est abonné aux modifications de
      <code class="literal">node1</code> et <code class="literal">node1</code> est abonné aux
      modifications de <code class="literal">node2</code>. <code class="literal">node1</code> a
      l'abonnement <code class="literal">sub1_node2_node1</code> qui récupère les
      modifications de <code class="literal">node2</code>. <code class="literal">node2</code> a
      l'abonnement <code class="literal">sub1_node1_node2</code> qui récupère les
      modifications de <code class="literal">node1</code>.
     </p><div class="procedure"><ol class="procedure" type="1"><li class="step" id="CIRCULAR-CLUSTER-DISABLE-SUB-NODE2"><p>
        Désactivez tous les abonnements sur <code class="literal">node2</code> qui
        récupèrent les modifications provenant de <code class="literal">node1</code> en
        utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-DISABLE"><code class="command">ALTER
        SUBSCRIPTION ... DISABLE</code></a>, donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 DISABLE;
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur sur <code class="literal">node1</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data1 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data1_upgraded</code> en utilisant
        la nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur de <code class="literal">node1</code> vers la nouvelle
        version requise, donc :
</p><pre class="programlisting">
pg_upgrade
        --old-datadir "/opt/PostgreSQL/postgres/17/data1"
        --new-datadir "/opt/PostgreSQL/postgres/18/data1_upgraded"
        --old-bindir "/opt/PostgreSQL/postgres/17/bin"
        --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur mis à jour <code class="literal">node1</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data1_upgraded start -l logfile
</pre><p>
       </p></li><li class="step"><p>
        Activez tous les abonnements sur <code class="literal">node2</code> qui récupèrent
        les modifications provenant de <code class="literal">node1</code> en utilisant
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-ENABLE"><code class="command">ALTER
        SUBSCRIPTION ... ENABLE</code></a>, donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 ENABLE;
</pre><p>
       </p></li><li class="step"><p>
        Sur <code class="literal">node1</code>, créez toute table qui a été créée sur
        <code class="literal">node2</code> entre <a class="xref" href="logical-replication-upgrade.html#CIRCULAR-CLUSTER-DISABLE-SUB-NODE2" title="Étape 1">Étape 1</a>
        et maintenant, par exemple :
</p><pre class="programlisting">
node1=# CREATE TABLE distributors (did integer PRIMARY KEY, name varchar(40));
</pre><p>
       </p></li><li class="step"><p>
        Rafraichissez les publications des abonnements de
        <code class="literal">node1</code> pour copier les données des tables de
        <code class="literal">node2</code> en utilisant
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION"><code class="command">ALTER SUBSCRIPTION ... REFRESH PUBLICATION</code></a>,
        e.g.:
</p><pre class="programlisting">
node1=# ALTER SUBSCRIPTION sub1_node2_node1 REFRESH PUBLICATION;
</pre><p>
       </p></li><li class="step" id="CIRCULAR-CLUSTER-DISABLE-SUB-NODE1"><p>
        Désactivez tous les abonnements sur <code class="literal">node1</code> qui
        récupèrent les modifications dprovenant de <code class="literal">node2</code> en
        utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-DISABLE"><code class="command">ALTER
        SUBSCRIPTION ... DISABLE</code></a>, donc :
</p><pre class="programlisting">
node1=# ALTER SUBSCRIPTION sub1_node2_node1 DISABLE;
</pre><p>
       </p></li><li class="step"><p>
        Arrêtez le serveur sur <code class="literal">node2</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data2 stop
</pre><p>
       </p></li><li class="step"><p>
        Initialisez l'instance <code class="literal">data2_upgraded</code> en utilisant
        la nouvelle version requise.
       </p></li><li class="step"><p>
        Mettez à jour le serveur sur <code class="literal">node2</code> vers la nouvelle
        version requise, donc :
</p><pre class="programlisting">
pg_upgrade
        --old-datadir "/opt/PostgreSQL/postgres/17/data2"
        --new-datadir "/opt/PostgreSQL/postgres/18/data2_upgraded"
        --old-bindir "/opt/PostgreSQL/postgres/17/bin"
        --new-bindir "/opt/PostgreSQL/postgres/18/bin"
</pre><p>
       </p></li><li class="step"><p>
        Démarrez le serveur mis à jour sur <code class="literal">node2</code>, donc :
</p><pre class="programlisting">
pg_ctl -D /opt/PostgreSQL/data2_upgraded start -l logfile
</pre><p>
       </p></li><li class="step"><p>
        Activez tous les abonnements sur <code class="literal">node1</code> qui récupèrent
        les modifications provenant de <code class="literal">node2</code> en utilisant
        <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-ENABLE"><code class="command">ALTER
        SUBSCRIPTION ... ENABLE</code></a>, donc :
</p><pre class="programlisting">
node1=# ALTER SUBSCRIPTION sub1_node2_node1 ENABLE;
</pre><p>
       </p></li><li class="step"><p>
        Sur <code class="literal">node2</code>, créez toute table que a été créée sur le
        serveur mise à jour <code class="literal">node1</code> entre <a class="xref" href="logical-replication-upgrade.html#CIRCULAR-CLUSTER-DISABLE-SUB-NODE1" title="Étape 9">Étape 9</a> et maintenant, donc :
</p><pre class="programlisting">
/* node2 # */ CREATE TABLE distributors (did integer PRIMARY KEY, name varchar(40));
</pre><p>
       </p></li><li class="step"><p>
        Rafraichissez les publications des abonnements de <code class="literal">node2</code>
        pour copier les données des tables du serveur <code class="literal">node1</code>
        en utilisant <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION"><code class="command">ALTER
        SUBSCRIPTION ... REFRESH PUBLICATION</code></a>, donc :
</p><pre class="programlisting">
/* node2 # */ ALTER SUBSCRIPTION sub1_node1_node2 REFRESH PUBLICATION;
</pre><p>
       </p></li></ol></div></div>
