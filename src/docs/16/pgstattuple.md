---
title: "F.33. pgstattuple -- obtenir des statistiques au niveau ligne"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pgstattuple  --  obtenir des statistiques au niveau ligne</span><div class="supported-versions">Supported Versions: <a href="../18/pgstattuple.html">18</a> / <a href="../17/pgstattuple.html">17</a> / <strong>16</strong> / <a href="../15/pgstattuple.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgstatstatements.html" title="F.32. pg_stat_statements  --  récupérer les statistiques de planification
  et d&#x27;exécution de requêtes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.32. pg_stat_statements  --  récupérer les statistiques de planification
  et d&#x27;exécution de requêtes SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/pgstattuple.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgsurgery.html" title="F.34. pg_surgery  --  réaliser des opérations bas niveau sur les données
  des relations">F.34. pg_surgery  --  réaliser des opérations bas niveau sur les données
  des relations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.33\. pgstattuple \-\- obtenir des statistiques au niveau ligne { id="PGSTATTUPLE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgstattuple.html#PGSTATTUPLE-FUNCS">F.33.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgstattuple.html#PGSTATTUPLE-AUTHORS">F.33.2. Auteurs</a></span></dt></dl></div><p>
  Le module <code class="filename">pgstattuple</code> fournit plusieurs fonctions pour
  obtenir des statistiques au niveau ligne.
 </p><p>
  Comme ces fonctions renvoient des informations détaillées au niveau page,
  l'accès est restreint par défaut. Par défaut, seul le rôle
  <code class="literal">pg_stat_scan_tables</code> a le droit
  <code class="literal">EXECUTE</code>. Bien sûr, les superutilisateurs contournent
  cette restriction. Après l'installation de l'extension, les utilisateurs
  peuvent exécuter des commandes <code class="command">GRANT</code> pour modifier les
  droits sur les fonctions, pour permettre à d'autres rôles de les exécuter.
  Néanmoins, il serait préférable d'ajouter ces utilisateurs au rôle
  <code class="literal">pg_stat_scan_tables</code>.
 </p></div>

### F\.33\.1\. Fonctions { id="PGSTATTUPLE-FUNCS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">pgstattuple(regclass) returns record</code>
     <a id="id-1.11.7.44.4.2.1.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="function">pgstattuple</code> renvoie la longueur physique d'une
      relation, le pourcentage des lignes <span class="quote">« <span class="quote">mortes</span> »</span>, et d'autres
      informations. Ceci peut aider les utilisateurs à déterminer si une
      opération de VACUUM est nécessaire. L'argument est le nom de la relation
      cible (qui peut être qualifié par le nom du schéma) ou l'OID.
      Par exemple :
      </p><pre class="programlisting">
test=&gt; SELECT * FROM pgstattuple('pg_catalog.pg_proc');
-[ RECORD 1 ]------+-------
table_len          | 458752
tuple_count        | 1470
tuple_len          | 438896
tuple_percent      | 95.67
dead_tuple_count   | 11
dead_tuple_len     | 3157
dead_tuple_percent | 0.69
free_space         | 8932
free_percent       | 1.95
      </pre><p>
      Les colonnes en sortie sont décrites dans <a class="xref" href="pgstattuple.html#PGSTATTUPLE-COLUMNS" title="Tableau F.24. Colonnes de pgstattuple">Tableau F.24</a>.
     </p><div class="table" id="PGSTATTUPLE-COLUMNS"><p class="title"><strong>Tableau F.24. Colonnes de <code class="function">pgstattuple</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pgstattuple" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Colonne</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="structfield">table_len</code></td><td><code class="type">bigint</code></td><td>Longueur physique de la relation en octets</td></tr><tr><td><code class="structfield">tuple_count</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes vivantes</td></tr><tr><td><code class="structfield">tuple_len</code></td><td><code class="type">bigint</code></td><td>Longueur totale des lignes vivantes en octets</td></tr><tr><td><code class="structfield">tuple_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage des lignes vivantes</td></tr><tr><td><code class="structfield">dead_tuple_count</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes mortes</td></tr><tr><td><code class="structfield">dead_tuple_len</code></td><td><code class="type">bigint</code></td><td>Longueur totale des lignes mortes en octets</td></tr><tr><td><code class="structfield">dead_tuple_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage des lignes mortes</td></tr><tr><td><code class="structfield">free_space</code></td><td><code class="type">bigint</code></td><td>Espace libre total en octets</td></tr><tr><td><code class="structfield">free_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage de l'espace libre</td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
       La valeur de la colonne <code class="literal">table_len</code> sera toujours
       supérieure à la somme des colonnes <code class="literal">tuple_len</code>,
       <code class="literal">dead_tuple_len</code> et <code class="literal">free_space</code>. La
       différence correspond aux données systèmes comme la table de pointeurs
       vers les lignes (une table par bloc) et aux octets d'alignements
       permettant de s'assurer que les lignes sont correctement alignées.
      </p></div><p>
      <code class="function">pgstattuple</code> acquiert seulement un verrou en lecture
      sur la relation. Les résultats ne reflètent donc pas une image
      instantanée, des mises à jour en parallèle pouvant en effet les affecter.
     </p><p>
      <code class="function">pgstattuple</code> juge qu'une ligne est
      <span class="quote">« <span class="quote">morte</span> »</span> si <code class="function">HeapTupleSatisfiesDirty</code> renvoie
      false.
     </p></dd><dt><span class="term">
     <code class="function">pgstattuple(text) returns record</code>
     <a id="id-1.11.7.44.4.2.2.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Identique à <code class="function">pgstattuple(regclass)</code>, sauf que la relation
      cible est désignée en tant que TEXT.  Cette fonction est conservée pour
      raison de compatibilité ascendante, et sera dépréciée dans une prochaine
      version.
     </p></dd><dt><span class="term">
     <code class="function">pgstatindex(regclass) returns record</code>
     <a id="id-1.11.7.44.4.2.3.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      <code class="function">pgstatindex</code> renvoie un enregistrement affichant des
      informations sur un index B-Tree. Par exemple :
     </p><pre class="programlisting">
test=&gt; SELECT * FROM pgstatindex('pg_cast_oid_index');
-[ RECORD 1 ]------+------
version            | 2
tree_level         | 0
index_size         | 16384
root_block_no      | 1
internal_pages     | 0
leaf_pages         | 1
empty_pages        | 0
deleted_pages      | 0
avg_leaf_density   | 54.27
leaf_fragmentation | 0
     </pre><p>
      En voici les colonnes :
     </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Colonne</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="structfield">version</code></td><td><code class="type">integer</code></td><td>Numéro de version du B-tree</td></tr><tr><td><code class="structfield">tree_level</code></td><td><code class="type">integer</code></td><td>Niveau de l'arbre pour la page racine</td></tr><tr><td><code class="structfield">index_size</code></td><td><code class="type">bigint</code></td><td>Taille totale de l'index en octets</td></tr><tr><td><code class="structfield">root_block_no</code></td><td><code class="type">bigint</code></td><td>Emplacement du bloc racine (0 si aucun)</td></tr><tr><td><code class="structfield">internal_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages <span class="quote">« <span class="quote">internes</span> »</span> (niveau
          supérieur)</td></tr><tr><td><code class="structfield">leaf_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages feuilles</td></tr><tr><td><code class="structfield">empty_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages vides</td></tr><tr><td><code class="structfield">deleted_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages supprimées</td></tr><tr><td><code class="structfield">avg_leaf_density</code></td><td><code class="type">float8</code></td><td>Densité moyenne des pages feuilles</td></tr><tr><td><code class="structfield">leaf_fragmentation</code></td><td><code class="type">float8</code></td><td>Fragmentation des pages feuilles</td></tr></tbody></table></div><p>
      L'information <code class="literal">index_size</code> rapportée correspondra
      normalement à un bloc de plus que ce qui est indiqué par la formule
      <code class="literal">internal_pages + leaf_pages + empty_pages + deleted_pages</code>
      car elle inclut aussi le bloc de méta-données de l'index.
     </p><p>
      Comme pour <code class="function">pgstattuple</code>, les résultats sont
      accumulés page par page, et ne représentent pas forcément une image
      instantanée de l'index complet.
     </p></dd><dt><span class="term">
     <code class="function">pgstatindex(text) returns record</code>
    </span></dt><dd><p>
      Identique à <code class="function">pgstatindex(regclass)</code>, sauf que l'index
      cible est spécifié en tant que TEXT.  Cette fonction est conservée pour
      raison de compatibilité ascendante, et sera dépréciée dans une prochaine
      version.
     </p></dd><dt><span class="term">
     <a id="id-1.11.7.44.4.2.5.1.1" class="indexterm"></a>
     <code class="function">pgstatginindex(regclass) returns record</code>
    </span></dt><dd><p>
      <code class="function">pgstatginindex</code> renvoie un enregistrement montrant
      les informations sur un index GIN. Par exemple :
      </p><pre class="programlisting">
test=&gt; SELECT * FROM pgstatginindex('test_gin_index');
-[ RECORD 1 ]--+--
version        | 1
pending_pages  | 0
pending_tuples | 0
      </pre><p>
     </p><p>
      Les colonnes en sortie sont :

      </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Colonne</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="structfield">version</code></td><td><code class="type">integer</code></td><td>Numéro de version GIN</td></tr><tr><td><code class="structfield">pending_pages</code></td><td><code class="type">integer</code></td><td>Nombre de pages dans la liste en attente</td></tr><tr><td><code class="structfield">pending_tuples</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes dans la liste en attente</td></tr></tbody></table></div><p>
     </p></dd><dt><span class="term">
     <a id="id-1.11.7.44.4.2.6.1.1" class="indexterm"></a>
     <code class="function">pgstathashindex(regclass) returns record</code>
    </span></dt><dd><p>
      <code class="function">pgstathashindex</code> retourne un enregistrement montrant
      des informations à propos d'un index HASH. Par exemple :
      </p><pre class="programlisting">
test=&gt; select * from pgstathashindex('con_hash_index');
-[ RECORD 1 ]--+-----------------
version        | 4
bucket_pages   | 33081
overflow_pages | 0
bitmap_pages   | 1
unused_pages   | 32455
live_items     | 10204006
dead_items     | 0
free_percent   | 61.8005949100872
      </pre><p>
     </p><p>
      Les colonnes en sortie sont :

      </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Colonne</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="structfield">version</code></td><td><code class="type">integer</code></td><td>Numéro de version de HASH</td></tr><tr><td><code class="structfield">bucket_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages bucket</td></tr><tr><td><code class="structfield">overflow_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages overflow</td></tr><tr><td><code class="structfield">bitmap_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages bitmap</td></tr><tr><td><code class="structfield">unused_pages</code></td><td><code class="type">bigint</code></td><td>Nombre de pages inutilisées</td></tr><tr><td><code class="structfield">live_items</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes vivantes</td></tr><tr><td><code class="structfield">dead_tuples</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes mortes</td></tr><tr><td><code class="structfield">free_percent</code></td><td><code class="type">float</code></td><td>Pourcentage d'espace libre</td></tr></tbody></table></div><p>
     </p></dd><dt><span class="term">
     <a id="id-1.11.7.44.4.2.7.1.1" class="indexterm"></a>
     <code class="function">pg_relpages(regclass) returns bigint</code>
    </span></dt><dd><p>
      <code class="function">pg_relpages</code> renvoie le nombre de pages dans la
      relation.
     </p></dd><dt><span class="term">
     <code class="function">pg_relpages(text) returns bigint</code>
    </span></dt><dd><p>
      Identique à <code class="function">pg_relpages(regclass)</code>, sauf que la
      relation cible est spécifiée en tant que TEXT. Cette fonction est
      conservée pour raison de compatibilité ascendante, et sera
      dépréciée dans une prochaine version.
     </p></dd><dt><span class="term">
     <a id="id-1.11.7.44.4.2.9.1.1" class="indexterm"></a>
     <code class="function">pgstattuple_approx(regclass) returns record</code>
    </span></dt><dd><p>
      <code class="function">pgstattuple_approx</code> est une alternative
      plus rapide à <code class="function">pgstattuple</code> qui retourne des
      estimations.
      L'argument est le nom ou l'OID de la relation visée.
      Par exemple :
      </p><pre class="programlisting">
test=&gt; SELECT * FROM pgstattuple_approx('pg_catalog.pg_proc'::regclass);
-[ RECORD 1 ]--------+-------
table_len            | 573440
scanned_percent      | 2
approx_tuple_count   | 2740
approx_tuple_len     | 561210
approx_tuple_percent | 97.87
dead_tuple_count     | 0
dead_tuple_len       | 0
dead_tuple_percent   | 0
approx_free_space    | 11996
approx_free_percent  | 2.09
      </pre><p>
      Les colonnes en sortie sont décrites dans <a class="xref" href="pgstattuple.html#PGSTATAPPROX-COLUMNS" title="Tableau F.25. Colonnes de pgstattuple_approx">Tableau F.25</a>.
     </p><p>
      Alors que <code class="function">pgstattuple</code> effectue toujours un
      parcours séquentiel complet de la table et renvoie un décompte
      exact des lignes vivantes et supprimées (et de leur taille) ainsi
      que de l'espace libre, <code class="function">pgstattuple_approx</code> essaie
      d'éviter un parcours séquentiel complet et retourne un décompte
      exact des lignes supprimées avec une approximation du nombre de
      lignes et de la taille des lignes vivantes et de l'espace libre.
     </p><p>
      Il réalise ceci en sautant les pages qui n'ont que des lignes
      visibles selon la carte de visibilité (si une page a son bit
      positionné dans la carte de visibilité, elle est considérée
      comme ne possédant pas de lignes supprimées). Pour ces pages, il
      déduit l'espace libre correspondant à partir de la carte des
      espaces libres, et suppose que le reste de la page est occupé
      par des lignes vivantes.
     </p><p>
      Pour les pages qui ne sont pas sautées, il balaie chaque ligne,
      en enregistrant son existence et sa taille dans les compteurs
      correspondants, et ajoute l'espace libre de la page. À la fin,
      il estime le nombre de lignes vivantes en se basant sur le nombre
      de pages et de lignes visitées (de la même manière que VACUUM
      estime pg_class.reltuples).
     </p><div class="table" id="PGSTATAPPROX-COLUMNS"><p class="title"><strong>Tableau F.25. Colonnes de <code class="function">pgstattuple_approx</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pgstattuple_approx" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Colonne</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="structfield">table_len</code></td><td><code class="type">bigint</code></td><td>Longueur physique de la relation en octets (exact)</td></tr><tr><td><code class="structfield">scanned_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage parcouru de la table</td></tr><tr><td><code class="structfield">approx_tuple_count</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes vivantes (estimé)</td></tr><tr><td><code class="structfield">approx_tuple_len</code></td><td><code class="type">bigint</code></td><td>Longueur totale des lignes vivantes en octets (estimé)</td></tr><tr><td><code class="structfield">approx_tuple_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage des lignes vivantes</td></tr><tr><td><code class="structfield">dead_tuple_count</code></td><td><code class="type">bigint</code></td><td>Nombre de lignes mortes (exact)</td></tr><tr><td><code class="structfield">dead_tuple_len</code></td><td><code class="type">bigint</code></td><td>Longueur totale des lignes mortes en octets (exact)</td></tr><tr><td><code class="structfield">dead_tuple_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage des lignes mortes</td></tr><tr><td><code class="structfield">approx_free_space</code></td><td><code class="type">bigint</code></td><td>Espace libre total en octets (estimé)</td></tr><tr><td><code class="structfield">approx_free_percent</code></td><td><code class="type">float8</code></td><td>Pourcentage de l'espace libre</td></tr></tbody></table></div></div><br class="table-break" /><p>
      Dans la sortie ci-dessus, l'espace libre indiqué
      peut ne pas correspondre exactement à la sortie de
      <code class="function">pgstattuple</code> car la carte des espaces libres
      donne un chiffre exact mais pas à l'octet près.
     </p></dd></dl></div></div>

### F\.33\.2\. Auteurs { id="PGSTATTUPLE-AUTHORS" }

<div class="pgContent"><p>
   Tatsuo Ishii, Satoshi Nagayasu et Abhijit Menon-Sen
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgstatstatements.html" title="F.32. pg_stat_statements  --  récupérer les statistiques de planification
  et d&#x27;exécution de requêtes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.32. pg_stat_statements  --  récupérer les statistiques de planification
  et d&#x27;exécution de requêtes SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/pgstattuple.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgsurgery.html" title="F.34. pg_surgery  --  réaliser des opérations bas niveau sur les données
  des relations">F.34. pg_surgery  --  réaliser des opérations bas niveau sur les données
  des relations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/pgstattuple.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgstattuple.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
