---
title: "65.7. Heap-Only Tuples (HOT)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Heap-Only Tuples (<acronym class="acronym">HOT</acronym>)</span><div class="supported-versions">Supported Versions: <a href="../18/storage-hot.html">18</a> / <strong>17</strong> / <a href="../16/storage-hot.html">16</a> / <a href="../15/storage-hot.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="storage-page-layout.html" title="65.6. Emplacement des pages de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 65.6. Emplacement des pages de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="storage.html" title="Chapitre 65. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/storage-hot.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="transactions.html" title="Chapitre 66. Traitement des transactions">Chapitre 66. Traitement des transactions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 65\.7\. Heap\-Only Tuples (<acronym class="acronym">HOT</acronym>) { id="STORAGE-HOT" }

<div class="pgContent"><p>
  Pour permettre une haute concurrence, <span class="productname">PostgreSQL</span>
  utilise un <a class="link" href="mvcc-intro.html" title="13.1. Introduction">système connu sous l'acronyme
  <acronym class="acronym">MVCC</acronym></a> pour enregistrer les lignes. Néanmoins,
  <acronym class="acronym">MVCC</acronym> a quelques inconvénients pour les requêtes de mise à
  jour. Notamment, les mises à jour nécessitent que des nouvelles versions de
  lignes soient ajoutées aux tables. Ceci peut aussi nécessiter l'ajout de
  nouveaux enregistrements dans les index pour chaque ligne mise à jour, et la
  suppression des anciennes versions de lignes et de leurs enregistrements dans
  les index peut être coûteuse.
 </p><p>
  Pour aider à réduire la surcharge des mises à jour,
  <span class="productname">PostgreSQL</span> dispose d'une optimisation appelée
  heap-only tuples (<acronym class="acronym">HOT</acronym>). Cette optimisation est possible
  quand :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     La mise à jour ne modifie aucune colonne références par les index de la
     table, sans inclure les index par résumé. La seule méthode d'indexation
     par résumé disponible dans <span class="productname">PostgreSQL</span> est
     <a class="link" href="brin.html" title="64.5. Index BRIN">BRIN</a>.
    </p></li><li class="listitem"><p>
     Il y a suffisamment d'espace libre dans le bloc contenant l'ancienne ligne
     pour y enregistrer la nouvelle ligne.
    </p></li></ul></div><p>

  Dans de tels cas, <span class="foreignphrase"><em class="foreignphrase">heap-only tuples</em></span> fournit
  deux optimisations :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Les nouveaux enregistrements dans les index ne sont pas nécessaires
     pour représenter les lignes mises à jour. Cependant, les index par
     résumé pourraient avoir besoin d'être mis à jour.
    </p></li><li class="listitem"><p>
     Quand une ligne est mise à jour plusieurs fois, les versions de ligne
     autres que la plus ancienne et la plus récente peuvent être complètement
     supprimées lors d'opérations standards comme <code class="command">SELECT</code>,
     plutôt que d'attendre une opération de nettoyage périodique.
     (Les index font toujours référence à l'<a class="link" href="storage-page-layout.html" title="65.6. Emplacement des pages de la base de données">identifiant de l'élément du bloc</a>
     correspondant à la version originale de la ligne. Les données de la ligne
     associées avec cette version de ligne sont supprimées et son identifiant
     de ligne est converti en redirection pointant vers la version la plus
     ancienne toujours visible à au moins une transaction. Les versions
     de ligne intermédiaites qui ne sont plus visibles par qui que ce soit
     sont complètement supprimées, et les identifiants d'élément de bloc
     associés sont disponibles pour une réutilisation.)
    </p></li></ul></div><p>
 </p><p>
  Vous pouvez augmenter la possibilité d'avoir suffisamment
  d'espace dans les blocs pour les mises à jour <acronym class="acronym">HOT</acronym> en
  diminuant la valeur du paramètre <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="literal">fillfactor</code></a> d'une table.
  Si vous ne le faites pas, les mises à jour <acronym class="acronym">HOT</acronym> se feront
  tout de même parce que les nouvelles lignes iront naturellement vers de
  nouveaux blocs et des blocs existants avec suffisamment d'espace ligne pour
  les nouvelles versions de lignes. La vue système <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-ALL-TABLES-VIEW" title="27.2.19. pg_stat_all_tables">pg_stat_all_tables</a> permet
  de superviser l'occurrence des mises à jour HOT et non HOT.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="storage-page-layout.html" title="65.6. Emplacement des pages de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 65.6. Emplacement des pages de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="storage.html" title="Chapitre 65. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/storage-hot.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="transactions.html" title="Chapitre 66. Traitement des transactions">Chapitre 66. Traitement des transactions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/storage-hot.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/storage.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
