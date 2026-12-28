---
title: "27.1. Outils Unix standard"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="monitoring.html">Superviser l'activité de la base de données</a></span> » <span class="breadcrumb-node">Outils Unix standard</span><div class="supported-versions">Supported Versions: <a href="../18/monitoring-ps.html">18</a> / <strong>17</strong> / <a href="../16/monitoring-ps.html">16</a> / <a href="../15/monitoring-ps.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="monitoring.html" title="Chapitre 27. Superviser l&#x27;activité de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 27. Superviser l&#x27;activité de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="monitoring.html" title="Chapitre 27. Superviser l&#x27;activité de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/monitoring-ps.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="monitoring-stats.html" title="27.2. Le système de statistiques cumulatives">27.2. Le système de statistiques cumulatives <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="monitoring.html" title="Chapitre 27. Superviser l&#x27;activité de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 27. Superviser l&#x27;activité de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="monitoring.html" title="Chapitre 27. Superviser l&#x27;activité de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/monitoring-ps.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="monitoring-stats.html" title="27.2. Le système de statistiques cumulatives">27.2. Le système de statistiques cumulatives <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/monitoring-ps.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/monitoring.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
