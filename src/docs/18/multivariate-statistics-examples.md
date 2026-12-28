---
title: "69.2. Exemples de statistiques multivariées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="planner-stats-details.html">Comment le planificateur utilise les statistiques</a></span> » <span class="breadcrumb-node">Exemples de statistiques multivariées</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/multivariate-statistics-examples.html">17</a> / <a href="../16/multivariate-statistics-examples.html">16</a> / <a href="../15/multivariate-statistics-examples.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="row-estimation-examples.html" title="69.1. Exemples d&#x27;estimation des lignes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 69.1. Exemples d&#x27;estimation des lignes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="planner-stats-details.html" title="Chapitre 69. Comment le planificateur utilise les statistiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/multivariate-statistics-examples.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="planner-stats-security.html" title="69.3. Statistiques de l&#x27;optimiseur et sécurité">69.3. Statistiques de l&#x27;optimiseur et sécurité <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 69\.2\. Exemples de statistiques multivariées { id="MULTIVARIATE-STATISTICS-EXAMPLES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="multivariate-statistics-examples.html#FUNCTIONAL-DEPENDENCIES">69.2.1. Dépendances fonctionnelles</a></span></dt><dt><span class="sect2"><a href="multivariate-statistics-examples.html#MULTIVARIATE-NDISTINCT-COUNTS">69.2.2. Nombre N-Distinct Multivarié</a></span></dt><dt><span class="sect2"><a href="multivariate-statistics-examples.html#MCV-LISTS">69.2.3. Listes MCV</a></span></dt></dl></div><a id="id-1.10.21.5.2" class="indexterm"></a></div>

### 69\.2\.1\. Dépendances fonctionnelles { id="FUNCTIONAL-DEPENDENCIES" }

<div class="pgContent"><p>
    La corrélation multivariée peut être démontrée avec un jeu de test très
    simple  --  une table avec deux colonnes, chacune contenant les mêmes
    valeurs :

    </p></div>

```sql
CREATE TABLE t (a INT, b INT);
INSERT INTO t SELECT i % 100, i % 100 FROM generate_series(1, 10000) s(i);
ANALYZE t;
    
```

<div class="pgContent"><p>

    Comme expliqué dans <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>, l'optimiseur peut
    déterminer la cardinalité de <code class="structname">t</code> en utilisant le
    nombre de pages et de lignes obtenues dans
    <code class="structname">pg_class</code> :

    </p></div>

```sql
SELECT relpages, reltuples FROM pg_class WHERE relname = 't';

 relpages | reltuples
----------+-----------
       45 |     10000
    
```

<div class="pgContent"><p>

    La distribution des données est très simple; il n'y a que 100 valeurs
    différentes dans chaque colonne, distribuées de manière uniforme.
   </p><p>
    L'exemple suivant montre le résultat de l'estimation d'une condition
    <code class="literal">WHERE</code> sur la colonne <code class="structfield">a</code> :

    </p></div>

```sql
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT * FROM t WHERE a = 1;
                                 QUERY PLAN
-------------------------------------------------------------------------------
 Seq Scan on t  (cost=0.00..170.00 rows=100 width=8) (actual rows=100.00 loops=1)
   Filter: (a = 1)
   Rows Removed by Filter: 9900
    
```

<div class="pgContent"><p>

    L'optimiseur examine la condition et détermine que la sélectivité de cette
    clause est de 1%.  En comparant cette estimation avec le nombre de lignes
    réel, on voit que l'estimation est très précise (elle est en fait exacte
    car la table est très petite).  En changeant la clause
    <code class="literal">WHERE</code> pour utiliser la colonne
    <code class="structfield">b</code>, un plan identique est généré.  Mais observons
    ce qui arrive si nous appliquons la même condition sur chacune des
    colonnes, en les combinant avec <code class="literal">AND</code> :

    </p></div>

```sql
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT * FROM t WHERE a = 1 AND b = 1;
                                 QUERY PLAN
-----------------------------------------------------------------------------
 Seq Scan on t  (cost=0.00..195.00 rows=100 width=8) (actual rows=100.00 loops=1)
   Filter: ((a = 1) AND (b = 1))
   Rows Removed by Filter: 9900
    
```

<div class="pgContent"><p>

    L'optimiseur estime la sélectivité pour chaque condition individuellement,
    en arrivant à la même estimation d'1% comme au dessus.  Puis il part du
    principe que les conditions sont indépendantes, et multiplie donc leurs
    sélectivité, produisant une estimation de sélectivité finale d'uniquement
    0.01%.  C'est une sous estimation importante, puisque le nombre réel de
    lignes correspondant aux conditions (100) est d'un ordre de grandeur deux
    fois plus haut.
   </p><p>
    Ce problème peut être corrigé en créant un objet statistiques qui demandera
    à <code class="command">ANALYZE</code> de calculer des statistiques multivariées de
    dépendances fonctionnelles sur les deux colonnes :

    </p></div>

```sql
CREATE STATISTICS stts (dependencies) ON a, b FROM t;
ANALYZE t;
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT * FROM t WHERE a = 1 AND b = 1;
                                  QUERY PLAN
-------------------------------------------------------------------------------
 Seq Scan on t  (cost=0.00..195.00 rows=100 width=8) (actual rows=100 loops=1)
   Filter: ((a = 1) AND (b = 1))
   Rows Removed by Filter: 9900
    
```

<div class="pgContent"><p>
   </p></div>

### 69\.2\.2\. Nombre N\-Distinct Multivarié { id="MULTIVARIATE-NDISTINCT-COUNTS" }

<div class="pgContent"><p>
    Un problème similaire apparaît avec l'estimation de la cardinalité d'un
    ensemble de plusieurs colonnes, tel que le nombre de groupes qu'une clause
    <code class="command">GROUP BY</code> générerait.  Quand <code class="command">GROUP BY</code>
    liste une seule colonne, l'estimation n-distinct (qui est visible comme le
    nombre de lignes estimé par le nœud HashAggregate) est très précis :
    </p></div>

```sql
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT COUNT(*) FROM t GROUP BY a;
                                       QUERY PLAN
-----------------------------------------------------------------------------------------
 HashAggregate  (cost=195.00..196.00 rows=100 width=12) (actual rows=100.00 loops=1)
   Group Key: a
   ->  Seq Scan on t  (cost=0.00..145.00 rows=10000 width=4) (actual rows=10000.00 loops=1)
    
```

<div class="pgContent"><p>
    Mais sans statistiques multivariées, l'estimation du nombre de groupe dans
    une requête ayant deux colonnes dans le <code class="command">GROUP BY</code>, comme
    dans l'exemple suivant, est faux d'un ordre de grandeur :
    </p></div>

```sql
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT COUNT(*) FROM t GROUP BY a, b;
                                       QUERY PLAN
--------------------------------------------------------------------------------------------
 HashAggregate  (cost=220.00..230.00 rows=1000 width=16) (actual rows=100.00 loops=1)
   Group Key: a, b
   ->  Seq Scan on t  (cost=0.00..145.00 rows=10000 width=8) (actual rows=10000.00 loops=1)
    
```

<div class="pgContent"><p>
    En redéfinissant l'objet statistiques pour inclure un nombre n-distinct
    pour les deux colonnes, l'estimation est bien améliorée :
    </p></div>

```sql
DROP STATISTICS stts;
CREATE STATISTICS stts (dependencies, ndistinct) ON a, b FROM t;
ANALYZE t;
EXPLAIN (ANALYZE, TIMING OFF) SELECT COUNT(*) FROM t GROUP BY a, b;
                                       QUERY PLAN
--------------------------------------------------------------------------------------------
 HashAggregate  (cost=220.00..221.00 rows=100 width=16) (actual rows=100.00 loops=1)
   Group Key: a, b
   ->  Seq Scan on t  (cost=0.00..145.00 rows=10000 width=8) (actual rows=10000.00 loops=1)
    
```

<div class="pgContent"><p>
   </p></div>

### 69\.2\.3\. Listes MCV { id="MCV-LISTS" }

<div class="pgContent"><p>
    Comme expliqué dans <a class="xref" href="multivariate-statistics-examples.html#FUNCTIONAL-DEPENDENCIES" title="69.2.1. Dépendances fonctionnelles">Section 69.2.1</a>, les
    dépendances fonctionnelles sont un type de statistiques peu coûteux et
    très efficace, mais leur limitation principale est leur nature globale
    (traquer les dépendances uniquement au niveau de la colonne, pas entre les
    valeurs des colonnes individuelles).
   </p><p>
    Cette section introduit la variante des listes <acronym class="acronym">MCV</acronym>
    (valeurs les plus communes), une extension directe de la statistique par
    colonne décrite dans <a class="xref" href="row-estimation-examples.html" title="69.1. Exemples d'estimation des lignes">Section 69.1</a>. Ces
    statistiques adressent la limitation du stockage de valeurs individuelles
    mais elles sont naturellement plus coûteuses, à la fois pour la
    construction des statistiques lors du <code class="command">ANALYZE</code>, pour le
    stockage et pour le temps de planification.
   </p><p>
    Étudions cette requête à partir de <a class="xref" href="multivariate-statistics-examples.html#FUNCTIONAL-DEPENDENCIES" title="69.2.1. Dépendances fonctionnelles">Section 69.2.1</a>, mais cette fois avec une liste
    <acronym class="acronym">MCV</acronym> crée à partir du même ensemble de colonnes
    (assurez-vous de supprimer les dépendances fonctionnelles, pour s'assurer
    que le planificateur utilise les statistiques nouvellement créées).

    </p></div>

```sql
DROP STATISTICS stts;
CREATE STATISTICS stts2 (mcv) ON a, b FROM t;
ANALYZE t;
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT * FROM t WHERE a = 1 AND b = 1;
                                   QUERY PLAN
-------------------------------------------------------------------------------
 Seq Scan on t  (cost=0.00..195.00 rows=100 width=8) (actual rows=100.00 loops=1)
   Filter: ((a = 1) AND (b = 1))
   Rows Removed by Filter: 9900
    
```

<div class="pgContent"><p>

    L'estimation est aussi précise qu'avec les dépendances fonctionnelles
    grâce à la petite volumétrie de la table et à une distribution simple avec
    un petit nombre de valeurs distinctes. Avant de regarder les deuxième
    requête, qui n'était pas géré particulièrement bien par les dépendances
    fonctionnelles, inspectons un peu la liste <acronym class="acronym">MCV</acronym>.
   </p><p>
    Inspecter la liste <acronym class="acronym">MCV</acronym> est possible en utilisant la
    fonction <code class="function">pg_mcv_list_items</code>.

    </p></div>

```sql
SELECT m.* FROM pg_statistic_ext join pg_statistic_ext_data on (oid = stxoid),
                pg_mcv_list_items(stxdmcv) m WHERE stxname = 'stts2';
 index |  values  | nulls | frequency | base_frequency
-------+----------+-------+-----------+----------------
     0 | {0, 0}   | {f,f} |      0.01 |         0.0001
     1 | {1, 1}   | {f,f} |      0.01 |         0.0001
   ...
    49 | {49, 49} | {f,f} |      0.01 |         0.0001
    50 | {50, 50} | {f,f} |      0.01 |         0.0001
   ...
    97 | {97, 97} | {f,f} |      0.01 |         0.0001
    98 | {98, 98} | {f,f} |      0.01 |         0.0001
    99 | {99, 99} | {f,f} |      0.01 |         0.0001
(100 rows)
    
```

<div class="pgContent"><p>

    Ceci confirme qu'il y a 100 combinaisons distinctes dans les deux
    colonnes, et que leur fréquence est pratiquement identique (fréquence de
    1% frequency pour les deux). La fréquence de base est la fréquence
    calculée par les statistiques par colonne, comme si il n'y avait pas de
    statistiques multi-colonnes. S'il y avait des valeurs NULL dans une des
    colonnes, cela se serait vu dans la colonne
    <code class="structfield">nulls</code>.
   </p><p>
    Lors de l'estimation de la sélectivité, le planificateur applique toutes
    les conditions sur les éléments de la liste <acronym class="acronym">MCV</acronym>, puis
    additionne les fréquences de celles qui correspondent. Voir
    <code class="function">mcv_clauselist_selectivity</code> dans
    <code class="filename">src/backend/statistics/mcv.c</code> pour les détails.
   </p><p>
    Comparé aux dépendances fonctionnelles, les listes <acronym class="acronym">MCV</acronym>
    ont deux avantages majeurs. Tout d'abord, la liste enregistre les valeurs
    réelles, rendant possible la décision des combinaisons compatibles.

    </p></div>

```sql
EXPLAIN (ANALYZE, TIMING OFF) SELECT * FROM t WHERE a = 1 AND b = 10;
                                 QUERY PLAN
---------------------------------------------------------------------------
 Seq Scan on t  (cost=0.00..195.00 rows=1 width=8) (actual rows=0 loops=1)
   Filter: ((a = 1) AND (b = 10))
   Rows Removed by Filter: 10000
    
```

<div class="pgContent"><p>

    Ensuite, les listes <acronym class="acronym">MCV</acronym> gèrent un plus grand nombre de
    types de clause, pas uniquement les clauses d'égalité comme les
    dépendances fonctionnelles. Voir par exemple la requête d'intervalle,
    présentée précédemment :

    </p></div>

```sql
EXPLAIN (ANALYZE, TIMING OFF, BUFFERS OFF) SELECT * FROM t WHERE a = 1 AND b = 10;
                                QUERY PLAN
---------------------------------------------------------------------------
 Seq Scan on t  (cost=0.00..195.00 rows=1 width=8) (actual rows=0.00 loops=1)
   Filter: ((a <= 49) AND (b > 49))
   Rows Removed by Filter: 10000
    
```

<div class="pgContent"><p>

   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="row-estimation-examples.html" title="69.1. Exemples d&#x27;estimation des lignes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 69.1. Exemples d&#x27;estimation des lignes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="planner-stats-details.html" title="Chapitre 69. Comment le planificateur utilise les statistiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/multivariate-statistics-examples.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="planner-stats-security.html" title="69.3. Statistiques de l&#x27;optimiseur et sécurité">69.3. Statistiques de l&#x27;optimiseur et sécurité <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/multivariate-statistics-examples.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/planstats.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
