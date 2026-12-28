---
title: "F.25. pg_buffercache -- inspecter l'état du cache disque de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_buffercache  --  inspecter l'état du cache disque de 
  <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/pgbuffercache.html">17</a> / <a href="../16/pgbuffercache.html">16</a> / <a href="../15/pgbuffercache.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="passwordcheck.html" title="F.24. passwordcheck  --  vérifier la solidité des mots de passe"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.24. passwordcheck  --  vérifier la solidité des mots de passe</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgbuffercache.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgcrypto.html" title="F.26. pgcrypto  --  fonctions de chiffrement">F.26. pgcrypto  --  fonctions de chiffrement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.25\. pg\_buffercache \-\- inspecter l'état du cache disque de <span class="productname">PostgreSQL</span> { id="PGBUFFERCACHE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-PG-BUFFERCACHE">F.25.1. La vue <code class="structname">pg_buffercache</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-PG-BUFFERCACHE-NUMA">F.25.2. Vue <code class="structname">pg_buffercache_numa</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-SUMMARY">F.25.3. Fonction <code class="function">pg_buffercache_summary()</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-USAGE-COUNTS">F.25.4. Fonction <code class="function">pg_buffercache_usage_counts()</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-PG-BUFFERCACHE-EVICT">F.25.5. Fonction <code class="function">pg_buffercache_evict</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-PG-BUFFERCACHE-EVICT-RELATION">F.25.6. Fonction <code class="function">pg_buffercache_evict_relation()</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-PG-BUFFERCACHE-EVICT-ALL">F.25.7. Fonction <code class="function">pg_buffercache_evict_all()</code></a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-SAMPLE-OUTPUT">F.25.8. Affichage en sortie</a></span></dt><dt><span class="sect2"><a href="pgbuffercache.html#PGBUFFERCACHE-AUTHORS">F.25.9. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.36.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_buffercache</code> fournit un moyen pour
  examiner ce qui se passe dans le cache partagé en temps réel.
  Il offre aussi une façon bas niveau de supprimer des données du cache,
  pour des tests.
 </p><a id="id-1.11.7.36.4" class="indexterm"></a><a id="id-1.11.7.36.5" class="indexterm"></a><a id="id-1.11.7.36.6" class="indexterm"></a><a id="id-1.11.7.36.7" class="indexterm"></a><a id="id-1.11.7.36.8" class="indexterm"></a><a id="id-1.11.7.36.9" class="indexterm"></a><a id="id-1.11.7.36.10" class="indexterm"></a><p>
  Ce module fournit la fonction <code class="function">pg_buffercache_pages()</code>
  (utilisée dans la vue <code class="structname">pg_buffercache</code>), la fonction
  <code class="function">pg_buffercache_numa_pages()</code> function (intégrée dans la
  vue <code class="structname">pg_buffercache_numa</code>), la fonction
  <code class="function">pg_buffercache_summary()</code>, la fonction
  <code class="function">pg_buffercache_usage_counts()</code>, la fonction
  <code class="function">pg_buffercache_evict()</code>, la fonction
  <code class="function">pg_buffercache_evict_relation()</code> et la fonction
  <code class="function">pg_buffercache_evict_all()</code>.
 </p><p>
  La fonction <code class="function">pg_buffercache_pages()</code> renvoie un ensemble
  d'enregistrements, chaque ligne décrivant l'état d'une entrée du cache disque.
  La vue <code class="structname">pg_buffercache</code> intègre la fonction pour une
  utilisation plus simple.
 </p><p>
  La fonction <code class="function">pg_buffercache_numa_pages()</code> fournit les
  correspondances de nœuds <acronym class="acronym">NUMA</acronym> pour les enregistrements
  du cache disque. Cette information ne fait pas partie de
  <code class="function">pg_buffercache_pages()</code> elle-même, car elle est beaucoup
  plus longue à récupérer. La vue <code class="structname">pg_buffercache_numa</code>
  intègre la fonction pour une utilisation plus simple.
 </p><p>
  La fonction <code class="function">pg_buffercache_summary()</code> renvoie une seule
  ligne résumant l'état du cache disque.
 </p><p>
  La fonction <code class="function">pg_buffercache_usage_counts()</code> renvoie un
  ensemble d'enregistrements, chaque ligne décrivant le nombre de tampons
  pour un décompte d'utilisation donné.
 </p><p>
  Par défaut, l'utilisation des fonctions ci-dessus est restreinte aux
  superutilisateurs et aux rôles
  disposant des attributs du rôle <code class="literal">pg_monitor</code>. L'accès peut
  être accordé à d'autres rôle en utilisant <code class="command">GRANT</code>.
 </p><p>
  La fonction <code class="function">pg_buffercache_evict()</code> permet de supprimer
  un bloc du cache disque d'après son identifiant. L'utilisation de cette
  fonction est réservée aux superutilisateurs.
 </p><p>
  La fonction <code class="function">pg_buffercache_evict_relation()</code> permet à tous
  les blocs non verrouillés en cache d'une relation d'être enlevés du cache.
  L'utilisation de cette fonction est restreinte aux superutilisateurs.
 </p><p>
  La fonction <code class="function">pg_buffercache_evict_all()</code> permet à tous les
  blocs non verrouillés en cache d'être enlevés du cache. L'utilisation de cette
  fonction est restreinte aux superutilisateurs.
 </p></div>

### F\.25\.1\. La vue <code class="structname">pg\_buffercache</code> { id="PGBUFFERCACHE-PG-BUFFERCACHE" }

<div class="pgContent"><p>
   Voici la définition des colonnes exposées par la vue affichée dans <a class="xref" href="pgbuffercache.html#PGBUFFERCACHE-COLUMNS" title="Tableau F.14. Colonnes de pg_buffercache">Tableau F.14</a> :
  </p><div class="table" id="PGBUFFERCACHE-COLUMNS"><p class="title"><strong>Tableau F.14. Colonnes de <code class="structname">pg_buffercache</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_buffercache" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">bufferid</code> <code class="type">integer</code>
       </p>
       <p>
        ID, qui va de 1 à <code class="varname">shared_buffers</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relfilenode</code> <code class="type">oid</code>
        (references <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relfilenode</code>)
       </p>
       <p>
        Numéro filenode de la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reltablespace</code> <code class="type">oid</code>
        (references <a class="link" href="catalog-pg-tablespace.html" title="52.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du tablespace de la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reldatabase</code> <code class="type">oid</code>
        (references <a class="link" href="catalog-pg-database.html" title="52.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la base de données de la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relforknumber</code> <code class="type">smallint</code>
       </p>
       <p>
        Numéro du fork dans la relation ; voir
        <code class="filename">common/relpath.h</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relblocknumber</code> <code class="type">bigint</code>
       </p>
       <p>
        Numéro de page dans la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">isdirty</code> <code class="type">boolean</code>
       </p>
       <p>
        Page modifiée ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usagecount</code> <code class="type">smallint</code>
       </p>
       <p>
        Compteur d'accès clock-sweep
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pinning_backends</code> <code class="type">integer</code>
       </p>
       <p>
        Nombre de processus serveur en accès sur ce bloc
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Il y a une ligne pour chaque tampon dans le cache partagé. Les tampons
   inutilisés sont affichés avec des champs NULL sauf pour
   <code class="structfield">bufferid</code>. Les catalogues systèmes partagés sont
   affichés comme appartenant à la base de données zéro.
  </p><p>
   Comme le cache est partagé par toutes les bases de données, il y aura
   des pages de relations n'appartenant pas à la base de données courante.
   Cela signifie qu'il pourrait y avoir des lignes sans correspondance dans
   <code class="structname">pg_class</code>, ou qu'il pourrait y avoir des jointures
   incorrectes. Si vous essayez une jointure avec
   <code class="structname">pg_class</code>, une bonne idée est de restreindre la
   jointure aux lignes ayant un <code class="structfield">reldatabase</code> égal
   à l'OID de la base de données actuelle ou à zéro.
  </p><p>
   Comme des verrous du gestionnaire de tampons ne sont pas acquis pour copier
   les données d'état du tampon que la vue affichera, accéder à la vue
   <code class="structname">pg_buffercache</code> a moins d'impact sur l'activité
   normale du tampon, mais il ne fournit pas un ensemble cohérent de résultats
   sur tous les tampons. Néanmoins, nous nous assurons que l'information de
   chaque tampon est cohérente avec lui-même.
  </p></div>

### F\.25\.2\. Vue <code class="structname">pg\_buffercache\_numa</code> { id="PGBUFFERCACHE-PG-BUFFERCACHE-NUMA" }

<div class="pgContent"><p>
   La définition des colonnes exposées par la vue est affichée dans <a class="xref" href="pgbuffercache.html#PGBUFFERCACHE-NUMA-COLUMNS" title="Tableau F.15. Colonnes pg_buffercache_numa">Tableau F.15</a>.
  </p><div class="table" id="PGBUFFERCACHE-NUMA-COLUMNS"><p class="title"><strong>Tableau F.15. Colonnes <code class="structname">pg_buffercache_numa</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes pg_buffercache_numa" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de données
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">bufferid</code> <code class="type">integer</code>
      </p>
      <p>
       ID, dans l'intervalle 1..<code class="varname">shared_buffers</code>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">os_page_num</code> <code class="type">bigint</code>
      </p>
      <p>
       Nombre de blocs mémoire de l'OS pour ce tampon
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">numa_node</code> <code class="type">int</code>
      </p>
      <p>
       ID du nœud <acronym class="acronym">NUMA</acronym>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Comme la recherche de chaque bloc à partir d'un identifiant de nœud
   <acronym class="acronym">NUMA</acronym> requiert que les pages mémoires soient lues,
   la première exécution de cette fonction peut prendre beaucoup de
   temps. Dans tous les cas (première exécution ou pas), récupérer cette
   information est coûteux et requêter la vue à une grande fréquence n'est
   pas recommandé.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Lors de la détermination du nœud <acronym class="acronym">NUMA</acronym>, la vue touche
    tous les blocs mémoire du segment de mémoire partagée. Ceci forcera
    l'allocation de la mémoire partagée, si elle n'est pas déjà allouée,
    et la mémoire pourrait être allouée sur un seul nœud
    <acronym class="acronym">NUMA</acronym> (suivant la configuration du système).
   </p></div></div>

### F\.25\.3\. Fonction <code class="function">pg\_buffercache\_summary()</code> { id="PGBUFFERCACHE-SUMMARY" }

<div class="pgContent"><p>
   Les définitions des colonnes exposées par la fonction sont affichées dans
   <a class="xref" href="pgbuffercache.html#PGBUFFERCACHE-SUMMARY-COLUMNS" title="Tableau F.16. Colonnes en sortie de pg_buffercache_summary()">Tableau F.16</a>.
  </p><div class="table" id="PGBUFFERCACHE-SUMMARY-COLUMNS"><p class="title"><strong>Tableau F.16. Colonnes en sortie de <code class="function">pg_buffercache_summary()</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes en sortie de pg_buffercache_summary()" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">buffers_used</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de tampons utilisés
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">buffers_unused</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de tampons inutilisés
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">buffers_dirty</code> <code class="type">int4</code>
      </p>
      <p>
       Nombres de tampons modifiés
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">buffers_pinned</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de tampons verrouillés
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">usagecount_avg</code> <code class="type">float8</code>
      </p>
      <p>
       Décompte moyen d'utilisation des tampons
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La fonction <code class="function">pg_buffercache_summary()</code> renvoie une seule
   ligne résumant l'état de tous les tampons partagés. Une information similaire
   bien que plus détaillée est fournie par la vue
   <code class="structname">pg_buffercache</code> mais
   <code class="function">pg_buffercache_summary()</code> est plus performante.
  </p><p>
   Tout comme la vue <code class="structname">pg_buffercache</code>,
   <code class="function">pg_buffercache_summary()</code> n'acquiert pas de verrous
   dans le gestionnaire de tampons. Donc une activité concurrente peut
   amener des inexactitudes mineuses dans le résultat.
  </p></div>

### F\.25\.4\. Fonction <code class="function">pg\_buffercache\_usage\_counts()</code> { id="PGBUFFERCACHE-USAGE-COUNTS" }

<div class="pgContent"><p>
   Les définitions des colonnes exposées par la fonction sont affichées dans
   <a class="xref" href="pgbuffercache.html#PGBUFFERCACHE_USAGE_COUNTS-COLUMNS" title="Tableau F.17. Colonnes en sortie de pg_buffercache_usage_counts()">Tableau F.17</a>.
  </p><div class="table" id="PGBUFFERCACHE_USAGE_COUNTS-COLUMNS"><p class="title"><strong>Tableau F.17. Colonnes en sortie de <code class="function">pg_buffercache_usage_counts()</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes en sortie de pg_buffercache_usage_counts()" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">usage_count</code> <code class="type">int4</code>
      </p>
      <p>
       Décompte d'utilisation des tampons
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">buffers</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de tampons pour ce décompte
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">dirty</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de tampons modifiés pour ce décompte
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">pinned</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de tampons verrouillés pour ce décompte
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La fonction <code class="function">pg_buffercache_usage_counts()</code> renvoie un
   ensemble de lignes résumant les états des tampons partagés, agrégés sur
   les valeurs possibles du décompte. Une information similaire mais plus
   détaillée est fournie par la vue <code class="structname">pg_buffercache</code>
   mais la fonction <code class="function">pg_buffercache_usage_counts()</code> est
   plus performante.
  </p><p>
   Tout comme la vue <code class="structname">pg_buffercache</code>, la fonction
   <code class="function">pg_buffercache_usage_counts()</code> n'acquiert pas de verrous
   par le gestionnaire de tampons. De ce fait, l'activité concurrente peut
   amener à des inexactitudes mineures dans le résultat.
  </p></div>

### F\.25\.5\. Fonction <code class="function">pg\_buffercache\_evict</code> { id="PGBUFFERCACHE-PG-BUFFERCACHE-EVICT" }

<div class="pgContent"><p>
   La fonction <code class="function">pg_buffercache_evict()</code> prend en entrée
   un identifiant de buffer, comme indiqué par la colonne
   <code class="structfield">bufferid</code> de la vue
   <code class="structname">pg_buffercache</code>. Elle renvoie des informations
   sur le bloc qui a été enlevé du cache et stocké sur disque. La colonne
   buffer_evicted vaut true en cas de succès, et false si le bloc n'était pas
   valide, s'il ne pouvait pas être enlevé parce qu'il était verrouillé, ou
   s'il est de nouveau modifié après une tentative pour l'écrire. La colonne
   buffer_flushed vaut true si le bloc a été vidé sur disque. Ceci ne
   signifie pas nécessairement que le bloc a été vidé par nous, il peut avoir
   été vidé par quelqu'un d'autre. Le résultat est immédiatement obsolète car
   le bloc pourrait être de nouveau valide à tout moment avec une activité
   concurrente. La fonction est principalement destinée aux développeurs pour
   des tests.
  </p></div>

### F\.25\.6\. Fonction <code class="function">pg\_buffercache\_evict\_relation()</code> { id="PGBUFFERCACHE-PG-BUFFERCACHE-EVICT-RELATION" }

<div class="pgContent"><p>
   La fonction <code class="function">pg_buffercache_evict_relation()</code> est très
   similaire à la fonction <code class="function">pg_buffercache_evict()</code>. La
   différence est que <code class="function">pg_buffercache_evict_relation()</code>
   prend un identifiant de relation à la place d'un identifiant de bloc.
   Elle essaie de vider tous les blocs de tous les fichiers de cette relation.

   Elle renvoie le nombre de blocs vidés, de blocs écrits sur disque et le
   nombre de blocs qui n'ont pas pu être vidés. Les blocs vidés n'ont pas
   forcément été vidés par nous, ils peuvent l'avoir été par quelqu'un
   d'autre. Le résultat est immédiatement obsolète car les blocs pourraient
   avoir été lus de nouveau avec une activité concurrente. La fonction est
   destinée aux développeurs pour des tests.
  </p></div>

### F\.25\.7\. Fonction <code class="function">pg\_buffercache\_evict\_all()</code> { id="PGBUFFERCACHE-PG-BUFFERCACHE-EVICT-ALL" }

<div class="pgContent"><p>
   La fonction <code class="function">pg_buffercache_evict_all()</code> est très similaire
   à la fonction <code class="function">pg_buffercache_evict()</code>. La différence est
   que la fonction <code class="function">pg_buffercache_evict_all()</code> ne prend pas
   d'arguments ; à la place, elle essaie de vider tous les blocs du cache.
   Elle renvoie le nombre de blocs vidés, de blocs enregistrés sur disque et le
   nombre de blocs qui n'ont pas pu être vidés. Les blocs vidés n'ont pas été
   forcément vidés par nous, ils peuvent l'avoir été par d'autre personne. Le
   résultat est immédiatement obsolète, car les blocs pourraient avoir été
   lus de nouveau avec l'activité concurrente. La fonction est destinée aux
   développeurs pour des tests.
  </p></div>

### F\.25\.8\. Affichage en sortie { id="PGBUFFERCACHE-SAMPLE-OUTPUT" }

<div class="pgContent"><pre class="screen">
  regression=# SELECT n.nspname, c.relname, count(*) AS buffers
               FROM pg_buffercache b JOIN pg_class c
               ON b.relfilenode = pg_relation_filenode(c.oid) AND
                  b.reldatabase IN (0, (SELECT oid FROM pg_database
                                        WHERE datname = current_database()))
               JOIN pg_namespace n ON n.oid = c.relnamespace
               GROUP BY n.nspname, c.relname
               ORDER BY 3 DESC
               LIMIT 10;

  nspname   |        relname         | buffers
------------+------------------------+---------
 public     | delete_test_table      |     593
 public     | delete_test_table_pkey |     494
 pg_catalog | pg_attribute           |     472
 public     | quad_poly_tbl          |     353
 public     | tenk2                  |     349
 public     | tenk1                  |     349
 public     | gin_test_idx           |     306
 pg_catalog | pg_largeobject         |     206
 public     | gin_test_tbl           |     188
 public     | spgist_text_tbl        |     182
  (10 rows)

regression=# SELECT * FROM pg_buffercache_summary();
 buffers_used | buffers_unused | buffers_dirty | buffers_pinned | usagecount_avg
--------------+----------------+---------------+----------------+----------------
          248 |        2096904 |            39 |              0 |       3.141129
(1 row)


regression=# SELECT * FROM pg_buffercache_usage_counts();
 usage_count | buffers | dirty | pinned
-------------+---------+-------+--------
           0 |   14650 |     0 |      0
           1 |    1436 |   671 |      0
           2 |     102 |    88 |      0
           3 |      23 |    21 |      0
           4 |       9 |     7 |      0
           5 |     164 |   106 |      0
(6 rows)
  </pre></div>

### F\.25\.9\. Auteurs { id="PGBUFFERCACHE-AUTHORS" }

<div class="pgContent"><p>
   Mark Kirkwood <code class="email">&lt;<a class="email" href="mailto:markir@paradise.net.nz">markir@paradise.net.nz</a>&gt;</code>
  </p><p>
   Suggestions de conception : Neil Conway <code class="email">&lt;<a class="email" href="mailto:neilc@samurai.com">neilc@samurai.com</a>&gt;</code>
  </p><p>
   Conseils pour le débogage : Tom Lane <code class="email">&lt;<a class="email" href="mailto:tgl@sss.pgh.pa.us">tgl@sss.pgh.pa.us</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="passwordcheck.html" title="F.24. passwordcheck  --  vérifier la solidité des mots de passe"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.24. passwordcheck  --  vérifier la solidité des mots de passe</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgbuffercache.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgcrypto.html" title="F.26. pgcrypto  --  fonctions de chiffrement">F.26. pgcrypto  --  fonctions de chiffrement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/pgbuffercache.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgbuffercache.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
