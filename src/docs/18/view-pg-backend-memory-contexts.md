---
title: "53.5. pg_backend_memory_contexts"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_backend_memory_contexts</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-backend-memory-contexts.html">17</a> / <a href="../16/view-pg-backend-memory-contexts.html">16</a> / <a href="../15/view-pg-backend-memory-contexts.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-available-extension-versions.html" title="53.4. pg_available_extension_versions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.4. pg_available_extension_versions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 53. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/view-pg-backend-memory-contexts.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-config.html" title="53.6. pg_config">53.6. pg_config <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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

</p></div>

```sql
WITH memory_contexts AS (
    SELECT * FROM pg_backend_memory_contexts
)
SELECT sum(c1.total_bytes)
FROM memory_contexts c1, memory_contexts c2
WHERE c2.name = 'CacheMemoryContext'
AND c1.path[c2.level] = c2.path[c2.level];
```

<div class="pgContent"><p>

   La <a class="link" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Common Table Expression</a> est utilisée
   pour s'assurer que les identifiants de contexte dans la colonne
   <code class="structfield">path</code> correspondent entre les deux évaluations de
   la vue.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-available-extension-versions.html" title="53.4. pg_available_extension_versions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.4. pg_available_extension_versions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 53. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/view-pg-backend-memory-contexts.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-config.html" title="53.6. pg_config">53.6. pg_config <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/view-pg-backend-memory-contexts.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
