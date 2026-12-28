---
title: "F.34. pg_visibility -- informations et outils sur la carte de visibilité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_visibility  --  informations et outils sur la carte de visibilité</span><div class="supported-versions">Supported Versions: <a href="../18/pgvisibility.html">18</a> / <strong>17</strong> / <a href="../16/pgvisibility.html">16</a> / <a href="../15/pgvisibility.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgtrgm.html" title="F.33. pg_trgm  -- 
  support de la similarité de texte en utilisant la correspondance de trigrammes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.33. pg_trgm  -- 
  support de la similarité de texte en utilisant la correspondance de trigrammes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgvisibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgwalinspect.html" title="F.35. pg_walinspect  --  inspection bas niveau des journaux de
  transactions">F.35. pg_walinspect  --  inspection bas niveau des journaux de
  transactions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.34\. pg\_visibility \-\- informations et outils sur la carte de visibilité { id="PGVISIBILITY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgvisibility.html#PGVISIBILITY-FUNCS">F.34.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgvisibility.html#PGVISIBILITY-AUTHOR">F.34.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.45.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_visibility</code> fournit la possibilité
  d'examiner la visibility map (VM) et les informations de visibilité au
  niveau bloc d'une table. Il fournit aussi des fonctions permettant de vérifier
  l'intégrité d'une visibility map et de forcer sa reconstruction.
 </p><p>
  Trois bits différents sont utilisés pour enregistrer des informations sur la
  visibilité au niveau des blocs. L'octet totalement-visible (all-visible) de
  la visibility map indique que chaque ligne d'un bloc donné d'une relation
  est visible pour toute transaction courante et future. L'octet totalement-figé (all-
  frozen) de la visibility map indique que chaque ligne du bloc est figée,
  c'est-à-dire qu'aucun vacuum n'aura besoin de modifier le bloc tant qu'une
  ligne n'est pas insérée, mise à jour, supprimée ou verrouillée dans ce bloc.
  Le bit <code class="literal">PD_ALL_VISIBLE</code> dans l'en-tête de page a la même
  signification que l'octet totalement-visible de la visibility map, mais il
  est stocké au sein du bloc plutôt que dans une structure de données séparée.
  Ces deux bits seront normalement identiques, mais le bit de niveau de
  bloc peut parfois rester défini pendant que la visibility map est purgée
  lors de la récupération suite à un crash ; ou ils peuvent être
  différents suite à un changement survenant après que
  <code class="literal">pg_visibility</code> ait examiné la visibility map et avant
  qu'il ait examiné le bloc donné. Tout événement causant une corruption de
  données peut aussi un désaccord sur ces trois bits.
 </p><p>
  Les fonctions qui affichent les informations concernant le bit
  <code class="literal">PD_ALL_VISIBLE</code> sont beaucoup plus coûteuses que
  celles qui consultent uniquement la visibility map. En effet, elles doivent
  lire les blocs de données des relations plutôt que de ne s'intéresser qu'à
  la visibility map (qui est bien plus petite). Les fonctions qui vérifient
  les blocs de données de la relation sont aussi très coûteuses.
 </p></div>

### F\.34\.1\. Fonctions { id="PGVISIBILITY-FUNCS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">pg_visibility_map(relation regclass, blkno bigint, all_visible
      OUT boolean, all_frozen OUT boolean) renvoie un enregistrement
     </code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée.
     </p></dd><dt><span class="term"><code class="function">pg_visibility(relation regclass, blkno bigint, all_visible OUT
      boolean, all_frozen OUT boolean, pd_all_visible OUT boolean) returns setof record</code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée ainsi que
      l'octet <code class="literal">PD_ALL_VISIBLE</code> pour le bloc.
     </p></dd><dt><span class="term"><code class="function">pg_visibility_map(relation regclass, blkno OUT bigint, all_visible OUT boolean, all_frozen OUT boolean) returns setof record</code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée.
     </p></dd><dt><span class="term"><code class="function">pg_visibility(relation regclass, blkno OUT bigint, all_visible OUT boolean, all_frozen OUT boolean, pd_all_visible OUT boolean) returns setof record</code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée, ainsi que
      l'octet <code class="literal">PD_ALL_VISIBLE</code> pour le bloc.
     </p></dd><dt><span class="term"><code class="function">pg_visibility_map_summary(relation regclass, all_visible OUT
      bigint, all_frozen OUT bigint) returns setof record</code></span></dt><dd><p>
      Renvoie le nombre de pages complètement visibles ainsi que le nombre de
      pages complètement figées de la relation, en concordance avec la
      visibility map.
     </p></dd><dt><span class="term"><code class="function">pg_check_frozen(relation regclass, t_ctid OUT tid) returns setof tid</code></span></dt><dd><p>
      Renvoie le TID (identifiant de ligne) des lignes non gelées présentes
      dans les pages marquées complètement figés dans la visibility map. Si
      cette fonction renvoie un ensemble non vide de TID, la visibility map
      est corrompue.
     </p></dd><dt><span class="term"><code class="function">pg_check_visible(relation regclass, t_ctid OUT tid) returns setof tid</code></span></dt><dd><p>
      Renvoie les TID (identifiants de lignes) de tous les enregistrements qui
      ne sont pas all-visible enregistrés dans des pages marquées all-visible
      dans la visibility map. Si cette fonction renvoie un ensemble non vide,
      la visibility map est corrompue.
     </p></dd><dt><span class="term"><code class="function">pg_truncate_visibility_map(relation regclass) returns void</code></span></dt><dd><p>
      Tronque la visibility map de la relation indiquée. Cette fonction est
      utile si vous pensez que la visibility map de cette relation est
      corrompue et que vous souhaitez forcer sa reconstruction. Le premier
      <code class="command">VACUUM</code> exécuté sur cette relation après l'exécution
      de cette fonction parcourera chaque bloc de la relation et reconstruiera
      la visibility map. (Tant que cela ne sera pas fait, les requêtes
      traiteront la visibility map comme ne contenant que des zéros.)
     </p></dd></dl></div><p>
   Par défaut, ces fonctions ne sont exécutables que par des
   superutilisateurs et les rôles disposant des droits du rôle
   <code class="literal">pg_stat_scan_tables</code>, à l'exception de
   <code class="function">pg_truncate_visibility_map(relation regclass)</code> qui ne
   peut être exécutée que par des superutilisateurs.
  </p></div>

### F\.34\.2\. Auteur { id="PGVISIBILITY-AUTHOR" }

<div class="pgContent"><p>
   Robert Haas <code class="email">&lt;<a class="email" href="mailto:rhaas@postgresql.org">rhaas@postgresql.org</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgtrgm.html" title="F.33. pg_trgm  -- 
  support de la similarité de texte en utilisant la correspondance de trigrammes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.33. pg_trgm  -- 
  support de la similarité de texte en utilisant la correspondance de trigrammes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgvisibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgwalinspect.html" title="F.35. pg_walinspect  --  inspection bas niveau des journaux de
  transactions">F.35. pg_walinspect  --  inspection bas niveau des journaux de
  transactions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pgvisibility.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgvisibility.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
