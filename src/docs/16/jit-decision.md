<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>32.2. Quand utiliser le JIT ?</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="jit-reason.html" title="32.1. Qu'est-ce que le JIT ?" /><link rel="next" href="jit-configuration.html" title="32.3. Configuration" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="jit.html"><acronym class="acronym">JIT</acronym> (compilation à la volée)</a></span> » <span class="breadcrumb-node">Quand utiliser le <acronym class="acronym">JIT</acronym> ?</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="jit-reason.html" title="32.1. Qu'est-ce que le JIT ?">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="jit-configuration.html" title="32.3. Configuration">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.1. Qu'est-ce que le <acronym class="acronym">JIT</acronym> ? </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.3. Configuration</td></tr></table></div><div class="sect1" id="JIT-DECISION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">32.2. Quand utiliser le <acronym class="acronym">JIT</acronym> ? <a href="#JIT-DECISION" class="id_link">#</a></h2></div></div></div><p>
   La compilation <acronym class="acronym">JIT</acronym> bénéficie surtout aux requêtes de longue
   durée et limitées par le processeur. Ce seront souvent des requêtes
   analytiques. Pour les requêtes courtes, le surcoût apporté par la compilation
   <acronym class="acronym">JIT</acronym> sera souvent supérieur au temps qu'elle permet de gagner.
  </p><p>
   Pour déterminer si la compilation <acronym class="acronym">JIT</acronym> doit être
   utilisée, le coût total estimé d'une requête (voir <a class="xref" href="planner-stats-details.html" title="Chapitre 76. Comment le planificateur utilise les statistiques">Chapitre 76</a> et <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-CONSTANTS" title="20.7.2. Constantes de coût du planificateur">Section 20.7.2</a>) est utilisé. Le coût estimé de
   la requête sera comparé à la configuration du paramètre <a class="xref" href="runtime-config-query.html#GUC-JIT-ABOVE-COST">jit_above_cost</a>. Si le coût est supérieur, une compilation
   <acronym class="acronym">JIT</acronym> sera opérée. Deux décisions supplémentaires sont
   encore nécessaires. Premièrement, si le coût estimé est plus important que
   la configuration de <a class="xref" href="runtime-config-query.html#GUC-JIT-INLINE-ABOVE-COST">jit_inline_above_cost</a>, les
   petites fonctions et opérateurs utilisés dans la requête seront intégrés.
   Ensuite, si le coût est plus important que la valeur de <a class="xref" href="runtime-config-query.html#GUC-JIT-OPTIMIZE-ABOVE-COST">jit_optimize_above_cost</a>, les optimisations coûteuses sont
   appliquées pour améliorer le code généré. Chacune de ses options augmente
   la surcharge de la compilation <acronym class="acronym">JIT</acronym> mais peut réduire
   considérablement la durée d'exécution.
  </p><p>
   Ces décisions basées sur les coûts seront réalisées au moment de la
   planification, pas au moment de l'exécution. Ceci signifie que, quand des
   instructions préparées sont utilisées et qu'un plan générique est utilisé
   (voir <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a>), les valeurs des paramètres de
   configuration en effet au moment de la préparation contrôlent les
   décisions, pas les valeurs des paramètres au moment de l'exécution.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Si <a class="xref" href="runtime-config-query.html#GUC-JIT">jit</a> est à <code class="literal">off</code>,
    ou si aucune implémentation du <acronym class="acronym">JIT</acronym> n'est disponible
    (par exemple parce que le serveur a été compilé sans
    <code class="literal">--with-llvm</code>), le <acronym class="acronym">JIT</acronym> ne sera pas
    opéré, même s'il est considéré comme bénéfique selon les critères
    ci-dessus. Placer <a class="xref" href="runtime-config-query.html#GUC-JIT">jit</a> à <code class="literal">off</code>
    prend effet au moment de la planification comme de l'exécution.
   </p></div><p>
   <a class="xref" href="sql-explain.html" title="EXPLAIN"><span class="refentrytitle">EXPLAIN</span></a> peut être utilisé pour voir si le
   <acronym class="acronym">JIT</acronym> est utilisé ou pas. Par exemple, voici une requête
   n'utilisant pas le <acronym class="acronym">JIT</acronym> :

   </p><pre class="screen">
=# EXPLAIN ANALYZE SELECT SUM(relpages) FROM pg_class;
                                                 QUERY PLAN
-------------------------------------------------------------------------------------------------------------
 Aggregate  (cost=16.27..16.29 rows=1 width=8) (actual time=0.303..0.303 rows=1 loops=1)
   -&gt;  Seq Scan on pg_class  (cost=0.00..15.42 rows=342 width=4) (actual time=0.017..0.111 rows=356 loops=1)
 Planning Time: 0.116 ms
 Execution Time: 0.365 ms
(4 rows)
   </pre><p>

   Étant donné le coût de la planification, il est parfaitement raisonnable
   que le <acronym class="acronym">JIT</acronym> ne soit pas utilisé, son coût aurait été
   supérieur au temps potentiellement épargné. Ajuster les limites de coût
   amèneront son utilisation :

   </p><pre class="screen">
=# SET jit_above_cost = 10;
SET
=# EXPLAIN ANALYZE SELECT SUM(relpages) FROM pg_class;
                                                 QUERY PLAN
-------------------------------------------------------------------------------------------------------------
 Aggregate  (cost=16.27..16.29 rows=1 width=8) (actual time=6.049..6.049 rows=1 loops=1)
   -&gt;  Seq Scan on pg_class  (cost=0.00..15.42 rows=342 width=4) (actual time=0.019..0.052 rows=356 loops=1)
 Planning Time: 0.133 ms
 JIT:
   Functions: 3
   Options: Inlining false, Optimization false, Expressions true, Deforming true
   Timing: Generation 1.259 ms, Inlining 0.000 ms, Optimization 0.797 ms, Emission 5.048 ms, Total 7.104 ms
 Execution Time: 7.416 ms
   </pre><p>

   Comme on le voit ici, le <acronym class="acronym">JIT</acronym> a été utilisé, mais pas
   l'intégration et l'optimisation coûteuse.
   Si <a class="xref" href="runtime-config-query.html#GUC-JIT-INLINE-ABOVE-COST">jit_inline_above_cost</a> et
   <a class="xref" href="runtime-config-query.html#GUC-JIT-OPTIMIZE-ABOVE-COST">jit_optimize_above_cost</a> étaient abaissés
   comme <a class="xref" href="runtime-config-query.html#GUC-JIT-ABOVE-COST">jit_above_cost</a>, cela changerait.
  </p></div></div></body></html>