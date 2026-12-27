---
title: "27.1. Outils Unix standard"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="monitoring.html">Superviser l'activité de la base de données</a></span> » <span class="breadcrumb-node">Outils Unix standard</span><div class="supported-versions">Supported Versions: <a href="../18/monitoring-ps.html">18</a> / <strong>17</strong> / <a href="../16/monitoring-ps.html">16</a> / <a href="../15/monitoring-ps.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="monitoring.html" title="Chapitre 27. Superviser l'activité de la base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="monitoring.html" title="Chapitre 27. Superviser l'activité de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="monitoring-stats.html" title="27.2. Le système de statistiques cumulatives">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 27. Superviser l'activité de la base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 27.2. Le système de statistiques cumulatives</td></tr></table></div></div>

## 27\.1\. Outils Unix standard { id="MONITORING-PS" }

<div class="pgContent"><a id="id-1.6.14.6.2" class="indexterm"></a><p>
   Sur la plupart des plateformes Unix, <span class="productname">PostgreSQL</span>
   modifie son titre de commande reporté par <code class="command">ps</code> de façon à
   ce que les processus serveur individuels puissent être rapidement
   identifiés. Voici un affichage d'exemple :

   </p><pre class="screen">$ ps auxww | grep ^postgres
postgres  15551  0.0  0.1  57536  7132 pts/0    S    18:02   0:00 postgres -i
postgres  15554  0.0  0.0  57536  1184 ?        Ss   18:02   0:00 postgres: background writer
postgres  15555  0.0  0.0  57536   916 ?        Ss   18:02   0:00 postgres: checkpointer
postgres  15556  0.0  0.0  57536   916 ?        Ss   18:02   0:00 postgres: walwriter
postgres  15557  0.0  0.0  58504  2244 ?        Ss   18:02   0:00 postgres: autovacuum launcher
postgres  15582  0.0  0.0  58772  3080 ?        Ss   18:04   0:00 postgres: joe runbug 127.0.0.1 idle
postgres  15606  0.0  0.0  58772  3052 ?        Ss   18:07   0:00 postgres: tgl regression [local] SELECT waiting
postgres  15610  0.0  0.0  58772  3056 ?        Ss   18:07   0:00 postgres: tgl regression [local] idle in transaction
   </pre><p>

   (L'appel approprié de <code class="command">ps</code> varie suivant les différentes
   plateformes, de même que les détails affichés. Cet exemple est tiré d'un
   système Linux récent.) Le premier processus affiché ici est le processus
   serveur primaire. Les arguments affichés pour cette commande sont les
   mêmes qu'à son lancement. Les quatre processus suivants sont des processus
   en tâche de fond lancés automatiquement par le processus primaire
   (le processus <span class="quote">« <span class="quote">autovacuum launcher</span> »</span> ne sera pas présent si
   vous avez configuré le système pour qu'il n'exécute pas l'autovacuum).
   Chacun des autres processus est un processus serveur gérant une connexion
   cliente. Tous ces processus restants initialisent l'affichage de la ligne
   de commande sous la forme :

   </p><pre class="screen">postgres: <em class="replaceable"><code>utilisateur</code></em> <em class="replaceable"><code>base_de_données</code></em> <em class="replaceable"><code>hôte</code></em> <em class="replaceable"><code>activité</code></em></pre><p>

   L'utilisateur, la base de données et les éléments de l'hôte(client) restent
   identiques pendant toute la vie de connexion du client mais, l'indicateur
   d'activité change. L'activité pourrait être <code class="literal">idle</code>
   (c'est-à-dire en attente d'une commande du client), <code class="literal">idle in
   transaction</code> (en attente du client à l'intérieur d'un bloc de
   <code class="command">BEGIN</code>/<code class="command">COMMIT</code>) ou un nom de commande
   du type <code class="literal">SELECT</code>. De plus, <code class="literal">waiting</code> est
   ajouté si le processus serveur est en attente d'un verrou détenu par une
   autre session. Dans l'exemple ci-dessus, nous pouvons supposer que le
   processus 15606 attend que le processus 15610 finisse sa transaction, et
   par conséquent libère un verrou (le processus 15610 doit être celui qui
   bloque car il n'y a aucune autre session active. Dans des cas plus
   compliqués, il serait nécessaire de regarder dans la vue système <a class="link" href="view-pg-locks.html" title="52.12. pg_locks"><code class="structname">pg_locks</code></a> pour
   déterminer qui est en train de bloquer qui.)
  </p><p>
   Si <a class="xref" href="runtime-config-logging.html#GUC-CLUSTER-NAME">cluster_name</a> a été configuré, le nom de l'instance
   figurera également dans la sortie :
   </p><pre class="screen">
$ psql -c 'SHOW cluster_name'
 cluster_name
--------------
 server1
(1 row)

$ ps aux|grep server1
postgres   27093  0.0  0.0  30096  2752 ?        Ss   11:34   0:00 postgres: server1: background writer
...
   </pre><p>
  </p><p>
   Si vous avez désactivé <a class="xref" href="runtime-config-logging.html#GUC-UPDATE-PROCESS-TITLE">update_process_title</a>, alors
   l'indicateur d'activité n'est pas mis à jour ; le titre du processus
   est configuré une seule fois quand un nouveau processus est lancé. Sur
   certaines plateformes, ceci permet d'économiser du temps. Sur d'autres,
   cette économie est insignifiante.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    <span class="productname">Solaris</span> requiert une gestion particulière. Vous
    devez utiliser <code class="command">/usr/ucb/ps</code> plutôt que
    <code class="command">/bin/ps</code>. Vous devez aussi utiliser deux options
    <code class="option">w</code> et non pas seulement une. En plus, votre appel
    original de la commande <code class="command">postgres</code> doit avoir un
    affichage de statut dans <code class="command">ps</code> plus petit que celui
    fourni par les autres processus serveur. Vous devez donc faire ces trois
    opérations sinon l'affichage de <code class="command">ps</code> pour chaque
    processus serveur sera la ligne de commande originale de
    <code class="command">postgres</code>.
   </p></div></div>
