---
title: "EXPLAIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">EXPLAIN</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-explain.html">17</a> / <a href="../16/sql-explain.html">16</a> / <a href="../15/sql-explain.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-execute.html" title="EXECUTE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-fetch.html" title="FETCH">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">EXECUTE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> FETCH</td></tr></table></div><a id="SQL-EXPLAIN"></a><div class="titlepage"></div><a id="id-1.9.3.148.1" class="indexterm"></a><a id="id-1.9.3.148.2" class="indexterm"></a><a id="id-1.9.3.148.3" class="indexterm"></a></div>

## <span class="refentrytitle">EXPLAIN</span>

<div class="pgContent"><p>EXPLAIN — Afficher le plan d'exécution d'une instruction</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">EXPLAIN [ ( <em class="replaceable"><code>option</code></em> [, ...] ) ] <em class="replaceable"><code>instruction</code></em>

<span class="phrase">où <em class="replaceable"><code>option</code></em> est :</span>

    ANALYZE [ <em class="replaceable"><code>boolean</code></em> ]
    VERBOSE [ <em class="replaceable"><code>boolean</code></em> ]
    COSTS [ <em class="replaceable"><code>boolean</code></em> ]
    SETTINGS [ <em class="replaceable"><code>boolean</code></em> ]
    GENERIC_PLAN [ <em class="replaceable"><code>boolean</code></em> ]
    BUFFERS [ <em class="replaceable"><code>boolean</code></em> ]
    SERIALIZE [ { NONE | TEXT | BINARY } ]
    WAL [ <em class="replaceable"><code>boolean</code></em> ]
    TIMING [ <em class="replaceable"><code>boolean</code></em> ]
    SUMMARY [ <em class="replaceable"><code>boolean</code></em> ]
    MEMORY [ <em class="replaceable"><code>boolean</code></em> ]
    FORMAT { TEXT | XML | JSON | YAML }

  </pre></div>

## Description { id="id-1.9.3.148.7" }

<div class="pgContent"><p>
   Cette commande affiche le plan d'exécution que l'optimiseur de
   <span class="productname">PostgreSQL</span> engendre pour l'instruction fournie.
   Le plan d'exécution décrit le parcours de la (des) table(s) utilisée(s)
   dans la requête  --  parcours séquentiel, parcours d'index, etc.
    -- . Si plusieurs tables sont référencées, il présente également les
   algorithmes de jointures utilisés pour rassembler les lignes issues des
   différentes tables.
  </p><p>
   La partie la plus importante de l'affichage concerne l'affichage des coûts
   estimés d'exécution. Ils représentent l'estimation faite par le
   planificateur des temps d'exécution de la requête (mesuré en une unité de
   coût arbitraire bien que conventionnellement ce sont des lectures de page
   disque). Deux nombres sont affichés : le coût de démarrage, écoulé
   avant que la première ligne soit renvoyée, et le coût d'exécution total,
   nécessaire au renvoi de toutes les lignes. Pour la plupart des requêtes, le
   coût qui importe est celui d'exécution totale. Mais dans certains cas, tel
   que pour une sous-requête dans la clause <code class="literal">EXISTS</code>, le
   planificateur choisira le coût de démarrage le plus court, et non celui
   d'exécution totale (car, de toute façon, l'exécuteur s'arrête après la
   récupération d'une ligne). De même, lors de la limitation des résultats à
   retourner par une clause <code class="literal">LIMIT</code>, la planificateur
   effectue une interpolation entre les deux coûts limites pour choisir le
   plan réellement le moins coûteux.
  </p><p>
   L'option <code class="literal">ANALYZE</code> impose l'exécution de la requête en
   plus de sa planification. De ce fait, les statistiques d'exécution réelle
   sont ajoutées à l'affichage, en incluant le temps total écoulé à chaque
   nœud du plan (en millisecondes) et le nombre total de lignes renvoyées.
   C'est utile pour vérifier la véracité des informations fournies par le
   planificateur.
  </p><div class="important"><h3 class="title">Important</h3><p>
    Il ne faut pas oublier que l'instruction est réellement exécutée avec
    l'option <code class="literal">ANALYZE</code>. Bien qu'<code class="command">EXPLAIN</code>
    inhibe l'affichage des retours d'une commande <code class="command">SELECT</code>,
    les autres effets de l'instruction sont présents. Si <code class="command">EXPLAIN
     ANALYZE</code> doit être utilisé sur une instruction
    <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
    <code class="command">DELETE</code>, <code class="command">MERGE</code>, <code class="command">CREATE TABLE AS</code> ou
    <code class="command">EXECUTE</code> sans que la commande n'affecte les données,
    l'approche suivante peut être envisagée :
    </p><pre class="programlisting">BEGIN;
EXPLAIN ANALYZE ...;
ROLLBACK;
    </pre><p>
   </p></div></div>

## Paramètres { id="id-1.9.3.148.8" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ANALYZE</code></span></dt><dd><p>
      Exécute la commande et affiche les temps d'exécution réels et d'autres
      statistiques. Ce paramètre est par défaut à <code class="literal">FALSE</code>.
     </p></dd><dt><span class="term"><code class="literal">VERBOSE</code></span></dt><dd><p>
      Affiche des informations supplémentaires sur le plan. Cela inclut la
      liste des colonnes en sortie pour chaque nœud du plan, les noms
      des tables et fonctions avec le nom du schéma, les labels des variables
      dans les expressions avec des alias de tables et le nom de chaque
      trigger pour lesquels les statistiques sont affichées. L'identifiant de
      requête sera aussi affiché si une requête a été évaluée, voir <a class="xref" href="runtime-config-statistics.html#GUC-COMPUTE-QUERY-ID">compute_query_id</a> pour plus de détails. Ce paramètre est
      par défaut à <code class="literal">FALSE</code>.
     </p></dd><dt><span class="term"><code class="literal">COSTS</code></span></dt><dd><p>
      Inclut des informations sur le coût estimé au démarrage et au total de
      chaque nœud du plan, ainsi que le nombre estimé de lignes et la
      largeur estimée de chaque ligne. Ce paramètre est par défaut à
      <code class="literal">TRUE</code>.
     </p></dd><dt><span class="term"><code class="literal">GENERIC_PLAN</code></span></dt><dd><p>
      Autorise la requête à contenir des caractères joker de placement
      comme <code class="literal">$1</code>, et génère un plan générique qui ne dépend
      pas de ces paramètres.
      Voir <a class="link" href="sql-prepare.html" title="PREPARE"><code class="command">PREPARE</code></a>
      pour les détails sur les plans génériques et les types de requêtes qui
      acceptent des paramètres.
      Ce paramètre ne peut pas être utilisé en même temps que
      <code class="literal">ANALYZE</code>. Il est à <code class="literal">FALSE</code> par
      défaut.
     </p></dd><dt><span class="term"><code class="literal">BUFFERS</code></span></dt><dd><p>
      Inclut des informations sur l'utilisation des tampons. Spécifiquement,
      inclut le nombre de blocs partagés lus dans la cache, lus en dehors du
      cache, modifiés et écrits, le nombre de blocs locaux lus dans le cache,
      lus en dehors du cache, modifiés, et écrits, et le nombre de blocs
      temporaires lus et écrits, et le temps passé à lire et écrire des blocs
      dans les fichiers de données, dans les blocs locaux et dans les fichiers
      temporaires (en millisecondes) si le paramètre <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-IO-TIMING">track_io_timing</a> est activé. Le terme
      <span class="emphasis"><em>hit</em></span> signifie que la lecture a
      été évitée car le bloc se trouvait déjà dans le cache.
      Les blocs partagés contiennent les données de tables et index
      standards ; les blocs locaux contiennent les tables et index
      temporaires ; les blocs temporaires contiennent les données de
      travail à court terme, comme les tris, les hachages, les nœuds
      Materialize, et des cas similaires. Le nombre de blocs modifiés
      (<span class="emphasis"><em>dirtied</em></span>) indique le nombre de blocs précédemment
      propres qui ont été modifiés par cette requête ; le nombre de
      blocs écrits (<span class="emphasis"><em>written</em></span>) indique le nombre de blocs
      déjà modifiés qui a été enlevé du cache pour être écrit sur disque lors
      de l'exécution de cette requête. Le nombre de blocs affichés pour un
      nœud de niveau supérieur inclut ceux utilisés par tous ses enfants. Dans
      le format texte, seules les valeurs différentes de zéro sont affichées.
      Les informations sur l'utilisation des tampons est inclus automatiquement
      quand <code class="literal">ANALYZE</code> est utilisé.
     </p></dd><dt><span class="term"><code class="literal">SETTINGS</code></span></dt><dd><p>
      Inclut des informations sur les paramètres de configuration. Plus
      précisément, inclut les options affectant l'optimisation des requêtes et
      qui ont des valeurs différentes de leur valeur par défaut. Sa valeur par
      défaut est <code class="literal">FALSE</code>.
     </p></dd><dt><span class="term"><code class="literal">SERIALIZE</code></span></dt><dd><p>
      Inclut des informations sur le coût de
      <em class="firstterm">sérialisation</em> des données en sortie de la
      requête, autrement dit la conversion en format texte ou binaire à
      envoyer au client. Ceci peut être une part significative du temps
      nécessaire pour l'exécution régulière d'une requête, si les fonctions
      en sortie sont coûteuses ou si des valeurs du<acronym class="acronym">TOAST</acronym>
      doivent être récupérées. Le comportement par défaut de
      <code class="command">EXPLAIN</code>, <code class="literal">SERIALIZE NONE</code>, ne
      réalise pas ces conversions. Si <code class="literal">SERIALIZE TEXT</code>
      ou <code class="literal">SERIALIZE BINARY</code> est indiqué, les conversions
      appropriées sont réalisées et le temps passé à le faire est mesuré
      (sauf si <code class="literal">TIMING OFF</code> est indiqué). Si l'option
      <code class="literal">BUFFERS</code> est aussi indiqué, alors tout accès au
      cache impliqué dans les conversions est aussi compté. Cependant,
      en aucun cas, <code class="command">EXPLAIN</code> n'enverra les données
      résultantes au client ; de ce fait, les coûts de transmission sur le
      réseau ne peuvent pas être investigués de cette façon. La sérialisation
      peut seulement être activée quand <code class="literal">ANALYZE</code> est aussi
      activé. Si <code class="literal">SERIALIZE</code> est écrit sans argument,
      <code class="literal">TEXT</code> est la valeur utilisée.
     </p></dd><dt><span class="term"><code class="literal">WAL</code></span></dt><dd><p>
      Inclut des informations sur les génération des enregistrements dans les
      WAL. Spécifiquement, inclut le nombre d'enregistrements, le nombre
      d'images complète de bloc (FPI), la quantité d'octets générés dans
      les WAL et le nombre de fois où les tampons WAL deviennent complets. Dans le
      format texte, seules les valeurs différentes de zéro
      seront affichées. Ce paramètre peut seulement aussi être utilisé quand
      <code class="literal">ANALYZE</code> est aussi activé. Il vaut par défaut
      <code class="literal">FALSE</code>.
     </p></dd><dt><span class="term"><code class="literal">TIMING</code></span></dt><dd><p>
      Inclut le temps réel de démarrage et le temps réel passé dans le nœud en
      sortie. La surcharge de la lecture répétée de l'horloge système peut
      ralentir la requête de façon significative sur certains systèmes, et
      donc il est utile de pouvoir configurer ce paramètre à
      <code class="literal">FALSE</code> quand seuls le décompte réel des lignes est
      nécessaire.  La durée d'exécution complète de la commande est toujours
      mesurée, même si le chronométrage des nœuds est désactivé avec cette
      option. Ce paramètre peut seulement être utilisé quand l'option
      <code class="literal">ANALYZE</code> est aussi activée. La valeur par défaut est
      <code class="literal">TRUE</code>.
     </p></dd><dt><span class="term"><code class="literal">SUMMARY</code></span></dt><dd><p>
      Inclut des informations résumées (par exemple : information de temps
      total) après le plan de la requête.  Les informations résumées sont
      inclues par défaut quand <code class="literal">ANALYZE</code> est utilisé mais
      sinon ne sont pas inclues par défaut, mais peuvent être activées avec
      cette option. Le temps de planification dans <code class="command">EXPLAIN
       EXECUTE</code> inclut le temps nécessaire pour récupérer le plan du
      cache ainsi que le temps nécessaire pour le replanifier, si nécessaire.
     </p></dd><dt><span class="term"><code class="literal">MEMORY</code></span></dt><dd><p>
      Inclut des informations sur la consommation mémoire par la phase
      d'optimisation de la requête. Plus spécifiquement, inclut la quantité
      précise de stockage utilisé par l'optimiseur pour les structures en
      mémoire, ainsi qu'un total de mémoire. Ce paramètre vaut par défaut
      <code class="literal">FALSE</code>.
     </p></dd><dt><span class="term"><code class="literal">FORMAT</code></span></dt><dd><p>
      Indique le format de sortie. Il peut valoir TEXT, XML, JSON ou YAML.
      Toutes les sorties contiennent les mêmes informations, mais les
      programmes pourront plus facilement traiter les sorties autres que TEXT.
      Ce paramètre est par défaut à <code class="literal">TEXT</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>boolean</code></em></span></dt><dd><p>
      Spécifie si l'option sélectionnée doit être activée ou désactivée. Vous
      pouvez écrire <code class="literal">TRUE</code>, <code class="literal">ON</code> ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur de type <em class="replaceable"><code>boolean</code></em> peut
      aussi être omise, auquel cas la valeur sera <code class="literal">TRUE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>instruction</code></em></span></dt><dd><p>
      Toute instruction <code class="command">SELECT</code>, <code class="command">INSERT</code>,
      <code class="command">UPDATE</code>, <code class="command">DELETE</code>,
      <code class="command">MERGE</code>,
      <code class="command">VALUES</code>, <code class="command">EXECUTE</code>,
      <code class="command">DECLARE</code>, <code class="command">CREATE TABLE AS</code> ou
      <code class="command">CREATE MATERIALIZED VIEW AS</code> dont le plan d'exécution
      est souhaité.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.148.9" }

<div class="pgContent"><p>
   La sortie de la commande est une description textuelle du plan sélectionné
   pour la <em class="replaceable"><code>requête</code></em>, annotée en
   option des statistiques d'exécution. <a class="xref" href="using-explain.html" title="14.1. Utiliser EXPLAIN">Section 14.1</a> décrit
   les informations fournies.
  </p></div>

## Notes { id="id-1.9.3.148.10" }

<div class="pgContent"><p>
   Pour permettre au planificateur de requêtes de
   <span class="productname">PostgreSQL</span> de prendre des décisions en étant
   raisonnablement informé pour l'optimisation des requêtes, les données du
   catalogue <a class="link" href="catalog-pg-statistic.html" title="52.51. pg_statistic"><code class="structname">pg_statistic</code></a>
   doivent être à jour pour toutes les tables utilisées dans la requête.
   Habituellement, le <a class="link" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">démon autovacuum</a> s'en
   chargera automatiquement. Mais si une table a eu récemment des changements
   importants dans son contenu, vous pourriez avoir besoin de lancer un
   <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> manuel plutôt
   que d'attendre que l'autovacuum s'occupe des modifications.
  </p><p>
   Pour mesurer le coût d'exécution de chaque nœud dans le plan d'exécution,
   l'implémentation actuelle de la commande <code class="command">EXPLAIN ANALYZE</code>
   ajoute une surcharge de profilage à l'exécution de la requête. En résultat,
   exécuter <code class="command">EXPLAIN ANALYZE</code> sur une requête peut parfois
   prendre un temps significativement plus long que l'exécution de la requête.
   La durée supplémentaire dépend de la nature de la requête ainsi que de la
   plateforme utilisée. Le pire des cas survient pour les nœuds du plan
   nécessitant en eux-même peu de durée d'exécution par exécution et sur les
   machines disposant d'appels systèmes relativement lents pour obtenir
   l'heure du jour.
  </p></div>

## Exemples { id="id-1.9.3.148.11" }

<div class="pgContent"><p>
   Afficher le plan d'une requête simple sur une table d'une seule colonne de
   type <code class="type">integer</code> et 10000 lignes :

   </p><pre class="programlisting">EXPLAIN SELECT * FROM foo;

                       QUERY PLAN
---------------------------------------------------------
 Seq Scan on foo  (cost=0.00..155.00 rows=10000 width=4)
(1 row)
   </pre><p>
  </p><p>
   Voici le même plan, mais formaté avec JSON :
   </p><pre class="programlisting">EXPLAIN (FORMAT JSON) SELECT * FROM foo;
           QUERY PLAN
--------------------------------
 [                             +
   {                           +
     "Plan": {                 +
       "Node Type": "Seq Scan",+
       "Relation Name": "foo", +
       "Alias": "foo",         +
       "Startup Cost": 0.00,   +
       "Total Cost": 155.00,   +
       "Plan Rows": 10000,     +
       "Plan Width": 4         +
     }                         +
   }                           +
 ]
(1 row)
   </pre><p>
  </p><p>
   S'il existe un index et que la requête contient une condition
   <code class="literal">WHERE</code> indexable, <code class="command">EXPLAIN</code> peut
   afficher un plan différent :

   </p><pre class="programlisting">EXPLAIN SELECT * FROM foo WHERE i = 4;

                         QUERY PLAN
--------------------------------------------------------------
 Index Scan using fi on foo  (cost=0.00..5.98 rows=1 width=4)
   Index Cond: (i = 4)
(2 rows)
   </pre><p>
  </p><p>
   Voici le même plan, mais formaté avec YAML :
   </p><pre class="programlisting">
EXPLAIN (FORMAT YAML) SELECT * FROM foo WHERE i='4';
          QUERY PLAN
-------------------------------
 - Plan:                      +
     Node Type: "Index Scan"  +
     Scan Direction: "Forward"+
     Index Name: "fi"         +
     Relation Name: "foo"     +
     Alias: "foo"             +
     Startup Cost: 0.00       +
     Total Cost: 5.98         +
     Plan Rows: 1             +
     Plan Width: 4            +
     Index Cond: "(i = 4)"
(1 row)
   </pre><p>

   L'obtention du format XML est laissé en exercice au lecteur.
  </p><p>
   Voici le même plan avec les coûts supprimés :

   </p><pre class="programlisting">
EXPLAIN (COSTS FALSE) SELECT * FROM foo WHERE i = 4;

        QUERY PLAN
----------------------------
 Index Scan using fi on foo
   Index Cond: (i = 4)
(2 rows)
   </pre><p>
  </p><p>
   Exemple de plan de requête pour une requête utilisant une fonction
   d'agrégat :

   </p><pre class="programlisting">EXPLAIN SELECT sum(i) FROM foo WHERE i &lt; 10;

                             QUERY PLAN
---------------------------------------------------------------------
 Aggregate  (cost=23.93..23.93 rows=1 width=4)
   -&gt;  Index Scan using fi on foo  (cost=0.00..23.92 rows=6 width=4)
         Index Cond: (i &lt; 10)
(3 rows)
   </pre><p>
  </p><p>
   Exemple d'utilisation de <code class="command">EXPLAIN EXECUTE</code> pour afficher
   le plan d'exécution d'une requête préparée :

   </p><pre class="programlisting">PREPARE query(int, int) AS SELECT sum(bar) FROM test
    WHERE id &gt; $1 AND id &lt; $2
    GROUP BY foo;

EXPLAIN ANALYZE EXECUTE query(100, 200);

                                                       QUERY PLAN
-------------------------------------------------------------------------------------
 HashAggregate  (cost=10.77..10.87 rows=10 width=12) (actual time=0.043..0.044 rows=10.00 loops=1)
   Group Key: foo
   Batches: 1  Memory Usage: 24kB
   Buffers: shared hit=4
   -&gt;  Index Scan using test_pkey on test  (cost=0.29..10.27 rows=99 width=8) (actual time=0.009..0.025 rows=99.00 loops=1)
         Index Cond: ((id &gt; 100) AND (id &lt; 200))
         Index Searches: 1
         Buffers: shared hit=4
 Planning Time: 0.244 ms
 Execution Time: 0.073 ms
(7 rows)
   </pre><p>
  </p><p>
   Il est évident que les nombres présentés ici dépendent du contenu effectif
   des tables impliquées. De plus, les nombres, et la stratégie sélectionnée
   elle-même, peuvent différer en fonction de la version de
   <span class="productname">PostgreSQL</span> du fait des améliorations apportées
   au planificateur. Il faut également savoir que la commande
   <code class="command">ANALYZE</code> calcule les statistiques des données à partir
   d'extraits aléatoires ; il est de ce fait possible que les coûts
   estimés soient modifiés après l'exécution de cette commande, alors même la
   distribution réelle des données dans la table n'a pas changé.
  </p><p>
   Notez que l'exemple précédent montrait un plan <span class="quote">« <span class="quote">personnalisé</span> »</span>
   pour les valeurs spécifiques des paramètres données dans
   <code class="command">EXECUTE</code>. Nous pourrions aussi souhaiter voir le plan
   générique pour une requête à paramètre, ce qui peut se faire avec
   <code class="literal">GENERIC_PLAN</code> :

</p><pre class="programlisting">
EXPLAIN (GENERIC_PLAN)
  SELECT sum(bar) FROM test
    WHERE id &gt; $1 AND id &lt; $2
    GROUP BY foo;

                                  QUERY PLAN
-------------------------------------------------------------------​------------
 HashAggregate  (cost=26.79..26.89 rows=10 width=12)
   Group Key: foo
   -&gt;  Index Scan using test_pkey on test  (cost=0.29..24.29 rows=500 width=8)
         Index Cond: ((id &gt; $1) AND (id &lt; $2))
(4 rows)
</pre><p>

   Dans ce cas, l'analyseur détecte correctement que <code class="literal">$1</code>
   et <code class="literal">$2</code> devraient avoir le même type de données que
   <code class="literal">id</code>, donc la manque d'information sur le type de
   paramètre par <code class="command">PREPARE</code> n'était pas un problème. Dans
   d'autres cas, il pourrait être nécessaire de spécifier explicitement les
   types pour les symboles des paramètres, ce qui peut se faire en les
   convertissant. Par exemple :

</p><pre class="programlisting">
EXPLAIN (GENERIC_PLAN)
  SELECT sum(bar) FROM test
    WHERE id &gt; $1::integer AND id &lt; $2::integer
    GROUP BY foo;
</pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.148.12" }

<div class="pgContent"><p>
   L'instruction <code class="command">EXPLAIN</code> n'est pas définie dans le standard
   SQL.
  </p><p>
   La syntaxe suivante était utilisée avant la version 9.0 de
   <span class="productname">PostgreSQL</span> et est toujours acceptée :
</p><pre class="synopsis">
EXPLAIN [ ANALYZE ] [ VERBOSE ] <em class="replaceable"><code>requete</code></em>
</pre><p>
   Notez que, dans cette syntaxe, les options doivent être indiquées dans
   l'ordre exact affiché.
  </p></div>

## Voir aussi { id="id-1.9.3.148.13" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a></span></div>
