---
title: "53.5. pg_backend_memory_contexts"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_backend_memory_contexts</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-backend-memory-contexts.html">17</a> / <a href="../16/view-pg-backend-memory-contexts.html">16</a> / <a href="../15/view-pg-backend-memory-contexts.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-available-extension-versions.html" title="53.4. pg_available_extension_versions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-config.html" title="53.6. pg_config">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.4. <code class="structname">pg_available_extension_versions</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.6. <code class="structname">pg_config</code></td></tr></table></div></div>

## 53\.5\. <code class="structname">pg\_backend\_memory\_contexts</code> { id="VIEW-PG-BACKEND-MEMORY-CONTEXTS" }

<div class="pgContent"><a id="id-1.10.5.9.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_backend_memory_contexts</code> affiche tous les
   contextes mémoire du processus serveur attaché à la session en cours.
  </p><p>
   <code class="structname">pg_backend_memory_contexts</code> contient une ligne pour
   chaque contexte mémoire.
  </p><div class="table" id="id-1.10.5.9.5"><p class="title"><strong>Tableau 53.5. Colonnes de <code class="structname">pg_backend_memory_contexts</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_backend_memory_contexts" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">name</code> <code class="type">text</code>
      </p>
      <p>
       Nom du contexte mémoire
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">ident</code> <code class="type">text</code>
      </p>
      <p>
       Information d'identification du contexte mémoire. Ce champ est tronqué
       à 1024 octets
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">type</code> <code class="type">text</code>
      </p>
      <p>
       Type du contexte mémoire
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">level</code> <code class="type">int4</code>
      </p>
      <p>
       Le niveau du contexte (en commençant à partir de 1) dans la hiérarchie
       de contextes mémoire. Le niveau d'un contexte affiche aussi la position
       de ce contexte dans la colonne <code class="structfield">path</code>.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">path</code> <code class="type">int4[]</code>
      </p>
      <p>
       Tableau d'identifiants numériques pour décrire la hiérarchie des
       contextes mémoires. Le premier élément est pour
       <code class="literal">TopMemoryContext</code>, les éléments suivants contiennent
       les parents intermédiaires et l'élément final contient l'identifiant
       pour le contexte actuel.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">total_bytes</code> <code class="type">int8</code>
      </p>
      <p>
       Nombre total d'octets alloués pour ce contexte mémoire
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">total_nblocks</code> <code class="type">int8</code>
      </p>
      <p>
       Nombre total de blocs alloué pour ce contexte mémoire
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">free_bytes</code> <code class="type">int8</code>
      </p>
      <p>
       Espace libre en octets
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">free_chunks</code> <code class="type">int8</code>
      </p>
      <p>
       Nombre total de morceaux libres
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">used_bytes</code> <code class="type">int8</code>
      </p>
      <p>
       Espace utilisé en octets
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Par défaut, la vue <code class="structname">pg_backend_memory_contexts</code> peut
   seulement être lue par les superutilisateurs ou par les rôles qui ont les
   droits du rôle <code class="literal">pg_read_all_stats</code>.
  </p><p>
   Comme les contextes mémoires sont créés puis détruits pendant l'exécution
   d'une requête, les identifiants trouvés dans la colonne
   <code class="structfield">path</code> peuvent être instables entre plusieurs
   appels à la vue dans la même requête. L'exemple ci-dessous démontre une
   utilisation intéressante de cette colonne et calcule le nombre total d'octets
   utilisé par <code class="literal">CacheMemoryContext</code> et tous ses enfants :

</p><pre class="programlisting">
WITH memory_contexts AS (
    SELECT * FROM pg_backend_memory_contexts
)
SELECT sum(c1.total_bytes)
FROM memory_contexts c1, memory_contexts c2
WHERE c2.name = 'CacheMemoryContext'
AND c1.path[c2.level] = c2.path[c2.level];
</pre><p>

   La <a class="link" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Common Table Expression</a> est utilisée
   pour s'assurer que les identifiants de contexte dans la colonne
   <code class="structfield">path</code> correspondent entre les deux évaluations de
   la vue.
  </p></div>
