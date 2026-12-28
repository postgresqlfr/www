---
title: "30.3. Write-Ahead Logging (WAL)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="wal.html">Fiabilité et journaux de transaction</a></span> » <span class="breadcrumb-node">Write-Ahead Logging (<acronym class="acronym">WAL</acronym>)</span><div class="supported-versions">Supported Versions: <a href="../18/wal-intro.html">18</a> / <a href="../17/wal-intro.html">17</a> / <strong>16</strong> / <a href="../15/wal-intro.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="checksums.html" title="30.2. Sommes de contrôle pour les données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 30.2. Sommes de contrôle pour les données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/wal-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="wal-async-commit.html" title="30.4. Validation asynchrone (Asynchronous Commit)">30.4. Validation asynchrone (Asynchronous Commit) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 30\.3\. Write\-Ahead Logging (<acronym class="acronym">WAL</acronym>) { id="WAL-INTRO" }

<div class="pgContent"><a id="id-1.6.17.5.2" class="indexterm"></a><a id="id-1.6.17.5.3" class="indexterm"></a><p>
   <em class="firstterm">Write-Ahead Logging</em> (ou <acronym class="acronym">WAL</acronym>,
   pour « écriture de journaux en amont »)
   est une méthode courante pour garantir l'intégrité des
   données. Une description détaillée peut être trouvée dans la plupart
   des livres sur le traitement transactionnel, sinon tous.
   En résumé, le concept central
   du <acronym class="acronym">WAL</acronym> est de ne modifier les fichiers de
   données (donc les tables et les index) qu'après que les changements
   ont été journalisés,
   c'est-à-dire qu'après que les enregistrements décrivant ces changements
   ont été écrits sur du stockage permanent.
   Si nous suivons cette procédure, nous n'avons
   pas besoin d'écrire les pages de données vers le disque à chaque
   validation de transaction car nous savons que, dans l'éventualité
   d'une défaillance, nous serons capables de récupérer la base de
   données en utilisant le journal : chaque changement qui n'a pas été
   appliqué aux pages de données peut être ré-exécuté depuis les
   enregistrements du journal. (Ceci est une récupération
   <span class="foreignphrase"><em class="foreignphrase">roll-forward</em></span>,
   aussi connue sous le nom de REDO).
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Comme les journaux de transactions permettent de restaurer le contenu des
    fichiers de base de données après un arrêt brutal, un système de
    fichiers journalisé n'est pas nécessaire pour stocker avec fiabilité
    les fichiers de données ou les journaux de transactions.
    En fait, le
    surcroît de travail lié à la journalisation peut réduire les performances,
    tout spécialement si la journalisation cause l'écriture des
    <span class="emphasis"><em>données</em></span> sur disque.
    Heureusement, l'écriture des données lors de la journalisation
    peut souvent être désactivée avec une option de montage du système de
    fichiers, par exemple <code class="literal">data=writeback</code> sur un système de
    fichiers Linux ext3. Par contre, les systèmes de fichiers journalisés
    accélèrent le redémarrage après un arrêt brutal.
   </p></div><p>
   Utiliser les journaux de transactions permet de réduire de façon
   significative le nombre d'écritures sur le disque : seul le journal
   a besoin d'être écrit sur le disque pour garantir qu'une
   transaction a été validée, il n'y a pas besoin d'écrire dans chaque fichier de
   données modifié par la transaction. Ce journal est écrit séquentiellement,
   ainsi le coût de vidage sur disque du journal est largement moindre
   que le coût d'écriture des pages de données.
   Ceci est tout spécialement vrai pour
   les serveurs gérant beaucoup de petites transactions touchant différentes
   parties du stockage de données. De plus, quand le serveur traite beaucoup de
   petites transactions en parallèle, un <code class="function">fsync</code> du
   journal des transactions peut suffire pour enregistrer plusieurs
   transactions.
  </p><p>
   Les journaux de transactions rendent possible le support de sauvegarde
   en ligne et de récupération à un moment donné dans le temps,
   comme décrit dans la <a class="xref" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)">Section 26.3</a>.
   En archivant les journaux de transaction,
   nous permettons un retour à tout instant couvert par les données
   disponibles dans les journaux de transaction : nous installons
   simplement une ancienne sauvegarde physique de la base de données et nous
   rejouons les journaux de transactions jusqu'au moment désiré. Qui plus est,
   la sauvegarde physique n'a pas besoin d'être une image instantanée de
   l'état de la base de données  --  si elle a été faite pendant une
   longue période de temps, alors rejouer les journaux de transactions pour
   cette période corrigera toute incohérence interne.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="checksums.html" title="30.2. Sommes de contrôle pour les données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 30.2. Sommes de contrôle pour les données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/wal-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="wal-async-commit.html" title="30.4. Validation asynchrone (Asynchronous Commit)">30.4. Validation asynchrone (Asynchronous Commit) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/wal-intro.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/wal.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
