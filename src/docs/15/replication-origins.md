---
title: "Chapitre 50. Tracer la progression de la réplication"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Tracer la progression de la réplication</span><div class="supported-versions">Supported Versions: <a href="../18/replication-origins.html">18</a> / <a href="../17/replication-origins.html">17</a> / <a href="../16/replication-origins.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.10. Support du Two-phase commit pour le décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="server-programming.html" title="Partie V. Programmation serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/replication-origins.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="archive-modules.html" title="Chapitre 51. Modules d&#x27;archivage">Chapitre 51. Modules d&#x27;archivage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 50\. Tracer la progression de la réplication { id="REPLICATION-ORIGINS" }

<div class="pgContent"><a id="id-1.8.15.2" class="indexterm"></a><a id="id-1.8.15.3" class="indexterm"></a><p>
  Les origines de réplication ont pour but de rendre plus simple les solutions
  de réplication logique utilisant le <a class="link" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">décodage
   logique</a>. Elles fournissent une solution à deux problèmes
  habituels :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     comment suivre la progression de la
     réplication de manière fiable ;
    </p></li><li class="listitem"><p>
     comment modifier le comportement de la réplication basée sur l'origine
     d'une ligne ; par exemple pour empêcher les boucles dans les
     configurations de réplication bidirectionnelle.
    </p></li></ul></div><p>
 </p><p>
  Les origines de réplication n'ont que deux propriétés, un nom et un
  identifiant. Le nom, qui doit être utilisé pour faire référence à l'origine entre
  les systèmes, est une donnée libre de type <code class="type">text</code>. Il doit être
  utilisé d'une façon qui rend improbable les conflits entre des origines de
  réplication créées par différentes solutions de réplication, par exemple en
  préfixant le nom avec celui de la solution de réplication. L'identifiant est utilisé
  seulement pour éviter d'avoir à stocker la version longue dans les
  situations où l'espace consommé est critique. Il ne doit jamais être partagé
  entre plusieurs systèmes.
 </p><p>
  Les origines de réplication peuvent être créées en utilisant la fonction
  <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-CREATE"><code class="function">pg_replication_origin_create()</code></a>,
  supprimées avec la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-DROP"><code class="function">pg_replication_origin_drop()</code></a>
  et consultées dans le catalogue système <a class="link" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin"><code class="structname">pg_replication_origin</code></a>.
 </p><p>
  Une partie non triviale de la construction d'une solution de réplication est
  le suivi de la progression de la réplication d'une manière fiable.
  Quand le processus d'application des modifications ou l'instance complète
  meurt, il doit être possible de savoir jusqu'où les données ont été
  répliquées. Les solutions naïves, comme la mise à jour d'une ligne pour chaque
  transaction rejouée, ont leurs problèmes, comme une surcharge à l'exécution et
  une fragmentation de la base de données.
 </p><p>
  En utilisant l'infrastructure d'origine de réplication, une session peut
  être marquée comme rejouant depuis un nœud distant (en utilisant la
  fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-SESSION-SETUP">
   <code class="function">pg_replication_origin_session_setup()</code></a>).
  De plus, le <acronym class="acronym">LSN</acronym> et l'horodatage de la validation de toute
  transaction source peuvent être configurés, transaction par transaction, en
  utilisant <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-XACT-SETUP">
   <code class="function">pg_replication_origin_xact_setup()</code></a>. Si cela est
  fait, la progression de la réplication sera conservée de manière pérenne, même
  en cas de crash. La progression du rejeu pour toutes les origines de
  réplication peut être visualisée dans la vue <a class="link" href="view-pg-replication-origin-status.html" title="54.18. pg_replication_origin_status">
   <code class="structname">pg_replication_origin_status</code></a>. Le
  progrès d'une origine précise, par exemple lors de la reprise de la
  réplication, peut se faire en utilisant la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-PROGRESS">
   <code class="function">pg_replication_origin_progress()</code></a> pour
  toute origine ou la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-SESSION-PROGRESS">
   <code class="function">pg_replication_origin_session_progress()</code></a>
  pour l'origine configurée dans la session courante.
 </p><p>
  Dans les topologies de réplication plus complexes que la réplication d'un
  système vers un autre système, un autre problème peut être
  la difficulté d'éviter la réplication de lignes déjà rejouées. Ceci peut mener
  à des cycles et une mauvaise efficacité dans la réplication. Les origines de
  réplication fournissent un mécanisme optionnel pour reconnaître et empêcher
  cela. Lorsqu'elles sont configurées en utilisant les fonctions évoquées
  dans le paragraphe précédent, chaque modification et chaque transaction
  passée aux fonctions de rappel (<span class="foreignphrase"><em class="foreignphrase">callbacks</em></span>)
  des plugins en sortie (voir <a class="xref" href="logicaldecoding-output-plugin.html" title="49.6. Plugins de sortie de décodage logique">Section 49.6</a>)
  générées par la session sont
  tracées avec l'origine de réplication de la session qui les a générées. Ceci
  permet de les traiter différemment par le plugin de sortie, et par exemple
  d'ignorer toutes les lignes qui ne proviennent pas de l'origine. De plus, la
  fonction de rappel <a class="link" href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-FILTER-ORIGIN" title="49.6.4.7. Fonction de filtre sur l'origine">
   <code class="function">filter_by_origin_cb</code></a> peut être utilisée
  pour filtrer le flux de modifications de décodage logique basé sur la
  source. Bien que moins flexible, le filtre via cette fonction est
  considérablement plus efficace que le filtre d'un plugin de sortie.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.10. Support du Two-phase commit pour le décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="server-programming.html" title="Partie V. Programmation serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/replication-origins.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="archive-modules.html" title="Chapitre 51. Modules d&#x27;archivage">Chapitre 51. Modules d&#x27;archivage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/replication-origins.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/replication-origins.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
