---
title: "14.1. Utiliser EXPLAIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="performance-tips.html">Conseils sur les performances</a></span> » <span class="breadcrumb-node">Utiliser <code class="command">EXPLAIN</code></span><div class="supported-versions">Supported Versions: <a href="../18/using-explain.html">18</a> / <a href="../17/using-explain.html">17</a> / <a href="../16/using-explain.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 14. Conseils sur les performances</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/using-explain.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">14.2. Statistiques utilisées par le planificateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 14\.1\. Utiliser <code class="command">EXPLAIN</code> { id="USING-EXPLAIN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="using-explain.html#USING-EXPLAIN-BASICS">14.1.1. Concepts d'<code class="command">EXPLAIN</code></a></span></dt><dt><span class="sect2"><a href="using-explain.html#USING-EXPLAIN-ANALYZE">14.1.2. <code class="command">EXPLAIN ANALYZE</code></a></span></dt><dt><span class="sect2"><a href="using-explain.html#USING-EXPLAIN-CAVEATS">14.1.3. Avertissements</a></span></dt></dl></div><a id="id-1.5.13.4.2" class="indexterm"></a><a id="id-1.5.13.4.3" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> réalise un <em class="firstterm">plan de
   requête</em> pour chaque requête qu'il reçoit. Choisir le bon plan
   correspondant à la structure de la requête et aux propriétés des données
   est absolument critique pour de bonnes performances, donc le système
   inclut un <em class="firstterm">planificateur</em> ou
   <em class="firstterm">optimiseur</em> complexe qui tente de choisir les bons
   plans. Vous pouvez utiliser la commande <a class="link" href="sql-explain.html" title="EXPLAIN"><code class="command">EXPLAIN</code></a> pour voir quel
   plan de requête le planificateur crée pour une requête particulière. La
   lecture du plan est un art qui requiert de l'expérience pour le maîtriser,
   mais cette section essaie de couvrir les bases.
  </p><p>
   Les exemples dans cette section sont tirés de la base de données pour les
   tests de régression après avoir effectué un <code class="command">VACUUM
   ANALYZE</code>, avec les sources de la version de développement 9.3.
   Vous devriez obtenir des résultats similaires si vous essayez les exemples
   vous-même, mais vos estimations de coût et de nombre de lignes pourraient
   légèrement varier parce que les statistiques d'<code class="command">ANALYZE</code>
   sont basées sur des échantillons aléatoires, et parce que les coûts sont
   dépendants de la plateforme utilisée.
  </p><p>
   Les exemples utilisent le format de sortie par défaut
   (<span class="quote">« <span class="quote">text</span> »</span>) d'<code class="command">EXPLAIN</code>, qui est compact et
   pratique pour la lecture. Si vous voulez utiliser la sortie
   d'<code class="command">EXPLAIN</code> avec un programme pour une analyse
   ultérieure, vous devriez utiliser un des formats de sortie au format
   machine (XML, JSON ou YAML) à la place.
  </p></div>

### 14\.1\.1\. Concepts d'<code class="command">EXPLAIN</code> { id="USING-EXPLAIN-BASICS" }

<div class="pgContent"><p>
    La structure d'un plan de requête est un arbre de <em class="firstterm">nœuds
    de plan</em>. Les nœuds de bas niveau sont les nœuds
    de parcours : ils renvoient les lignes brutes d'une table. Il existe
    différents types de nœuds de parcours pour les différentes méthodes
    d'accès aux tables : parcours séquentiel, parcours d'index et
    parcours d'index bitmap. Il y a également des ensembles de lignes qui ne
    proviennent pas de tables, avec par exemple des clauses
    <code class="literal">VALUES</code> ainsi que des fonctions renvoyant des ensembles
    dans un <code class="literal">FROM</code>, qui ont leurs propres types de
    nœuds de parcours. Si la requête requiert des jointures,
    agrégations, tris ou d'autres opérations sur les lignes brutes, ce seront
    des nœuds supplémentaires au-dessus des nœuds de parcours
    pour réaliser ces opérations. Encore une fois, il existe plus d'une façon
    de réaliser ces opérations, donc différents types de nœuds peuvent
    aussi apparaître ici. La sortie d'<code class="command">EXPLAIN</code> comprend une
    ligne pour chaque nœud dans l'arbre du plan, montrant le type de
    nœud basique avec les estimations de coût que le planificateur a
    faites pour l'exécution de ce nœud du plan. Des lignes
    supplémentaires peuvent apparaître, indentées par rapport à la ligne de
    résumé du nœud, pour montrer les propriétés supplémentaires du
    nœud. La première ligne (le nœud tout en haut) comprend le
    coût d'exécution total estimé pour le plan ; c'est ce nombre que le
    planificateur cherche à minimiser.
   </p><p>
    Voici un exemple trivial, juste pour montrer à quoi ressemble
    l'affichage.

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1;

                         QUERY PLAN
-------------------------------------------------------------
 Seq Scan on tenk1  (cost=0.00..458.00 rows=10000 width=244)</pre><p>
   </p><p>
    Puisque la requête n'a pas de clause <code class="literal">WHERE</code>, il faut
    parcourir toutes les lignes de la table, c'est pourquoi le planificateur
    a choisi d'utiliser un plan avec un simple parcours séquentiel. Les
    nombres affichés entre parenthèses sont (de gauche à droite) :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Coût estimé du lancement. Cela correspond au temps passé avant que
       l'affichage de la sortie ne commence, par exemple le temps de faire un
       tri dans un nœud de tri ;
      </p></li><li class="listitem"><p>
       Coût total estimé. Cela suppose que le nœud du plan d'exécution est
       exécuté entièrement, c'est-à-dire que toutes les lignes disponibles
       sont récupérées. En pratique, un nœud parent peut arrêter la
       récupération de toutes les lignes disponibles avant la fin
       (voir l'exemple <code class="literal">LIMIT</code> ci-dessous) ;
      </p></li><li class="listitem"><p>
       Nombre de lignes estimé en sortie par ce nœud de plan. Encore une fois,
       on suppose que le nœud est exécuté entièrement.
      </p></li><li class="listitem"><p>
       Largeur moyenne estimée (en octets) des lignes en sortie par ce nœud du
       plan.
      </p></li></ul></div><p>
   </p><p>
    Les coûts sont mesurés en unités arbitraires déterminées par les
    paramètres de coût du planificateur (voir <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-CONSTANTS" title="20.7.2. Constantes de coût du planificateur">Section 20.7.2</a>). La pratique habituelle est
    de mesurer les coûts en unité de récupération de pages disque ;
    autrement dit, <a class="xref" href="runtime-config-query.html#GUC-SEQ-PAGE-COST">seq_page_cost</a> est initialisé à
    <code class="literal">1.0</code> par convention et les autres paramètres de coût
    sont relatifs à cette valeur. Les exemples de cette section sont exécutés
    avec les paramètres de coût par défaut.
   </p><p>
    Il est important de comprendre que le coût d'un nœud de haut niveau inclut
    le coût de tous les nœuds fils. Il est aussi important de réaliser que le
    coût reflète seulement les éléments d'importance pour le planificateur.
    En particulier, le coût ne considère pas le temps dépensé dans la
    transmission des lignes de résultat au client, ce qui pourrait être un
    facteur important dans le temps réel passé ; mais le planificateur
    l'ignore parce qu'il ne peut pas le changer en modifiant le plan
    (chaque plan correct sortira le même ensemble de lignes).
   </p><p>
    La valeur <code class="literal">rows</code> est un peu difficile car il ne s'agit
    pas du nombre de lignes traitées ou parcourues par le plan de nœuds, mais
    plutôt le nombre émis par le nœud. C'est habituellement moins, reflétant
    la sélectivité estimée des conditions de la clause
    <code class="literal">WHERE</code> qui sont appliquées au nœud. Idéalement, les
    estimations des lignes de haut niveau seront une approximation des
    nombres de lignes déjà renvoyées, mises à jour, supprimées par la
    requête.
   </p><p>
    Quand un <code class="command">UPDATE</code>, un <code class="command">DELETE</code> ou un
    <code class="command">MERGE</code> affecte
    une hiérarchie d'héritage, la sortie pourrait ressembler à ceci :

    </p><pre class="screen">EXPLAIN UPDATE parent SET f2 = f2 + 1 WHERE f1 = 101;

                                              QUERY PLAN
-------------------------------------------------------------------​-----------------------------------
 Update on parent  (cost=0.00..24.59 rows=0 width=0)
   Update on parent parent_1
   Update on child1 parent_2
   Update on child2 parent_3
   Update on child3 parent_4
   -&gt;  Result  (cost=0.00..24.59 rows=4 width=14)
         -&gt;  Append  (cost=0.00..24.54 rows=4 width=14)
               -&gt;  Seq Scan on parent parent_1  (cost=0.00..0.00 rows=1 width=14)
                     Filter: (f1 = 101)
               -&gt;  Index Scan using child1_pkey on child1 parent_2  (cost=0.15..8.17 rows=1 width=14)
                     Index Cond: (f1 = 101)
               -&gt;  Index Scan using child2_pkey on child2 parent_3  (cost=0.15..8.17 rows=1 width=14)
                     Index Cond: (f1 = 101)
               -&gt;  Index Scan using child3_pkey on child3 parent_4  (cost=0.15..8.17 rows=1 width=14)
                     Index Cond: (f1 = 101)</pre><p>

    Dans cet exemple, le nœud Update doit prendre en compte les trois tables
    filles ainsi que la table parente mentionnée dans la requête. Donc il y a
    quatre sous-plans de parcours en entrée, un par table. Pour plus de
    clarté, le nœud Update est annoté pour afficher les tables cibles
    spécifiques à mettre à jour, dans le même ordre que les sous-plans
    correspondants.
   </p><p>
    Le <code class="literal">Temps de planification (Planning time)</code> affiché est
    le temps qu'il a fallu pour générer le plan d'exécution de la requête
    analysée et pour l'optimiser. Cela n'inclut ni le temps de réécriture ni
    le temps d'analyse.
   </p><p>
    Pour revenir à notre exemple :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1;

                         QUERY PLAN
-------------------------------------------------------------
 Seq Scan on tenk1  (cost=0.00..458.00 rows=10000 width=244)</pre><p>
   </p><p>
    Ces nombres sont directement dérivés. Si vous faites :

    </p><pre class="screen">SELECT relpages, reltuples FROM pg_class WHERE relname = 'tenk1';</pre><p>

    vous trouverez que <code class="classname">tenk1</code> a 358 blocs disque et
    10000 lignes. Le coût estimé est calculé avec (nombre de blocs lus *
    <a class="xref" href="runtime-config-query.html#GUC-SEQ-PAGE-COST">seq_page_cost</a>) + (lignes parcourues * <a class="xref" href="runtime-config-query.html#GUC-CPU-TUPLE-COST">cpu_tuple_cost</a>). Par défaut,
    <code class="varname">seq_page_cost</code> vaut 1,0 et
    <code class="varname">cpu_tuple_cost</code> vaut 0,01. Donc le coût estimé est de
    (358 * 1,0) + (10000 * 0,01), soit 458.
   </p><p>
    Maintenant, modifions la requête originale pour ajouter une condition
    <code class="literal">WHERE</code> :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 WHERE unique1 &lt; 7000;

                         QUERY PLAN
------------------------------------------------------------
 Seq Scan on tenk1  (cost=0.00..483.00 rows=7001 width=244)
   Filter: (unique1 &lt; 7000)</pre><p>

    Notez que l'affichage d'<code class="command">EXPLAIN</code> montre la clause
    <code class="literal">WHERE</code> appliquée comme une condition de
    <span class="quote">« <span class="quote">filtre</span> »</span> rattachée au nœud de parcours séquentiel ;
    ceci signifie que le nœud de plan vérifie la condition pour chaque ligne
    qu'il parcourt et ne conserve que celles qui satisfont la condition.
    L'estimation des lignes en sortie a baissé à cause de la clause
    <code class="literal">WHERE</code>. Néanmoins, le parcours devra toujours visiter
    les 10000 lignes, donc le coût n'a pas baissé ; en fait, il a un peu
    augmenté(par 10000 * <a class="xref" href="runtime-config-query.html#GUC-CPU-OPERATOR-COST">cpu_operator_cost</a> pour être
    exact) dans le but de refléter le temps CPU supplémentaire dépensé pour
    vérifier la condition <code class="literal">WHERE</code>.
   </p><p>
    Le nombre réel de lignes que cette requête sélectionnera est 7000, mais
    l'estimation <code class="literal">rows</code> est approximative. Si vous tentez de
    dupliquer cette expérience, vous obtiendrez probablement une estimation
    légèrement différente ; de plus, elle changera après chaque commande
    <code class="command">ANALYZE</code> parce que les statistiques produites par
    <code class="command">ANALYZE</code> sont prises à partir d'un extrait au hasard de
    la table.
   </p><p>
    Maintenant, rendons la condition plus restrictive :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 WHERE unique1 &lt; 100;

                                  QUERY PLAN
------------------------------------------------------------------------------
 Bitmap Heap Scan on tenk1  (cost=5.07..229.20 rows=101 width=244)
   Recheck Cond: (unique1 &lt; 100)
   -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=101 width=0)
         Index Cond: (unique1 &lt; 100)</pre><p>

    Ici, le planificateur a décidé d'utiliser un plan en deux étapes : le
    nœud en bas du plan visite un index pour trouver l'emplacement des lignes
    correspondant à la condition de l'index, puis le nœud du plan du dessus
    récupère réellement ces lignes de la table. Récupérer séparément les
    lignes est bien plus coûteux que de les lire séquentiellement, mais comme
    toutes les pages de la table n'ont pas à être visitées, cela revient
    toujours moins cher qu'un parcours séquentiel (la raison de l'utilisation
    d'un plan à deux niveaux est que le nœud du plan du dessus trie les
    emplacements des lignes identifiées par l'index dans l'ordre physique
    avant de les lire pour minimiser les coûts des récupérations séparées. Le
    <span class="quote">« <span class="quote">bitmap</span> »</span> mentionné dans les noms de nœuds est le mécanisme
    qui s'occupe du tri).
   </p><p>
    Maintenant, ajoutons une autre condition à la clause
    <code class="literal">WHERE</code> :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 WHERE unique1 &lt; 100 AND stringu1 = 'xxx';

                                  QUERY PLAN
------------------------------------------------------------------------------
 Bitmap Heap Scan on tenk1  (cost=5.04..229.43 rows=1 width=244)
   Recheck Cond: (unique1 &lt; 100)
   Filter: (stringu1 = 'xxx'::name)
   -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=101 width=0)
         Index Cond: (unique1 &lt; 100)</pre><p>

    L'ajout de la condition <code class="literal">stringu1 = 'xxx'</code> réduit
    l'estimation du nombre de lignes renvoyées, mais pas son coût, car il
    faut toujours parcourir le même ensemble de lignes. Notez que la clause
    <code class="literal">stringu1</code> ne peut être appliquée comme une condition
    d'index car l'index ne porte que sur la colonne
    <code class="literal">unique1</code>. À la place, un filtre a été appliqué sur les
    lignes récupérées par l'index. C'est pourquoi le coût a légèrement
    augmenté pour refléter la vérification supplémentaire.
   </p><p>

    Dans certains cas, le planificateur préfèrera un plan
    <span class="quote">« <span class="quote">simple</span> »</span> d'index :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 WHERE unique1 = 42;

                                 QUERY PLAN
-----------------------------------------------------------------------------
 Index Scan using tenk1_unique1 on tenk1  (cost=0.29..8.30 rows=1 width=244)
   Index Cond: (unique1 = 42)</pre><p>

    Dans ce type de plan, les lignes de la table sont récupérées dans l'ordre
    de l'index, ce qui les rend encore plus coûteuses à récupérer, mais il y
    en a tellement peu que le coût supplémentaire pour trier l'ordre des
    lignes n'est pas rentable. Vous verrez principalement ce type de plan
    pour les requêtes qui ne récupèrent qu'une seule ligne, ou pour les
    requêtes qui ont une condition <code class="literal">ORDER BY</code> qui correspond
    à l'ordre de l'index, car cela ne nécessite aucune étape supplémentaire
    pour satisfaire l'<code class="literal">ORDER BY</code>. Dans cet exemple, ajouter
    <code class="literal">ORDER BY unique1</code> ferait que l'optimiseur utilise le
    même plan parce que l'index fournit déjà implicitement le tri requis.
   </p><p>
    L'optimiseur peut exécuter une clause <code class="literal">ORDER BY</code> de
    plusieurs façons. L'exemple ci-dessus montre qu'une clause de tri peut
    être effectué implicitement. L'optimiseur peut aussi ajouter une étape de
    tri (<code class="literal">sort</code>) explicite :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 ORDER BY unique1;
                            QUERY PLAN
-------------------------------------------------------------------
 Sort  (cost=1109.39..1134.39 rows=10000 width=244)
   Sort Key: unique1
   -&gt;  Seq Scan on tenk1  (cost=0.00..445.00 rows=10000 width=244)</pre><p>

    Si une partie du plan garantit un ordre sur un préfixe des clés de tri
    requises, alors l'optimiseur peut décider à la place d'utiliser une étape
    de tri incrémental (<code class="literal">incremental sort</code>) :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 ORDER BY four, ten LIMIT 100;
                                              QUERY PLAN
-------------------------------------------------------------------​-----------------------------------
 Limit  (cost=521.06..538.05 rows=100 width=244)
   -&gt;  Incremental Sort  (cost=521.06..2220.95 rows=10000 width=244)
         Sort Key: four, ten
         Presorted Key: four
         -&gt;  Index Scan using index_tenk1_on_four on tenk1  (cost=0.29..1510.08 rows=10000 width=244)</pre><p>

    Comparé aux tris habituels, le tri incrémental permet de renvoyer les
    lignes avant que l'ensemble du résultat ne soit trié, ce qui permet en
    particulier des optimisations avec les requêtes utilisant la clause
    <code class="literal">LIMIT</code>. Il peut aussi réduire l'utilisation de la
    mémoire et la probabilité d'envoyer des tris sur disque, mais cela a un
    coût : une surcharge pour répartir l'ensemble de lignes résultats
    dans plusieurs groupes de tri.
   </p><p>
    S'il y a des index sur plusieurs colonnes référencées dans la clause
    <code class="literal">WHERE</code>, le planificateur pourrait choisir d'utiliser
    une combinaison binaire (AND et OR) des index :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 WHERE unique1 &lt; 100 AND unique2 &gt; 9000;

                                      QUERY PLAN
 -------------------------------------------------------------------------------------
 Bitmap Heap Scan on tenk1  (cost=25.08..60.21 rows=10 width=244)
    Recheck Cond: ((unique1 &lt; 100) AND (unique2 &gt; 9000))
   -&gt;  BitmapAnd  (cost=25.08..25.08 rows=10 width=0)
         -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=101 width=0)
                Index Cond: (unique1 &lt; 100)
         -&gt;  Bitmap Index Scan on tenk1_unique2  (cost=0.00..19.78 rows=999 width=0)
                Index Cond: (unique2 &gt; 9000)</pre><p>

    Mais ceci requiert de visiter plusieurs index, donc ce n'est pas
    nécessairement un gain comparé à l'utilisation d'un seul index et au
    traitement de l'autre condition par un filtre. Si vous variez les
    échelles de valeurs impliquées, vous vous apercevrez que le plan change
    en accord.
   </p><p>
    Voici un exemple montrant les effets d'un <code class="literal">LIMIT</code> :

    </p><pre class="screen">EXPLAIN SELECT * FROM tenk1 WHERE unique1 &lt; 100 AND unique2 &gt; 9000 LIMIT 2;

                                     QUERY PLAN
-------------------------------------------------------------------------------------
 Limit  (cost=0.29..14.48 rows=2 width=244)
   -&gt;  Index Scan using tenk1_unique2 on tenk1  (cost=0.29..71.27 rows=10 width=244)
         Index Cond: (unique2 &gt; 9000)
         Filter: (unique1 &lt; 100)</pre><p>
   </p><p>
    C'est la même requête qu'au-dessus, mais avec l'ajout de
    <code class="literal">LIMIT</code>, ce qui fait que toutes les lignes ne seront pas
    récupérées, et donc que le planificateur change sa façon de procéder.
    Notez que le coût total ainsi que le nombre de lignes du nœud de parcours
    d'index sont affichés comme si le nœud devait être exécuté entièrement.
    Cependant, le nœud Limit s'attend à s'arrêter après avoir récupéré
    seulement un cinquième de ces lignes, c'est pourquoi son coût total n'est
    qu'un cinquième du coût précédent, ce qui est le vrai coût estimé de la
    requête. Ce plan est préférable à l'ajout d'un nœud Limit au plan
    précédent, car le Limit ne pourrait pas empêcher le coût de départ du
    parcours d'index Bitmap, ce qui augmenterait le coût d'environ 25 unités
    avec cette approche.
   </p><p>
    Maintenant, essayons de joindre deux tables, en utilisant les colonnes
    dont nous avons discuté :

</p><pre class="screen">EXPLAIN SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 &lt; 10 AND t1.unique2 = t2.unique2;

                                       QUERY PLAN
 --------------------------------------------------------------------------------------
 Nested Loop  (cost=4.65..118.62 rows=10 width=488)
   -&gt;  Bitmap Heap Scan on tenk1 t1  (cost=4.36..39.47 rows=10 width=244)
         Recheck Cond: (unique1 &lt; 10)
         -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..4.36 rows=10 width=0)
               Index Cond: (unique1 &lt; 10)
   -&gt;  Index Scan using tenk2_unique2 on tenk2 t2  (cost=0.29..7.91 rows=1 width=244)
          Index Cond: (unique2 = t1.unique2)</pre><p>
   </p><p>
    Dans ce plan, nous avons un nœud de jointure en boucle imbriquée sur deux
    parcours de tables en entrée. L'indentation des lignes de sommaire des
    nœuds reflète la structure en arbre du plan. Le premier nœud, ou nœud
    <span class="quote">« <span class="quote">externe</span> »</span>, utilise le même parcours de bitmap que celui vu
    précédemment, et donc ses coût et nombre de lignes sont les mêmes que ce
    que l'on aurait obtenu avec <code class="literal">SELECT ... WHERE unique1 &lt;
    10</code>, car la même clause <code class="literal">WHERE</code>
    <code class="literal">unique1 &lt; 10</code> est appliquée à ce nœud. La clause
    <code class="literal">t1.unique2 = t2.unique2</code> n'a pas encore d'intérêt, elle
    n'affecte donc pas le nombre de lignes du parcours externe. Le nœud de
    jointure en boucle imbriquée s'exécutera sur le deuxième nœud, ou nœud
    <span class="quote">« <span class="quote">interne</span> »</span>, pour chaque ligne obtenue du nœud externe. Les
    valeurs de colonne de la ligne externe courante peuvent être utilisées
    dans le parcours interne ; ici, la valeur
    <code class="literal">t1.unique2</code> de la ligne externe est disponible, et on
    peut obtenir un plan et un coût similaires à ce que l'on a vu plus haut
    pour le cas simple <code class="literal">SELECT ... WHERE t2.unique2 =
    <em class="replaceable"><code>constant</code></em></code>.(Le coût estimé est ici un
    peu plus faible que celui vu précédemment, en prévision de la mise en
    cache des données durant les parcours d'index répétés sur
    <code class="literal">t2</code>.) Les coûts du nœud correspondant à la boucle sont
    ensuite initialisés sur la base du coût du parcours externe, avec une
    répétition du parcours interne pour chaque ligne externe (ici 10 * 7,91),
    plus un petit temps CPU pour traiter la jointure.
   </p><p>
    Dans cet exemple, le nombre de lignes en sortie de la jointure est
    identique au nombre de lignes des deux parcours, mais ce n'est pas vrai
    en règle générale car vous pouvez avoir des clauses
    <code class="literal">WHERE</code> mentionnant les deux tables et qui, donc,
    peuvent seulement être appliquées au point de jointure, et non pas aux
    parcours d'index. Voici un exemple :

    </p><pre class="screen">EXPLAIN SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 &lt; 10 AND t2.unique2 &lt; 10 AND t1.hundred &lt; t2.hundred;

                                      QUERY PLAN
--------------------------------------------------------------------------------------
 Nested Loop  (cost=4.65..49.46 rows=33 width=488)
   Join Filter: (t1.hundred &lt; t2.hundred)
   -&gt;  Bitmap Heap Scan on tenk1 t1  (cost=4.36..39.47 rows=10 width=244)
         Recheck Cond: (unique1 &lt; 10)
         -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..4.36 rows=10 width=0)
               Index Cond: (unique1 &lt; 10)
   -&gt;  Materialize  (cost=0.29..8.51 rows=10 width=244)
         -&gt;  Index Scan using tenk2_unique2 on tenk2 t2  (cost=0.29..8.46 rows=10 width=244)
               Index Cond: (unique2 &lt; 10)</pre><p>

    La condition <code class="literal">t1.hundred &lt; t2.hundred</code> ne peut être
    testée dans l'index <code class="literal">tenk2_unique2</code>, elle est donc
    appliquée au nœud de jointure. Cela réduit l'estimation du nombre de
    lignes dans le nœud de jointure, mais ne change aucun parcours d'entrée.
   </p><p>
    Notez qu'ici le planificateur a choisi de matérialiser la relation interne
    de la jointure en plaçant un nœud Materialize au-dessus. Cela signifie
    que le parcours d'index de <code class="literal">t2</code> ne sera réalisé qu'une
    seule fois, même si le nœud de jointure par boucle imbriquée va lire dix
    fois les données, une fois par ligne de la relation externe. Le nœud
    Materialize conserve les données en mémoire lors de leur première
    lecture, puis renvoie les données depuis la mémoire à chaque lecture
    supplémentaire.
   </p><p>
    Quand vous utilisez des jointures externes, vous pouvez voir des nœuds de
    plan de jointure avec à la fois des conditions <span class="quote">« <span class="quote">Join Filter</span> »</span>
    et <span class="quote">« <span class="quote">Filter</span> »</span> simples attachées. Les conditions <span class="quote">« <span class="quote">Join
    Filter</span> »</span> viennent des clauses de jointures externes
    <code class="literal">ON</code>, pour qu'une ligne ne satisfaisant pas la condition
    <span class="quote">« <span class="quote">Join Filter</span> »</span> puisse toujours être récupérée comme une ligne
    NULL. Mais une condition <span class="quote">« <span class="quote">Filter</span> »</span> simple est appliquée après
    la règle de jointure externe et supprime donc les lignes de manière
    inconditionnelle. Dans une jointure interne, il n'y a pas de différence
    sémantique entre ces types de filtres.
   </p><p>
    Si nous changeons un peu la sélectivité de la requête, on pourrait obtenir
    un plan de jointure très différent :

    </p><pre class="screen">EXPLAIN SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 &lt; 100 AND t1.unique2 = t2.unique2;

                                        QUERY PLAN
------------------------------------------------------------------------------------------
 Hash Join  (cost=230.47..713.98 rows=101 width=488)
    Hash Cond: (t2.unique2 = t1.unique2)
    -&gt;  Seq Scan on tenk2 t2  (cost=0.00..445.00 rows=10000 width=244)
    -&gt;  Hash  (cost=229.20..229.20 rows=101 width=244)
           -&gt;  Bitmap Heap Scan on tenk1 t1  (cost=5.07..229.20 rows=101 width=244)
                Recheck Cond: (unique1 &lt; 100)
                -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=101 width=0)
                     Index Cond: (unique1 &lt; 100)</pre><p>
   </p><p>
    Ici, le planificateur a choisi d'utiliser une jointure de hachage, dans
    laquelle les lignes d'une table sont entrées dans une table de hachage en
    mémoire, après quoi l'autre table est parcourue et la table de hachage
    est sondée pour faire correspondre chaque ligne. Notez encore une fois
    comment l'indentation reflète la structure du plan : le parcours
    d'index bitmap sur <code class="literal">tenk1</code> est l'entrée du nœud de
    hachage, qui construit la table de hachage. C'est alors retourné au nœud
    de jointure de hachage, qui lit les lignes depuis le plan du fils externe
    et cherche dans la table de hachage pour chaque ligne.
   </p><p>
    Un autre type de jointure possible est la jointure d'assemblage, illustrée
    ici :

    </p><pre class="screen">EXPLAIN SELECT *
FROM tenk1 t1, onek t2
WHERE t1.unique1 &lt; 100 AND t1.unique2 = t2.unique2;

                                        QUERY PLAN
------------------------------------------------------------------------------------------
 Merge Join  (cost=198.11..268.19 rows=10 width=488)
   Merge Cond: (t1.unique2 = t2.unique2)
   -&gt;  Index Scan using tenk1_unique2 on tenk1 t1  (cost=0.29..656.28 rows=101 width=244)
         Filter: (unique1 &lt; 100)
   -&gt;  Sort  (cost=197.83..200.33 rows=1000 width=244)
         Sort Key: t2.unique2
         -&gt;  Seq Scan on onek t2  (cost=0.00..148.00 rows=1000 width=244)</pre><p>
   </p><p>
    La jointure d'assemblage nécessite que les données en entrée soient triées
    sur la clé de jointure. Dans ce plan, les données de
    <code class="literal">tenk1</code> sont triées grâce à l'utilisation d'un parcours
    d'index pour visiter les lignes dans le bon ordre, mais un parcours
    séquentiel suivi d'un tri sont préférables pour <code class="literal">onek</code>,
    car il y a beaucoup plus de lignes à visiter dans cette table.
    (Un parcours séquentiel suivi d'un tri bat fréquemment un parcours
    d'index pour trier de nombreuses lignes, du fait des accès disques non
    séquentiels requis par le parcours d'index.)
   </p><p>
    Une façon de rechercher des plans différents est de forcer le
    planificateur à oublier certaines stratégies qu'il aurait trouvées moins
    coûteuses en utilisant les options d'activation (enable)/désactivation
    (disable) décrites dans la <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-ENABLE" title="20.7.1. Configuration de la méthode du planificateur">Section 20.7.1</a>
    (c'est un outil complexe, mais utile ; voir aussi la <a class="xref" href="explicit-joins.html" title="14.3. Contrôler le planificateur avec des clauses JOIN explicites">Section 14.3</a>). Par exemple, si nous n'étions pas convaincus
    qu'un parcours séquentiel suivi d'un tri soit la meilleure façon de
    parcourir la table <code class="literal">onek</code> dans l'exemple précédent, nous
    pourrions essayer

    </p><pre class="screen">SET enable_sort = off;
EXPLAIN SELECT *
FROM tenk1 t1, onek t2
 WHERE t1.unique1 &lt; 100 AND t1.unique2 = t2.unique2;

                                         QUERY PLAN
 ------------------------------------------------------------------------------------------
 Merge Join  (cost=0.56..292.65 rows=10 width=488)
   Merge Cond: (t1.unique2 = t2.unique2)
   -&gt;  Index Scan using tenk1_unique2 on tenk1 t1  (cost=0.29..656.28 rows=101 width=244)
         Filter: (unique1 &lt; 100)
   -&gt;  Index Scan using onek_unique2 on onek t2  (cost=0.28..224.79 rows=1000 width=244)</pre><p>

    ce qui montre que le planificateur pense que le tri de
    <code class="literal">onek</code> par un parcours d'index est plus coûteux
    d'environ 12% par rapport à un parcours séquentiel suivi d'un tri. Bien
    sûr, la question suivante est de savoir s'il a raison sur ce point. Nous
    pourrions vérifier cela en utilisant <code class="command">EXPLAIN ANALYZE</code>,
    comme expliqué ci-dessous.
   </p></div>

### 14\.1\.2\. <code class="command">EXPLAIN ANALYZE</code> { id="USING-EXPLAIN-ANALYZE" }

<div class="pgContent"><p>
    Il est possible de vérifier l'exactitude des estimations du planificateur
    en utilisant l'option <code class="literal">ANALYZE</code> de
    <code class="command">EXPLAIN</code>. Avec cette option, <code class="command">EXPLAIN</code>
    exécute vraiment la requête, puis affiche le vrai nombre de lignes et les
    vrais temps passés dans chaque nœud, avec ceux estimés par un simple
    <code class="command">EXPLAIN</code>. Par exemple, nous pourrions avoir un résultat
    tel que :

    </p><pre class="screen">EXPLAIN ANALYZE SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 &lt; 10 AND t1.unique2 = t2.unique2;

                                                           QUERY PLAN
---------------------------------------------------------------------------------------------------------------------------------
 Nested Loop  (cost=4.65..118.62 rows=10 width=488) (actual time=0.128..0.377 rows=10 loops=1)
   -&gt;  Bitmap Heap Scan on tenk1 t1  (cost=4.36..39.47 rows=10 width=244) (actual time=0.057..0.121 rows=10 loops=1)
          Recheck Cond: (unique1 &lt; 10)
          -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..4.36 rows=10 width=0) (actual time=0.024..0.024 rows=10 loops=1)
                Index Cond: (unique1 &lt; 10)
   -&gt;  Index Scan using tenk2_unique2 on tenk2 t2  (cost=0.29..7.91 rows=1 width=244) (actual time=0.021..0.022 rows=1 loops=10)
          Index Cond: (unique2 = t1.unique2)
 Planning time: 0.181 ms
 Execution time: 0.501 ms</pre><p>

    Notez que les valeurs <span class="quote">« <span class="quote">temps réel</span> »</span> sont en millisecondes
    alors que les estimations de <span class="quote">« <span class="quote">coût</span> »</span> sont exprimées dans des
    unités arbitraires ; il y a donc peu de chances qu'elles
    correspondent. L'information qu'il faut généralement rechercher est si le
    nombre de lignes estimées est raisonnablement proche de la réalité. Dans
    cet exemple, les estimations étaient toutes rigoureusement exactes, mais
    c'est en pratique plutôt inhabituel.
   </p><p>
    Dans certains plans de requête, il est possible qu'un nœud de sous-plan
    soit exécuté plus d'une fois. Par exemple, le parcours d'index interne
    est exécuté une fois par ligne externe dans le plan de boucle imbriquée
    ci-dessus. Dans de tels cas, la valeur <code class="literal">loops</code> renvoie
    le nombre total d'exécutions du nœud, et le temps réel et les valeurs des
    lignes affichées sont une moyenne par exécution. Ceci est fait pour que
    les nombres soient comparables avec la façon dont les estimations de
    coûts sont affichées. Multipliez par la valeur de
    <code class="literal">loops</code> pour obtenir le temps total réellement passé
    dans le nœud. Dans l'exemple précédent, le parcours d'index sur
    <code class="literal">tenk2</code> a pris un total de 0,220 milliseconde.
   </p><p>
    Dans certains cas, <code class="command">EXPLAIN ANALYZE</code> affiche des
    statistiques d'exécution supplémentaires après le temps et le nombre de
    lignes de l'exécution d'un nœud du plan. Par exemple, les nœuds de tri et
    de hachage fournissent des informations supplémentaires :

    </p><pre class="screen">EXPLAIN ANALYZE SELECT *
FROM tenk1 t1, tenk2 t2
WHERE t1.unique1 &lt; 100 AND t1.unique2 = t2.unique2 ORDER BY t1.fivethous;

                                                                 QUERY PLAN
--------------------------------------------------------------------------------------------------------------------------------------------
 Sort  (cost=717.34..717.59 rows=101 width=488) (actual time=7.761..7.774 rows=100 loops=1)
    Sort Key: t1.fivethous
    Sort Method: quicksort  Memory: 77kB
    -&gt;  Hash Join  (cost=230.47..713.98 rows=101 width=488) (actual time=0.711..7.427 rows=100 loops=1)
          Hash Cond: (t2.unique2 = t1.unique2)
          -&gt;  Seq Scan on tenk2 t2  (cost=0.00..445.00 rows=10000 width=244) (actual time=0.007..2.583 rows=10000 loops=1)
          -&gt;  Hash  (cost=229.20..229.20 rows=101 width=244) (actual time=0.659..0.659 rows=100 loops=1)
               Buckets: 1024  Batches: 1  Memory Usage: 28kB
               -&gt;  Bitmap Heap Scan on tenk1 t1  (cost=5.07..229.20 rows=101 width=244) (actual time=0.080..0.526 rows=100 loops=1)
                      Recheck Cond: (unique1 &lt; 100)
                      -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=101 width=0) (actual time=0.049..0.049 rows=100 loops=1)
                            Index Cond: (unique1 &lt; 100)
 Planning time: 0.194 ms
 Execution time: 8.008 ms</pre><p>

    Le nœud de tri donne la méthode de tri utilisée (en particulier, si le tri
    s'est effectué en mémoire ou sur disque) ainsi que la quantité de mémoire
    ou d'espace disque requis. Le nœud de hachage montre le nombre de paquets
    de hachage, le nombre de lots ainsi la quantité maximale de mémoire
    utilisée pour la table de hachage (si le nombre de lots est supérieur à
    un, il y aura également l'utilisation de l'espace disque impliqué, mais
    cela n'est pas montré dans cet exemple).
   </p><p>
    Un autre type d'information supplémentaire est le nombre de lignes
    supprimées par une condition de filtrage :

    </p><pre class="screen">EXPLAIN ANALYZE SELECT * FROM tenk1 WHERE ten &lt; 7;

                                                QUERY PLAN
----------------------------------------------------------------------------------------------------------
 Seq Scan on tenk1  (cost=0.00..483.00 rows=7000 width=244) (actual time=0.016..5.107 rows=7000 loops=1)
   Filter: (ten &lt; 7)
   Rows Removed by Filter: 3000
 Planning time: 0.083 ms
 Execution time: 5.905 ms</pre><p>

    Ces nombres peuvent être particulièrement précieux pour les conditions de
    filtres appliquées aux nœuds de jointure. La ligne <span class="quote">« <span class="quote">Rows
    Removed</span> »</span> n'apparaît que si au moins une ligne parcourue, ou une
    ligne potentiellement appairée dans le cas d'un nœud de jointure, est
    rejetée par la condition de filtre.
   </p><p>
    Un cas similaire aux conditions de filtre apparaît avec des parcours
    d'index <span class="quote">« <span class="quote">avec perte</span> »</span>. Par exemple, regardez cette recherche
    de polygone contenant un point spécifique :

    </p><pre class="screen">EXPLAIN ANALYZE SELECT * FROM polygon_tbl WHERE f1 @&gt; polygon '(0.5,2.0)';

                                              QUERY PLAN
------------------------------------------------------------------------------------------------------
 Seq Scan on polygon_tbl  (cost=0.00..1.05 rows=1 width=32) (actual time=0.044..0.044 rows=0 loops=1)
   Filter: (f1 @&gt; '((0.5,2))'::polygon)
   Rows Removed by Filter: 4
 Planning time: 0.040 ms
 Execution time: 0.083 ms</pre><p>

    Le planificateur pense (plutôt correctement) que cette table d'échantillon
    est trop petite pour s'embêter avec un parcours d'index, et utilise donc
    un parcours séquentiel dans lequel toutes les lignes sont rejetées par la
    condition de filtre. Mais si nous forçons l'utilisation d'un parcours
    d'index, nous voyons :

    </p><pre class="screen">SET enable_seqscan TO off;

EXPLAIN ANALYZE SELECT * FROM polygon_tbl WHERE f1 @&gt; polygon '(0.5,2.0)';

                                                        QUERY PLAN
--------------------------------------------------------------------------------------------------------------------------
 Index Scan using gpolygonind on polygon_tbl  (cost=0.13..8.15 rows=1 width=32) (actual time=0.062..0.062 rows=0 loops=1)
   Index Cond: (f1 @&gt; '((0.5,2))'::polygon)
   Rows Removed by Index Recheck: 1
 Planning time: 0.034 ms
 Execution time: 0.144 ms</pre><p>

    L'index retourne une ligne candidate, qui est ensuite rejetée par une
    deuxième vérification de la condition de l'index. Cela arrive car un
    index GiST est <span class="quote">« <span class="quote">avec perte</span> »</span> pour les tests de contenance de
    polygone : il retourne en fait les lignes pour lesquelles les
    polygones chevauchent la cible, ce qui nécessite après coup un test de
    contenance exacte sur ces lignes.
   </p><p>
    <code class="command">EXPLAIN</code> a une option <code class="literal">BUFFERS</code> qui
    peut être utilisée avec <code class="literal">ANALYZE</code> pour obtenir encore
    plus de statistiques d'exécution:

    </p><pre class="screen">EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM tenk1 WHERE unique1 &lt; 100 AND unique2 &gt; 9000;

                                                           QUERY PLAN
---------------------------------------------------------------------------------------------------------------------------------
 Bitmap Heap Scan on tenk1  (cost=25.08..60.21 rows=10 width=244) (actual time=0.323..0.342 rows=10 loops=1)
    Recheck Cond: ((unique1 &lt; 100) AND (unique2 &gt; 9000))
    Buffers: shared hit=15
   -&gt;  BitmapAnd  (cost=25.08..25.08 rows=10 width=0) (actual time=0.309..0.309 rows=0 loops=1)
          Buffers: shared hit=7
          -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.04 rows=101 width=0) (actual time=0.043..0.043 rows=100 loops=1)
                Index Cond: (unique1 &lt; 100)
                Buffers: shared hit=2
          -&gt;  Bitmap Index Scan on tenk1_unique2  (cost=0.00..19.78 rows=999 width=0) (actual time=0.227..0.227 rows=999 loops=1)
                Index Cond: (unique2 &gt; 9000)
                Buffers: shared hit=5
 Planning time: 0.088 ms
 Execution time: 0.423 ms</pre><p>

    Les nombres fournis par <code class="literal">BUFFERS</code> aident à identifier les
    parties de la requête les plus intensives en termes d'entrées sorties.
   </p><p>
    Il faut garder en tête que comme <code class="command">EXPLAIN ANALYZE</code>
    exécute vraiment la requête, tous les effets secondaires se produiront
    comme d'habitude, même si, quel que soit l'affichage de la requête, il
    est remplacé par la sortie des données d'<code class="command">EXPLAIN</code>. Si
    vous voulez analyser une requête modifiant les données sans changer les
    données en table, vous pouvez annuler les modifications après, par
    exemple :

    </p><pre class="screen">BEGIN;
EXPLAIN ANALYZE UPDATE tenk1 SET hundred = hundred + 1 WHERE unique1 &lt; 100;

                                                           QUERY PLAN
--------------------------------------------------------------------------------------------------------------------------------
Update on tenk1  (cost=5.08..230.08 rows=0 width=0) (actual time=3.791..3.792 rows=0 loops=1)
  -&gt;  Bitmap Heap Scan on tenk1  (cost=5.08..230.08 rows=102 width=10) (actual time=0.069..0.513 rows=100 loops=1)
        Recheck Cond: (unique1 &lt; 100)
        Heap Blocks: exact=90
        -&gt;  Bitmap Index Scan on tenk1_unique1  (cost=0.00..5.05 rows=102 width=0) (actual time=0.036..0.037 rows=300 loops=1)
               Index Cond: (unique1 &lt; 100)
Planning Time: 0.113 ms
Execution Time: 3.850 ms

ROLLBACK;</pre><p>
   </p><p>
    Comme vous pouvez le voir dans cet exemple, quand la requête contient une
    commande <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
    <code class="command">DELETE</code> ou <code class="command">MERGE</code>, l'application des changements est faite au
    niveau du nœud principal Insert, Update, Delete ou Merge du plan. Les nœuds du
    plan sous celui-ci effectuent le travail de recherche des anciennes
    lignes et/ou le calcul des nouvelles données. Ainsi, au-dessus, on peut
    voir les mêmes tris de parcours de bitmap déjà vus précédemment, et leur
    sortie est envoyée à un nœud de mise à jour qui stocke les lignes
    modifiées. Il est intéressant de noter que bien que le nœud de
    modification de données puisse prendre une part considérable sur le temps
    d'exécution (ici, c'est la partie la plus gourmande), le planificateur
    n'ajoute rien au coût estimé pour considérer ce travail. C'est dû au fait
    que le travail à effectuer est le même pour chaque plan de requête
    correct, et n'affecte donc pas les décisions du planificateur.
   </p><p>
    La phrase <code class="literal">Planning time</code> affichée par <code class="command">EXPLAIN
    ANALYZE</code> correspond au temps pris pour générer et optimiser le
    plan de requêtes à partir de la requête analysée. Cela n'inclut pas
    l'analyse syntaxique et la réécriture.
   </p><p>

    Le <code class="literal">Temps total d'exécution</code> donné par <code class="command">EXPLAIN
    ANALYZE</code> inclut le temps de démarrage et d'arrêt de l'exécuteur,
    ainsi que le temps d'exécution de tous les triggers pouvant être
    déclenchés, mais n'inclut pas les temps d'analyse, de réécriture ou de
    planification. Le temps passé à exécuter les triggers
    <code class="literal">BEFORE</code>, s'il y en a, est inclus dans le temps passé à
    l'exécution des nœuds Insert, Update ou Delete associés, mais le temps
    passé à exécuter les triggers <code class="literal">AFTER</code> n'est pas compté,
    car les triggers <code class="literal">AFTER</code> sont déclenchés après
    l'achèvement du plan entier. Le temps total passé dans chaque trigger
    (que ce soit <code class="literal">BEFORE</code> ou <code class="literal">AFTER</code>) est
    affiché séparément. Notez que les triggers de contrainte ne seront pas
    exécutés avant la fin de la transaction et par conséquent ne seront pas
    affichés du tout par <code class="command">EXPLAIN ANALYZE</code>.
   </p></div>

### 14\.1\.3\. Avertissements { id="USING-EXPLAIN-CAVEATS" }

<div class="pgContent"><p>
    Il existe deux raisons importantes pour lesquelles les temps d'exécution
    mesurés par <code class="command">EXPLAIN ANALYZE</code> peuvent dévier de
    l'exécution normale de la même requête. Tout d'abord, comme aucune ligne
    n'est réellement envoyée au client, les coûts de conversion réseau et les
    coûts de formatage des entrées/sorties ne sont pas inclus. Ensuite, le
    surcoût de mesure induit par <code class="command">EXPLAIN ANALYZE</code> peut être
    significatif, plus particulièrement sur les machines avec un appel
    système <code class="function">gettimeofday()</code> lent. Vous pouvez utiliser
    l'outil <a class="xref" href="pgtesttiming.html" title="pg_test_timing"><span class="refentrytitle"><span class="application">pg_test_timing</span></span></a> pour mesurer le surcoût du calcul
    du temps sur votre système.
   </p><p>
    Les résultats de <code class="command">EXPLAIN</code> ne devraient pas être
    extrapolés pour des situations autres que celles de vos tests en
    cours ; par exemple, les résultats sur une petite table ne peuvent
    être appliqués à des tables bien plus volumineuses. Les estimations de
    coût du planificateur ne sont pas linéaires et, du coup, il pourrait bien
    choisir un plan différent pour une table plus petite ou plus grande. Un
    exemple extrême est celui d'une table occupant une page disque. Vous
    obtiendrez pratiquement toujours un parcours séquentiel, que des index
    soient disponibles ou non. Le planificateur réalise que cela va
    nécessiter la lecture d'un seul bloc disque pour traiter la table dans
    ce cas, il n'y a donc pas d'intérêt à étendre des lectures de blocs
    supplémentaires pour un index. (Nous voyons cela arriver dans l'exemple
    <code class="literal">polygon_tbl</code> au-dessus.)
   </p><p>
    Ici, ce sont des cas dans lesquels les valeurs réelles et estimées ne
    correspondent pas vraiment, mais qui ne sont pas non plus totalement
    fausses. Un tel cas peut se produire quand un nœud d'exécution d'un plan
    est arrêté par un <code class="literal">LIMIT</code> ou autre chose avec un effet
    similaire. Par exemple, dans la requête <code class="literal">LIMIT</code>
    utilisée précédemment,

    </p><pre class="screen">EXPLAIN ANALYZE SELECT * FROM tenk1 WHERE unique1 &lt; 100 AND unique2 &gt; 9000 LIMIT 2;

                                                          QUERY PLAN
-------------------------------------------------------------------------------------------------------------------------------
 Limit  (cost=0.29..14.71 rows=2 width=244) (actual time=0.177..0.249 rows=2 loops=1)
   -&gt;  Index Scan using tenk1_unique2 on tenk1  (cost=0.29..72.42 rows=10 width=244) (actual time=0.174..0.244 rows=2 loops=1)
         Index Cond: (unique2 &gt; 9000)
         Filter: (unique1 &lt; 100)
         Rows Removed by Filter: 287
 Planning time: 0.096 ms
 Execution time: 0.336 ms</pre><p>

    les estimations de coût et de nombre de lignes pour le nœud de parcours
    d'index sont affichées comme s'ils devaient s'exécuter jusqu'à la fin.
    Mais en réalité le nœud Limit arrête la récupération des lignes après la
    deuxième ligne récupérée, et donc le vrai nombre de lignes n'est que de 2
    et le temps d'exécution est moindre que ne le suggérait le coût estimé.
    Ce n'est pas une erreur d'estimation, juste une contradiction entre la
    façon dont l'estimation et les valeurs réelles sont affichées.
   </p><p>
    Les jointures d'assemblage ont également leurs artefacts de mesure qui
    peuvent embrouiller une personne non avertie. Une jointure d'assemblage
    arrêtera la lecture d'une entrée si l'autre entrée est épuisée et que la
    prochaine valeur clé dans la première entrée est supérieure à la dernière
    valeur clé de l'autre entrée ; dans un cas comme ça, il ne peut plus
    y avoir de correspondance et il est donc inutile de parcourir le reste de
    la première entrée. Cela a donc pour conséquence de ne pas lire
    entièrement un des fils, avec des résultats similaires à ceux mentionnés
    pour <code class="literal">LIMIT</code>. De même, si le fils externe (premier fils)
    contient des lignes avec des valeurs de clé dupliquées, le fils externe
    (second fils) est sauvegardé et les lignes correspondant à cette valeur
    clé sont parcourues de nouveau. <code class="command">EXPLAIN ANALYZE</code> compte
    ces émissions répétées de mêmes lignes internes comme si elles étaient de
    vraies lignes supplémentaires. Quand il y a de nombreux doublons
    externes, le nombre réel de lignes affiché pour le nœud de plan du fils
    interne peut être significativement plus grand que le nombre de lignes
    qu'il y a vraiment dans la relation interne.
   </p><p>
    Les nœuds BitmapAnd et BitmapOr affichent toujours un nombre de lignes
    réelles à 0, du fait des limitations d'implémentation.
   </p><p>
    Habituellement, la sortie d'<code class="command">EXPLAIN</code> affichera chaque
    nœud de plan généré par le planificateur de requêtes. Néanmoins, il
    existe des cas où l'exécuteur peut déterminer que certains nœuds n'ont
    pas besoin d'être exécutés car ils ne produisent aucune ligne.
    (Actuellement, ceci peut n'arriver qu'aux nœuds enfants du nœud
    <code class="literal">Append</code> qui parcourt une table partitionnée.) Quand
    cela arrive, ces nœuds sont omis de la sortie de la commande
    <code class="command">EXPLAIN</code> et une annotation <code class="literal">Subplans Removed:
    <em class="replaceable"><code>N</code></em></code> apparaît à la place.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 14. Conseils sur les performances</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/using-explain.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">14.2. Statistiques utilisées par le planificateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/using-explain.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/perform.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
