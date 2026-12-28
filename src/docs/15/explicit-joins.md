---
title: "14.3. Contrôler le planificateur avec des clauses JOIN explicites"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="performance-tips.html">Conseils sur les performances</a></span> » <span class="breadcrumb-node">Contrôler le planificateur avec des clauses <code class="literal">JOIN</code>
   explicites</span><div class="supported-versions">Supported Versions: <a href="../18/explicit-joins.html">18</a> / <a href="../17/explicit-joins.html">17</a> / <a href="../16/explicit-joins.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 14.2. Statistiques utilisées par le planificateur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/explicit-joins.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="populate.html" title="14.4. Remplir une base de données">14.4. Remplir une base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 14\.3\. Contrôler le planificateur avec des clauses <code class="literal">JOIN</code> explicites { id="EXPLICIT-JOINS" }

<div class="pgContent"><a id="id-1.5.13.6.2" class="indexterm"></a><p>
   Il est possible de contrôler le planificateur de requêtes jusqu'à un certain
   point en utilisant une syntaxe <code class="literal">JOIN</code> explicite. Pour
   voir en quoi ceci est important, nous avons besoin d'un peu de théorie.
  </p><p>
   Dans une simple requête de jointure, telle que :

   </p></div>

```sql
SELECT * FROM a, b, c WHERE a.id = b.id AND b.ref = c.id;
```

<div class="pgContent"><p>

   le planificateur est libre de joindre dans n'importe quel ordre les tables indiquées.
   Par exemple, il peut générer un plan de requête joignant
   A à B par la condition <code class="literal">WHERE</code> <code class="literal">a.id =
   b.id</code>, puis joignant C à cette table jointe par
   l'autre condition <code class="literal">WHERE</code>. Ou il peut joindre B à C,
   puis le résultat avec A. Ou il peut joindre A
   à C, puis les joindre avec B, mais cela serait inefficace, puisque
   le produit cartésien complet de A et C devra être formé alors qu'il n'y a
   pas de condition applicable dans la clause <code class="literal">WHERE</code> pour
   optimiser cette jointure. (Toutes les jointures dans
   l'exécuteur <span class="productname">PostgreSQL</span> se produisent entre deux
   tables, il est donc nécessaire de construire le résultat de
   l'une ou de l'autre de ces façons). Le point important est que ces
   différentes possibilités de jointures donnent des résultats sémantiquement
   équivalents, mais peuvent avoir des coûts d'exécution extrêmement
   différents. Le planificateur va donc toutes les explorer pour trouver
   le plan de requête le plus efficace.
  </p><p>
   Quand une requête n'implique que deux ou trois tables, il y a peu
   d'ordres de jointures à considérer. Mais le nombre d'ordres de jointures
   possibles grandit de façon exponentielle quand le nombre
   de tables augmente. Au-delà d'environ dix tables en entrée, il n'est plus
   possible de faire une recherche exhaustive de toutes les possibilités, et
   même la planification de six ou sept tables peut prendre une durée gênante.
   Avec trop de tables en entrée, le planificateur
   <span class="productname">PostgreSQL</span> basculera d'une recherche exhaustive
   à une recherche <em class="firstterm">génétique</em> probabiliste depuis un
   nombre limité de possibilités (la limite de bascule est définie par le
   paramètre <a class="xref" href="runtime-config-query.html#GUC-GEQO-THRESHOLD">geqo_threshold</a>). La recherche
   génétique prend moins de temps, mais elle ne trouvera pas nécessairement
   le meilleur plan possible.
  </p><p>
   Quand la requête implique des jointures externes, le planificateur est
   moins libre qu'avec des jointures internes. Par exemple,
   considérez :

   </p></div>

```sql
SELECT * FROM a LEFT JOIN (b JOIN c ON (b.ref = c.id)) ON (a.id = b.id);
```

<div class="pgContent"><p>

   Bien qu'à première vue les conditions de cette requête semblent
   similaires à l'exemple précédent, les sémantiques sont différentes, car
   une ligne doit être émise pour chaque ligne de A qui sans ligne
   correspondante dans la jointure entre B et C. Le planificateur n'a alors
   pas le choix dans l'ordre de la jointure  : ici, il doit joindre B
   à C, puis joindre A au résultat. En conséquence, cette requête prend moins de
   temps à planifier que la requête précédente. Dans d'autres cas, le
   planificateur peut arriver à déterminer que plus d'un ordre de
   jointure est sûr. Par exemple, étant donné :

   </p></div>

```sql
SELECT * FROM a LEFT JOIN b ON (a.bid = b.id) LEFT JOIN c ON (a.cid = c.id);
```

<div class="pgContent"><p>

   il est valide de joindre A en premier soit à B, soit à C. Actuellement, seul
   un <code class="literal">FULL JOIN</code> contraint complètement l'ordre de
   jointure. En pratique, la plupart des cas impliquant un <code class="literal">LEFT
   JOIN</code> ou un <code class="literal">RIGHT JOIN</code> peuvent être réarrangés
   jusqu'à un certain degré.
  </p><p>
   Sémantiquement, la syntaxe d'une jointure interne explicite (<code class="literal">INNER JOIN</code>,
   <code class="literal">CROSS JOIN</code> ou <code class="literal">JOIN</code>) revient
   à lister les relations en entrée du
   <code class="literal">FROM</code>, donc sans contraindre l'ordre de la jointure.
  </p><p>
   Même si la plupart des types de <code class="literal">JOIN</code> ne sont pas complètement
   contraignantes pour l'ordre de jointure, il est possible de forcer le
   planificateur de requête de <span class="productname">PostgreSQL</span>
   de les considérer comme contraignantes.
   Par exemple, ces trois
   requêtes sont logiquement équivalentes :

   </p></div>

```sql
SELECT * FROM a, b, c WHERE a.id = b.id AND b.ref = c.id;
SELECT * FROM a CROSS JOIN b CROSS JOIN c WHERE a.id = b.id AND b.ref = c.id;
SELECT * FROM a JOIN (b JOIN c ON (b.ref = c.id)) ON (a.id = b.id);
```

<div class="pgContent"><p>

   Mais si nous disons au planificateur d'honorer l'ordre des
   <code class="literal">JOIN</code>, la deuxième et la troisième prendront moins de
   temps à planifier que la première. Cet effet n'est pas inquiétant pour
   seulement trois tables, mais cela pourrait bien nous aider avec un nombre
   important de tables.
  </p><p>
   Pour forcer le planificateur à suivre l'ordre de jointure des
   <code class="literal">JOIN</code> explicites, passez le paramètre
   <a class="xref" href="runtime-config-query.html#GUC-JOIN-COLLAPSE-LIMIT">join_collapse_limit</a> à 1 (d'autres valeurs possibles
   sont discutées plus bas).
  </p><p>
   Vous n'avez pas besoin de restreindre l'ordre de jointure pour diminuer le
   temps de recherche car il est correct d'utiliser des opérateurs
   <code class="literal">JOIN</code> parmi les éléments d'une liste
   <code class="literal">FROM</code>. Par exemple, considérez :

</p></div>

```sql
SELECT * FROM a CROSS JOIN b, c, d, e WHERE ...;
```

<div class="pgContent"><p>

   Avec <code class="varname">join_collapse_limit</code> = 1, le planificateur est
   forcé de joindre A à B avant la jointure aux autres tables, mais
   sans restreindre ses choix par ailleurs. Dans cet exemple, le nombre d'ordres de
   jointures possibles est réduit par un facteur de cinq.
  </p><p>
   Cette technique pour restreindre la recherche du planificateur peut servir à
   réduire les temps de planification et aiguiller le
   planificateur vers un bon plan de requête. Si le planificateur choisit spontanément un
   mauvais ordre de jointure, vous pouvez le forcer à choisir un
   meilleur via la syntaxe <code class="literal">JOIN</code>  --  à supposer
   que vous connaissiez un meilleur ordre. Il faut tester.
  </p><p>
   Un problème très proche et affectant le temps de planification est le
   regroupement de sous-requêtes dans leurs requêtes parentes. Par exemple,
   considérez :

   </p></div>

```sql
SELECT *
FROM x, y,
    (SELECT * FROM a, b, c WHERE quelquechose) AS ss
WHERE quelquechosedautre;
```

<div class="pgContent"><p>

   Cette situation peut apparaître lors de l'utilisation d'une vue contenant
   une jointure ; la règle <code class="literal">SELECT</code> de la vue sera
   insérée à la place de la référence de la vue, produisant une requête
   comme celle ci-dessus. Normalement, le planificateur essaiera
   de regrouper la sous-requête avec son parent, donnant :

   </p></div>

```sql
SELECT * FROM x, y, a, b, c WHERE quelquechose AND quelquechosedautre;
```

<div class="pgContent"><p>

   Ceci donne généralement un meilleur plan que planifier séparément
   la sous-requête. (Par exemple, grâce aux clauses <code class="literal">WHERE</code>
   externes, joindre X à A peut éliminer d'entrée
   un bon nombre de lignes de A, évitant ainsi le besoin de générer la
   totalité de la sous-requête). Mais en même temps, nous avons accru le
   temps de planification ; ici, nous avons un problème de jointure à
   cinq tables remplaçant un problème de deux jointures séparées à trois
   tables. À cause de l'augmentation exponentielle du nombre de possibilités,
   ceci fait une grande différence. Le planificateur essaie d'éviter de se
   retrouver coincé dans des problèmes de recherche de grosses jointures en
   ne regroupant pas une sous-requête si plus de
   <code class="varname">from_collapse_limit</code> éléments sont la résultante de la
   requête parent. Vous pouvez arbitrer entre le temps de planification et la
   qualité du plan en ajustant ce paramètre à la hausse ou à la baisse.
  </p><p>
   <a class="xref" href="runtime-config-query.html#GUC-FROM-COLLAPSE-LIMIT">from_collapse_limit</a> et <a class="xref" href="runtime-config-query.html#GUC-JOIN-COLLAPSE-LIMIT">join_collapse_limit</a> sont nommés de façon similaire car
   ils font pratiquement la même chose : le premier contrôle le
   moment où le planificateur <span class="quote">« <span class="quote">aplatira</span> »</span> les sous-requêtes, et
   le second contrôle quand aplatir les jointures explicites.
   Typiquement, vous définirez <code class="varname">join_collapse_limit</code>
   à la même valeur que <code class="varname">from_collapse_limit</code> (de façon à ce que les
   jointures explicites et les sous-requêtes agissent de la même façon) ou
   vous affecterez <code class="varname">join_collapse_limit</code> à 1 (si vous
   voulez contrôler l'ordre de jointure par des jointures explicites). Mais vous
   pouvez les définir différemment en essayant de configurer
   finement la relation entre le temps de planification et le temps
   d'exécution.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 14.2. Statistiques utilisées par le planificateur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/explicit-joins.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="populate.html" title="14.4. Remplir une base de données">14.4. Remplir une base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/explicit-joins.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/perform.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
