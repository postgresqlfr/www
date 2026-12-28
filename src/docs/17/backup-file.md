---
title: "25.2. Sauvegarde de niveau système de fichiers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="backup.html">Sauvegardes et restaurations</a></span> » <span class="breadcrumb-node">Sauvegarde de niveau système de fichiers</span><div class="supported-versions">Supported Versions: <a href="../18/backup-file.html">18</a> / <strong>17</strong> / <a href="../16/backup-file.html">16</a> / <a href="../15/backup-file.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="backup-dump.html" title="25.1. Sauvegarde SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 25.1. Sauvegarde SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="backup.html" title="Chapitre 25. Sauvegardes et restaurations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/backup-file.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="continuous-archiving.html" title="25.3. Archivage continu et récupération d&#x27;un instantané (PITR)">25.3. Archivage continu et récupération d&#x27;un instantané (PITR) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 25\.2\. Sauvegarde de niveau système de fichiers { id="BACKUP-FILE" }

<div class="pgContent"><p>
   Une autre stratégie de sauvegarde consiste à copier les fichiers utilisés
   par <span class="productname">PostgreSQL</span> pour le stockage des données.
   Dans la <a class="xref" href="creating-cluster.html" title="18.2. Créer un groupe de base de données">Section 18.2</a>, l'emplacement de ces fichiers
   est précisé. N'importe quelle méthode de sauvegarde peut être utilisée,
   par exemple :
   </p><pre class="programlisting">tar -cf sauvegarde.tar /usr/local/pgsql/data</pre><p>
  </p><p>
   Cependant, deux restrictions rendent cette méthode peu pratique ou en tout
   cas inférieure à la méthode <span class="application">pg_dump</span>.

   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Le serveur de base de données <span class="emphasis"><em>doit</em></span> être arrêté pour
      obtenir une sauvegarde utilisable. Toutes les demi-mesures, comme la
      suppression des connexions, ne fonctionnent <span class="emphasis"><em>pas</em></span>
      (principalement parce que <code class="command">tar</code> et les outils
      similaires ne font pas une image atomique de l'état du système de
      fichiers, mais aussi à cause du cache disque du serveur). Les
      informations concernant la façon d'arrêter le serveur
      <span class="productname">PostgreSQL</span> se trouvent dans la <a class="xref" href="server-shutdown.html" title="18.5. Arrêter le serveur">Section 18.5</a>.
     </p><p>
      Le serveur doit également être arrêté avant de restaurer les données.
     </p></li><li class="listitem"><p>
      Quiconque s'est aventuré dans les détails de l'organisation de la base
      de données peut être tenté de ne sauvegarder et restaurer que certaines
      tables ou bases de données particulières. Ce n'est
      <span class="emphasis"><em>pas</em></span> utilisable sans les fichiers de validation
      <code class="filename">pg_xact/*</code> qui contiennent l'état de la validation
      de chaque transaction. Un fichier de table n'est utilisable qu'avec
      cette information. Bien entendu, il est impossible de ne restaurer
      qu'une table et les données <code class="filename">pg_xact</code> associées car
      cela rendrait toutes les autres tables du serveur inutilisables. Les
      sauvegardes du système de fichiers fonctionnent, de ce fait, uniquement
      pour les sauvegardes et restaurations complètes d'une instance.
     </p></li></ol></div><p>
  </p><p>
   Une autre approche à la sauvegarde du système de fichiers consiste à
   réaliser une <span class="quote">« <span class="quote">image cohérente</span> »</span>
   (<span class="foreignphrase"><em class="foreignphrase">consistent snapshot</em></span>) du répertoire des
   données. Il faut pour cela que le système de fichiers supporte cette
   fonctionnalité (et que l'administrateur fasse confiance à cette
   technologie). La procédure typique consiste à réaliser une <span class="quote">« <span class="quote">image
   gelée</span> »</span>(<span class="foreignphrase"><em class="foreignphrase">frozen snapshot</em></span>) du volume
   contenant la base de données et ensuite de copier entièrement le
   répertoire de données(pas seulement quelques parties, voir plus haut) de
   l'image sur un périphérique de sauvegarde, puis de libérer l'image gelée.
   Ceci fonctionne même si le serveur de la base de données est en cours
   d'exécution. Néanmoins, une telle sauvegarde copie les fichiers de la base
   de données dans un état où le serveur n'est pas correctement arrêté ;
   du coup, au lancement du serveur à partir des données sauvegardées,
   PostgreSQL peut penser que le serveur s'est arrêté brutalement et rejouer
   les journaux de transactions. Ce n'est pas un problème, mais il faut en
   être conscient (et s'assurer d'inclure les journaux de transactions dans
   la sauvegarde). Vous pouvez réaliser un <code class="command">CHECKPOINT</code>
   avant de prendre la sauvegarde pour réduire le temps de restauration.
  </p><p>
   Si la base de données est répartie sur plusieurs systèmes de fichiers, il
   n'est peut-être pas possible d'obtenir des images gelées exactement
   simultanées de tous les disques. Si les fichiers de données et les
   journaux de transactions se trouvent sur des disques différents, par
   exemple, ou si les tablespaces sont sur des systèmes de fichiers
   différents, une sauvegarde par image n'est probablement pas utilisable
   parce que ces dernières <span class="emphasis"><em>doivent</em></span> être simultanées. La
   documentation du système de fichiers doit être étudiée avec attention
   avant de faire confiance à la technique d'images cohérentes dans de telles
   situations.
  </p><p>
   S'il n'est pas possible d'obtenir des images simultanées, il est toujours
   possible d'éteindre le serveur de bases de données suffisamment longtemps
   pour établir toutes les images gelées. Une autre possibilité est de faire
   une sauvegarde de la base en archivage continu
   (<a class="xref" href="continuous-archiving.html#BACKUP-BASE-BACKUP" title="25.3.2. Réaliser une sauvegarde de base">Section 25.3.2</a>) parce que ces sauvegardes ne sont
   pas sensibles aux modifications des fichiers pendant la sauvegarde. Cela
   n'impose d'activer l'archivage en continu que pendant la période de
   sauvegarde ; la restauration est faite en utilisant la restauration
   d'archive en ligne(<a class="xref" href="continuous-archiving.html#BACKUP-PITR-RECOVERY" title="25.3.5. Restauration à partir d'un archivage continu">Section 25.3.5</a>).
  </p><p>
   Une autre option consiste à utiliser <span class="application">rsync</span> pour
   réaliser une sauvegarde du système de fichiers. Ceci se fait tout d'abord
   en lançant <span class="application">rsync</span> alors que le serveur de bases
   de données est en cours d'exécution, puis en arrêtant le serveur juste
   assez longtemps pour lancer <code class="command">rsync --checksum</code> une
   deuxième fois (<code class="option">--checksum</code> est nécessaire car
   <code class="command">rsync</code> n'a une granularité que d'une seconde quand il
   teste par horodatage de modification). Le deuxième
   <span class="application">rsync</span> est beaucoup plus rapide que le premier
   car il a relativement peu de données à transférer et le résultat final est
   cohérent, le serveur étant arrêté. Cette méthode permet de réaliser une
   sauvegarde du système de fichiers avec un arrêt minimal.
  </p><p>
   Une sauvegarde des fichiers de données va être généralement plus
   volumineuse qu'une sauvegarde SQL. (<span class="application">pg_dump</span> ne
   sauvegarde pas le contenu des index, mais la commande pour les recréer).
   Cependant, une sauvegarde des fichiers de données peut être plus rapide.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="backup-dump.html" title="25.1. Sauvegarde SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 25.1. Sauvegarde SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="backup.html" title="Chapitre 25. Sauvegardes et restaurations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/backup-file.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="continuous-archiving.html" title="25.3. Archivage continu et récupération d&#x27;un instantané (PITR)">25.3. Archivage continu et récupération d&#x27;un instantané (PITR) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/backup-file.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/backup.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
