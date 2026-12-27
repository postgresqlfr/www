---
title: "54.4. pg_backend_memory_contexts"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_backend_memory_contexts</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-backend-memory-contexts.html">18</a> / <a href="../17/view-pg-backend-memory-contexts.html">17</a> / <strong>16</strong> / <a href="../15/view-pg-backend-memory-contexts.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-available-extension-versions.html" title="54.3. pg_available_extension_versions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-config.html" title="54.5. pg_config">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.3. <code class="structname">pg_available_extension_versions</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.5. <code class="structname">pg_config</code></td></tr></table></div></div>

## 54\.4\. <code class="structname">pg\_backend\_memory\_contexts</code> { id="VIEW-PG-BACKEND-MEMORY-CONTEXTS" }

<div class="pgContent"><a id="id-1.10.5.8.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_backend_memory_contexts</code> affiche tous les
   contextes mémoire du processus serveur attaché à la session en cours.
  </p><p>
   <code class="structname">pg_backend_memory_contexts</code> contient une ligne pour
   chaque contexte mémoire.
  </p><div class="table" id="id-1.10.5.8.5"><p class="title"><strong>Tableau 54.4. Colonnes de <code class="structname">pg_backend_memory_contexts</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_backend_memory_contexts" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
       <code class="structfield">parent</code> <code class="type">text</code>
      </p>
      <p>
       Name du parent de ce contexte mémoire
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">level</code> <code class="type">int4</code>
      </p>
      <p>
       Distance de TopMemoryContext dans l'arbre des contextes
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
  </p></div>
