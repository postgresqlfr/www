---
title: "15.1. Comment fonctionne la parallélisation des requêtes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="parallel-query.html">Requêtes parallélisées</a></span> » <span class="breadcrumb-node">Comment fonctionne la parallélisation des requêtes</span><div class="supported-versions">Supported Versions: <a href="../18/how-parallel-query-works.html">18</a> / <a href="../17/how-parallel-query-works.html">17</a> / <a href="../16/how-parallel-query-works.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 15. Requêtes parallélisées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/how-parallel-query-works.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?">15.2. Quand la parallélisation des requêtes peut-elle être utilisée ? <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 15\.1\. Comment fonctionne la parallélisation des requêtes { id="HOW-PARALLEL-QUERY-WORKS" }

<div class="pgContent"><p>
   Quand l'optimiseur détermine que la parallélisation est la stratégie la
   plus rapide pour une requête particulière, il crée un plan d'exécution
   incluant un <em class="firstterm">nœud Gather</em> ou un
   <em class="firstterm">nœud Gather Merge</em>. En voici un exemple
   simple :

   </p><pre class="screen">
EXPLAIN SELECT * FROM pgbench_accounts WHERE filler LIKE '%x%';
                                     QUERY PLAN
-------------------------------------------------------------------------------------
 Gather  (cost=1000.00..217018.43 rows=1 width=97)
   Workers Planned: 2
   -&gt;  Parallel Seq Scan on pgbench_accounts  (cost=0.00..216018.33 rows=1 width=97)
         Filter: (filler ~~ '%x%'::text)
(4 rows)
   </pre><p>
  </p><p>
   Dans tous les cas, le nœud <code class="literal">Gather</code> ou
   <code class="literal">Gather Merge</code> aura exactement un nœud enfant, qui
   est la portion du plan exécutée en parallèle. Si le nœud
   <code class="literal">Gather</code> ou <code class="literal">Gather Merge</code> est à la
   racine du
   plan, alors la requête entière est parallélisée. S'il est placé ailleurs
   dans le plan, alors seule cette portion du plan s'exécutera en
   parallèle. Dans l'exemple ci-dessus, la requête accède à une seule
   table, donc il n'existe qu'un seul autre nœud de plan que le
   nœud <code class="literal">Gather</code> lui-même ; comme ce nœud
   est un enfant du nœud <code class="literal">Gather</code>, il
   s'exécutera en parallèle.
  </p><p>
   En <a class="link" href="using-explain.html" title="14.1. Utiliser EXPLAIN">utilisant EXPLAIN</a>, vous pouvez
   voir le nombre de processus auxiliaires (appelés
   <span class="foreignphrase"><em class="foreignphrase">workers</em></span>) choisis par le planificateur.
   Quand le nœud <code class="literal">Gather</code> est atteint lors de
   l'exécution de la requête, le processus en charge de la session
   demandera un nombre de processus d'arrière-plan (<a class="link" href="bgworker.html" title="Chapitre 48. Processus en tâche de fond (background worker)">background workers</a>) égal au nombre de workers
   choisi par le planificateur. Le nombre de
   <span class="foreignphrase"><em class="foreignphrase">background workers</em></span> que le
   planificateur envisagera est limité à au plus la valeur de
   <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS-PER-GATHER">max_parallel_workers_per_gather</a>. Le nombre total de
   <span class="foreignphrase"><em class="foreignphrase">background workers</em></span> pouvant exister à un
   même moment est limité par les paramètres <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a> et <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS">max_parallel_workers</a>. De ce fait, il est possible qu'une
   requête parallélisée s'exécute avec moins de
   <span class="foreignphrase"><em class="foreignphrase">workers</em></span> que prévu, voire sans
   <span class="foreignphrase"><em class="foreignphrase">worker</em></span> du tout. Le plan optimal peut
   dépendre du nombre de <span class="foreignphrase"><em class="foreignphrase">workers</em></span> disponibles,
   ce qui peut résulter en de médiocres performances des
   requêtes. Si cela survient fréquemment, envisagez l'augmentation de
   <code class="varname">max_worker_processes</code>  et de
   <code class="varname">max_parallel_workers</code> pour qu'un plus grand nombre de
   <span class="foreignphrase"><em class="foreignphrase">workers</em></span> puissent travailler simultanément
   ou la diminution de <code class="varname">max_parallel_workers_per_gather</code> pour que
   le planificateur réclame moins de <span class="foreignphrase"><em class="foreignphrase">workers</em></span>.
  </p><p>
   Chaque processus <span class="foreignphrase"><em class="foreignphrase">background worker</em></span> démarré
   avec succès dans une requête parallélisée donnée exécutera la
   portion parallélisée du plan. Le processus principal, appelé
   <span class="foreignphrase"><em class="foreignphrase">leader</em></span>, exécutera aussi cette portion du
   plan bien qu'il ait des responsabilités supplémentaires : il doit
   aussi lire toutes les lignes générées par les
   <span class="foreignphrase"><em class="foreignphrase">workers</em></span>. Quand la portion parallélisée du
   plan ne génère qu'un petit nombre de lignes, le
   <span class="foreignphrase"><em class="foreignphrase">leader</em></span> se comportera souvent comme un
   <span class="foreignphrase"><em class="foreignphrase">worker</em></span> supplémentaire, accélérant
   l'exécution de la requête. Par contre, quand la portion parallèle du plan
   génère un grand nombre de lignes, le <span class="foreignphrase"><em class="foreignphrase">leader</em></span>
   peut être accaparé par la lecture des lignes générées par
   les <span class="foreignphrase"><em class="foreignphrase">workers</em></span> et par le traitement
   des autres étapes au-dessus du nœud <code class="literal">Gather</code> ou du
   nœud <code class="literal">Gather Merge</code>. Dans de
   tels cas, le <span class="foreignphrase"><em class="foreignphrase">leader</em></span> travaillera très peu sur la
   portion parallélisée du plan.
  </p><p>
   Quand le nœud principal de la portion parallélisée est
   <code class="literal">Gather Merge</code> au lieu de <code class="literal">Gather</code>, cela
   indique que chaque processus exécutant la portion parallélisée du plan
   produit des lignes triées, et que le processus principal s'occupe de
   conserver l'ordre des lignes pendant leur assemblage. Par contre,
   <code class="literal">Gather</code> lit les lignes de processus d'aide dans
   n'importe quel ordre, détruisant tout ordre qui aurait pu exister.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 15. Requêtes parallélisées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/how-parallel-query-works.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?">15.2. Quand la parallélisation des requêtes peut-elle être utilisée ? <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/how-parallel-query-works.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/parallel.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
