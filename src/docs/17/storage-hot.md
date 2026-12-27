---
title: "65.7. Heap-Only Tuples (HOT)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Heap-Only Tuples (<acronym class="acronym">HOT</acronym>)</span><div class="supported-versions">Supported Versions: <a href="../18/storage-hot.html">18</a> / <strong>17</strong> / <a href="../16/storage-hot.html">16</a> / <a href="../15/storage-hot.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="storage-page-layout.html" title="65.6. Emplacement des pages de la base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="storage.html" title="Chapitre 65. Stockage physique de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="transactions.html" title="Chapitre 66. Traitement des transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">65.6. Emplacement des pages de la base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 66. Traitement des transactions</td></tr></table></div></div>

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
 </p></div>
