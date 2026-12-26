<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>15.1. Comment fonctionne la parallélisation des requêtes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées" /><link rel="next" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="parallel-query.html">Requêtes parallélisées</a></span> » <span class="breadcrumb-node">Comment fonctionne la parallélisation des requêtes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="when-can-parallel-query-be-used.html" title="15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 15. Requêtes parallélisées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?</td></tr></table></div><div class="sect1" id="HOW-PARALLEL-QUERY-WORKS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">15.1. Comment fonctionne la parallélisation des requêtes <a href="#HOW-PARALLEL-QUERY-WORKS" class="id_link">#</a></h2></div></div></div><p>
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
  </p></div></div></body></html>