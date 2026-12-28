---
title: "9.24. Comparaisons de ligne et de tableau"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Comparaisons de ligne et de tableau</span><div class="supported-versions">Supported Versions: <a href="../18/functions-comparisons.html">18</a> / <a href="../17/functions-comparisons.html">17</a> / <a href="../16/functions-comparisons.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-subquery.html" title="9.23. Expressions de sous-requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.23. Expressions de sous-requêtes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-comparisons.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-srf.html" title="9.25. Fonctions renvoyant des ensembles">9.25. Fonctions renvoyant des ensembles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.24\. Comparaisons de ligne et de tableau { id="FUNCTIONS-COMPARISONS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-comparisons.html#FUNCTIONS-COMPARISONS-IN-SCALAR">9.24.1. <code class="literal">IN</code></a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#id-1.5.8.30.15">9.24.2. <code class="literal">NOT IN</code></a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#id-1.5.8.30.16">9.24.3. <code class="literal">ANY</code>/<code class="literal">SOME</code> (array)</a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#id-1.5.8.30.17">9.24.4. <code class="literal">ALL</code> (array)</a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#ROW-WISE-COMPARISON">9.24.5. Comparaison de constructeur de lignes</a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#COMPOSITE-TYPE-COMPARISON">9.24.6. Comparaison de type composite</a></span></dt></dl></div><a id="id-1.5.8.30.2" class="indexterm"></a><a id="id-1.5.8.30.3" class="indexterm"></a><a id="id-1.5.8.30.4" class="indexterm"></a><a id="id-1.5.8.30.5" class="indexterm"></a><a id="id-1.5.8.30.6" class="indexterm"></a><a id="id-1.5.8.30.7" class="indexterm"></a><a id="id-1.5.8.30.8" class="indexterm"></a><a id="id-1.5.8.30.9" class="indexterm"></a><a id="id-1.5.8.30.10" class="indexterm"></a><a id="id-1.5.8.30.11" class="indexterm"></a><a id="id-1.5.8.30.12" class="indexterm"></a><p>
Cette section décrit plusieurs constructions spécialisées pour réaliser
plusieurs comparaisons entre des groupes de valeurs. Ces formes sont
syntaxiquement en relation avec les formes de sous-requêtes de la section
précédente, mais n'impliquent pas de sous-requêtes. Les formes qui
impliquent des sous-expressions de tableau sont des extensions
<span class="productname">PostgreSQL</span> ; le reste est compatible avec
la norme <acronym class="acronym">SQL</acronym>. Toutes les formes d'expression documentées
dans cette section renvoient des résultats booléens (true/false).
</p></div>

### 9\.24\.1\. <code class="literal">IN</code> { id="FUNCTIONS-COMPARISONS-IN-SCALAR" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> IN (<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
</pre><p>
 Le côté droit est une liste entre parenthèses d'expressions. Le
 résultat est <span class="quote">« <span class="quote">true</span> »</span> si le résultat de l'expression côté gauche
 est égal à une des expressions côté droit. Cette notation est un raccourci
 pour

 </p><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> = <em class="replaceable"><code>value1</code></em>
OR
<em class="replaceable"><code>expression</code></em> = <em class="replaceable"><code>value2</code></em>
OR
...
 </pre><p>
</p><p>
 Notez que si l'expression côté gauche renvoie NULL ou s'il n'existe pas de
 valeurs identiques côté droit et qu'au moins une expression côté droit
 renvoie NULL, le résultat de la construction <code class="token">IN</code> sera NULL,
 et non pas false. Ceci est en accord avec les règles SQL habituelles pour
 les combinaisons booléennes de valeurs NULL.
</p></div>

### 9\.24\.2\. <code class="literal">NOT IN</code> { id="id-1.5.8.30.15" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> NOT IN (<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
</pre><p>
 Le côté droit est une liste entre parenthèses d'expressions. Le
 résultat est <span class="quote">« <span class="quote">true</span> »</span> si le résultat de l'expression côté gauche
 est différent à toutes les expressions côté droit. Cette notation est un
 raccourci pour

 </p><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> &lt;&gt; <em class="replaceable"><code>value1</code></em>
AND
<em class="replaceable"><code>expression</code></em> &lt;&gt; <em class="replaceable"><code>value2</code></em>
AND
...
 </pre><p>
</p><p>
 Notez que si l'expression côté gauche renvoie NULL ou s'il n'existe pas de
 valeurs identiques côté droit et qu'au moins une expression côté droit
 renvoie NULL, le résultat de la construction <code class="token">NOT IN</code> sera
 NULL, et non pas true comme on pourrait s'y attendre. Ceci est en accord
 avec les règles SQL habituelles pour les combinaisons booléennes de valeurs
 NULL.
</p><div class="tip"><h3 class="title">Astuce</h3><p>
  <code class="literal">x NOT IN y</code> est équivalent à <code class="literal">NOT (x IN
   y)</code> dans tous les cas. Néanmoins, les valeurs NULL risquent bien
  plus souvent de tromper le novice lorsqu'il travaille avec <code class="token">NOT
   IN</code> que quand il travaille avec <code class="token">IN</code>. Il est préférable
  d'exprimer votre condition de façon positive si possible.
 </p></div></div>

### 9\.24\.3\. <code class="literal">ANY</code>/<code class="literal">SOME</code> (array) { id="id-1.5.8.30.16" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> <em class="replaceable"><code>operator</code></em> ANY (<em class="replaceable"><code>array expression</code></em>)
<em class="replaceable"><code>expression</code></em> <em class="replaceable"><code>operator</code></em> SOME (<em class="replaceable"><code>array expression</code></em>)
</pre><p>
 Le côté droit est une expression entre parenthèses, qui doit renvoyer une
 valeur de type tableau. L'expression côté gauche est évaluée et comparée à
 chaque élément du tableau en utilisant l'opérateur
 <em class="replaceable"><code>operator</code></em> indiqué, qui doit renvoyer un résultat
 booléen. Le résultat de <code class="token">ANY</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si
 aucun résultat true n'est obtenu. Le résultat vaut <span class="quote">« <span class="quote">false</span> »</span> si
 aucun résultat true n'est trouvé (y compris dans le cas où le tableau a
 zéro élément).
</p><p>
 Si l'expression de tableau renvoie un tableau NULL, le résultat de
 <code class="token">ANY</code> sera NULL. Si l'expression côté gauche renvoie NULL, le
 résultat de <code class="token">ANY</code> est habituellement NULL (bien qu'un
 opérateur de comparaison non strict pourrait renvoyer un résultat
 différent). De plus, si le tableau côté droit contient des éléments NULL et
 qu'aucun résultat de la comparaison ne renvoie true, le résultat d'
 <code class="token">ANY</code> sera NULL, et non pas false (encore une fois, en
 supposant un opérateur de comparaison strict). Ceci est en accord avec les
 règles SQL habituelles pour la combinaison booléenne de valeurs NULL.
</p><p>
 <code class="token">SOME</code> est un synonyme pour <code class="token">ANY</code>.
</p></div>

### 9\.24\.4\. <code class="literal">ALL</code> (array) { id="id-1.5.8.30.17" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> <em class="replaceable"><code>operator</code></em> ALL (<em class="replaceable"><code>array expression</code></em>)
</pre><p>
 Le côté droit est une expression entre parenthèses, qui doit renvoyer une
 valeur de type tableau. L'expression côté gauche est évaluée et comparée à
 chaque élément du tableau en utilisant l'opérateur
 <em class="replaceable"><code>operator</code></em> indiqué, qui doit renvoyer un résultat
 booléen. Le résultat de <code class="token">ALL</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si
 toutes les comparaisons ramènent true (y compris dans le cas où le tableau
 a zéro élément). Le résultat vaut <span class="quote">« <span class="quote">false</span> »</span> si au moins un
 résultat false est trouvé.
</p><p>
 Si l'expression de tableau renvoie un tableau NULL, le résultat de
 <code class="token">ALL</code> sera NULL. Si l'expression côté gauche renvoie NULL, le
 résultat de <code class="token">ALL</code> est habituellement NULL (bien qu'un
 opérateur de comparaison non strict pourrait renvoyer un résultat
 différent). De plus, si le tableau côté droit contient au moins un élément
 NULL et qu'aucun résultat de la comparaison ne renvoie false, le résultat
 de <code class="token">ALL</code> sera NULL, et non pas true (encore une fois, en
 supposant un opérateur de comparaison strict). Ceci est en accord avec les
 règles SQL habituelles pour la combinaison booléenne de valeurs NULL.
</p></div>

### 9\.24\.5\. Comparaison de constructeur de lignes { id="ROW-WISE-COMPARISON" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> <em class="replaceable"><code>row_constructor</code></em>
</pre><p>
 Chaque côté est un constructeur de lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>.
 Les deux constructeurs de lignes doivent avoir le même nombre de champs.
 L'<em class="replaceable"><code>opérateur</code></em> indiqué est appliqué à chaque paire
 de champs correspondant. (Comme les champs pourraient être de types
 différents, ceci signifie qu'un opérateur spécifique différent pourrait être
 sélectionné pour chaque paire.)
 Tous les opérateurs sélectionnés doivent être les membres
 d'une classe d'opérateur B-tree ou être l'inverse d'un membre
 <code class="literal">=</code> d'une classe d'opérateur B-tree, ceci signifiant
 que la comparaison de constructeur de lignes est seulement possible
 quand l'opérateur <em class="replaceable"><code>operator</code></em> est
 <code class="literal">=</code>,
 <code class="literal">&lt;&gt;</code>,
 <code class="literal">&lt;</code>,
 <code class="literal">&lt;=</code>,
 <code class="literal">&gt;</code> ou
 <code class="literal">&gt;=</code>, ou a une sémantique similaire à l'une d'entre
 elles.
</p><p>
 Les cas <code class="literal">=</code> et <code class="literal">&lt;&gt;</code> fonctionnent
 légèrement différemment des autres. Les deux lignes sont considérées égales
 si tous leurs membres correspondant sont non NULL et égaux ; les
 lignes sont différentes si un des membres correspondant est non NULL et
 différent ; sinon le résultat de la comparaison est inconnu (NULL).
</p><p>
 Pour les cas <code class="literal">&lt;</code>, <code class="literal">&lt;=</code>,
 <code class="literal">&gt;</code> et <code class="literal">&gt;=</code>, les éléments de ligne
 sont comparés de gauche à droite, en s'arrêtant  dès qu'une paire
 d'éléments différents ou NULL est trouvée. Si un des éléments est NULL, le
 résultat de la comparaison est inconnu (NULL) ,; sinon la comparaison
 de cette paire d'éléments détermine le résultat. Par exemple,
 <code class="literal">ROW(1,2,NULL) &lt; ROW(1,3,0)</code> renvoie true, et non pas
 NULL, parce que la troisième paire d'éléments n'est pas considérée.
</p><div class="note"><h3 class="title">Note</h3><p>
  Avant <span class="productname">PostgreSQL</span> 8.2, les cas
  <code class="literal">&lt;</code>, <code class="literal">&lt;=</code>, <code class="literal">&gt;</code>
  et <code class="literal">&gt;=</code> n'étaient pas gérés par la spécification SQL.
  Une comparaison comme <code class="literal">ROW(a,b) &lt; ROW(c,d)</code> était
  implémentée comme <code class="literal">a &lt; c AND b &lt; d</code> alors que le
  comportement correct est équivalent à <code class="literal">a &lt; c OR (a = c AND b
   &lt; d)</code>.
 </p></div><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> IS DISTINCT FROM <em class="replaceable"><code>row_constructor</code></em>
</pre><p>
 Cette construction est similaire à une comparaison de ligne
 <code class="literal">&lt;&gt;</code> mais elle ne renvoie pas NULL pour des entrées
 NULL. À la place, toute valeur NULL est considérée différente (distincte
 de) toute valeur non NULL, et deux valeurs NULL sont considérées égales
 (non distinctes). De ce fait, le résultat sera soit true, soit false, mais
 jamais NULL.
</p><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> IS NOT DISTINCT FROM <em class="replaceable"><code>row_constructor</code></em>
</pre><p>
 Cette construction est similaire à une comparaison de ligne
 <code class="literal">=</code> mais elle ne renvoie pas NULL pour des entrées NULL. À
 la place, toute valeur NULL est considérée différente (distincte de) toute
 valeur non NULL, et deux valeurs NULL sont considérés égales (non
 distinctes). De ce fait, le résultat sera toujours soit true soit false,
 mais jamais NULL.
</p></div>

### 9\.24\.6\. Comparaison de type composite { id="COMPOSITE-TYPE-COMPARISON" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>record</code></em> <em class="replaceable"><code>operator</code></em> <em class="replaceable"><code>record</code></em>
</pre><p>
 La spécification SQL requiert que la comparaison de lignes renvoie NULL si
 le résultat depend de la comparaison de deux valeurs NULL, ou d'un NULL et
 d'un non NULL. <span class="productname">PostgreSQL</span> le fait seulement lors
 de la comparaison des résultats de deux constructeurs de ligne (comme dans
 <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.24.5. Comparaison de constructeur de lignes">Section 9.24.5</a>) ou lors de la comparaison d'un
 constructeur de ligne et de la sortie d'une sous-requête (comme dans <a class="xref" href="functions-subquery.html" title="9.23. Expressions de sous-requêtes">Section 9.23</a>). Dans les autres contextes où les valeurs
 de deux types composites sont comparées, deux valeurs NULL sont considérées
 égales et un NULL est considéré plus grand qu'un non NULL. Ceci est
 nécessaire pour avoir un tri et une indexation cohérentes pour les types
 composites.
</p><p>
 Chaque côté est évalué, puis comparé ligne par ligne. Les comparaisons de
 type composite sont autorisées quand l'opérateur
 <em class="replaceable"><code>operator</code></em> vaut
 <code class="literal">=</code>,
 <code class="literal">&lt;&gt;</code>,
 <code class="literal">&lt;</code>,
 <code class="literal">&lt;=</code>,
 <code class="literal">&gt;</code> ou
 <code class="literal">&gt;=</code>,
 ou a une sémantique similaire à ces derniers. (Pour être précis, un
 opérateur peut être un opérateur de comparaison de ligne s'il est membre
 d'une classe d'opérateurs B-tree, ou s'il est la négation du membre
 <code class="literal">=</code> d'une classe d'opérateurs B-tree.) Le comportement par
 défaut des opérateurs ci-dessus est identique à celui de <code class="literal">IS [ NOT
  ] DISTINCT FROM</code> pour les constructeurs de lignes (voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.24.5. Comparaison de constructeur de lignes">Section 9.24.5</a>).
</p><p>
 Pour supporter la comparaison des lignes qui incluent des éléments sans une
 classe d'opérateurs B-tree par défaut, les opérateurs suivants sont définis
 pour la comparaison de type composite :
 <code class="literal">*=</code>,
 <code class="literal">*&lt;&gt;</code>,
 <code class="literal">*&lt;</code>,
 <code class="literal">*&lt;=</code>,
 <code class="literal">*&gt;</code> et
 <code class="literal">*&gt;=</code>.
 Ces opérateurs comparent la représentation binaire interne de deux lignes.
 Les deux lignes peuvent avoir une représentation binaire différente même si
 la comparaison des deux lignes avec l'opérateur d'égalité est vraie.
 L'ordre des lignes sous ces opérateurs de comparaison est déterministique,
 mais sans sens. Ces opérateurs sont utilisés en interne pour les vues
 matérialisées et peuvent se révéler utile pour d'autres buts spécialisés
 tels que la réplication et la déduplication de B-Tree (voir <a class="xref" href="btree-implementation.html#BTREE-DEDUPLICATION" title="67.4.3. Dédoublement">Section 67.4.3</a>). Ils n'ont pas pour but d'être utilisés
 dans l'écriture de requêtes.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-subquery.html" title="9.23. Expressions de sous-requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.23. Expressions de sous-requêtes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-comparisons.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-srf.html" title="9.25. Fonctions renvoyant des ensembles">9.25. Fonctions renvoyant des ensembles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/functions-comparisons.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-comparisons.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
