---
title: "9.24. Expressions de sous-requêtes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Expressions de sous-requêtes</span><div class="supported-versions">Supported Versions: <a href="../18/functions-subquery.html">18</a> / <strong>17</strong> / <a href="../16/functions-subquery.html">16</a> / <a href="../15/functions-subquery.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-merge-support.html" title="9.23. Fonctions de support pour la commande Merge"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.23. Fonctions de support pour la commande Merge</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-subquery.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-comparisons.html" title="9.25. Comparaisons de ligne et de tableau">9.25. Comparaisons de ligne et de tableau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.24\. Expressions de sous\-requêtes { id="FUNCTIONS-SUBQUERY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-EXISTS">9.24.1. <code class="literal">EXISTS</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-IN">9.24.2. <code class="literal">IN</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-NOTIN">9.24.3. <code class="literal">NOT IN</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-ANY-SOME">9.24.4. <code class="literal">ANY</code>/<code class="literal">SOME</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-ALL">9.24.5. <code class="literal">ALL</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-SINGLE-ROW-COMP">9.24.6. Comparaison de ligne simple</a></span></dt></dl></div><a id="id-1.5.8.30.2" class="indexterm"></a><a id="id-1.5.8.30.3" class="indexterm"></a><a id="id-1.5.8.30.4" class="indexterm"></a><a id="id-1.5.8.30.5" class="indexterm"></a><a id="id-1.5.8.30.6" class="indexterm"></a><a id="id-1.5.8.30.7" class="indexterm"></a><a id="id-1.5.8.30.8" class="indexterm"></a><p>
Cette section décrit les expressions de sous-requêtes, compatible
<acronym class="acronym">SQL</acronym>, et disponible dans
<span class="productname">PostgreSQL</span>. Toutes les formes d'expression
documentées dans cette section renvoient des résultats booléens
(true/false).
</p></div>

### 9\.24\.1\. <code class="literal">EXISTS</code> { id="FUNCTIONS-SUBQUERY-EXISTS" }

<div class="pgContent"><pre class="synopsis">
EXISTS (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 L'argument de <code class="token">EXISTS</code> est une requête
 <code class="command">SELECT</code> arbitraire ou une
 <em class="firstterm">sous-requête</em>. La sous-requête est évaluée pour
 déterminer si elle renvoie des lignes. Si elle renvoie au moins une ligne,
 le résultat de <code class="token">EXISTS</code> est <span class="quote">« <span class="quote">true</span> »</span> ; si la
 sous-requête ne renvoie aucune ligne, le résultat de <code class="token">EXISTS</code>
 est <span class="quote">« <span class="quote">false</span> »</span>.
</p><p>
 La sous-requête peut faire référence à des variables provenant de la
 requête englobante, qui agira comme constantes lors de toute évaluation de
 la sous-requête.
</p><p>
 La sous-requête s'exécutera seulement suffisamment longtemps pour
 déterminer qu'au moins une ligne sera renvoyée. Elle ne sera donc pas
 exécuté entièrement. Il est déconseillé d'écrire une sous-requête qui a des
 effets secondaires (tels qu'appeler des fonctions de séquence)  le
 fait que les effets secondaires surviennent n'est pas prévisible.
</p><p>
 Comme le résultat dépend seulement du fait que des lignes sont renvoyées ou
 pas, et non pas sur le contenu de ces lignes, la liste en sortie de la
 sous-requête n'a pas d'importance. Une convention commune de codage est
 d'écrire tous les tests <code class="literal">EXISTS</code> sous la forme
 <code class="literal">EXISTS(SELECT 1 WHERE ...)</code>. Il existe néanmoins des
 exceptions à cette règle, comme les sous-requêtes qui utilisent
 <code class="token">INTERSECT</code>.
</p><p>
 Cet exemple simple est comme une jointure interne sur
 <code class="literal">col2</code>, mais il produit au plus une ligne pour chaque
 ligne de <code class="literal">tab1</code>, même s'il existe plus lignes
 correspondantes dans <code class="literal">tab2</code> :
 </p><pre class="screen">
SELECT col1
FROM tab1
WHERE EXISTS (SELECT 1 FROM tab2 WHERE col2 = tab1.col2);
 </pre><p>
</p></div>

### 9\.24\.2\. <code class="literal">IN</code> { id="FUNCTIONS-SUBQUERY-IN" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> IN (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 exactement une ligne. L'expression côté gauche est évaluée et comparée à
 chaque ligne du résultat de la sous-requête. Le résultat de
 <code class="token">IN</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si au moins une ligne identique
 est trouvée dans la sous-requête. Le résultat est <span class="quote">« <span class="quote">false</span> »</span> si
 aucune ligne identique n'a été trouvée (y compris dans le cas où la
 sous-requête ne renvoie aucune ligne).
</p><p>
 Notez que si l'expression côté gauche renvoie NULL ou s'il y a aucune
 valeur identique côté droit et au moins une ligne renvoyant NULL côté
 droit, le résultat de la construction <code class="token">IN</code> sera NULL, et non
 pas false. Ceci est en accord avec les règles normales du SQL pour les
 combinaisons booléennes de valeurs NULL.
</p><p>
 Comme avec <code class="token">EXISTS</code>, il est déconseillé de supposer que la
 sous-requête sera complètement évaluée.
</p><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> IN (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté gauche de cette syntaxe de <code class="token">IN</code> est un constructeur de
 ligne, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>. Le
 côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 exactement autant de colonnes qu'il y a d'expressions côté gauche. Les
 expressions du côté gauche sont évaluées et comparées, ligne par ligne, à
 chaque ligne du résultat de la sous-requête. Le résultat de
 <code class="token">IN</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si au moins une ligne identique
 est trouvée dans la sous-requête. Le résultat est <span class="quote">« <span class="quote">false</span> »</span> si
 aucune ligne identique n'est trouvée (y compris le cas où la sous-requête
 ne renvoie aucune ligne).
</p><p>
 Comme d'habitude, les valeurs NULL dans les lignes sont combinées par les
 règles habituelles des expressions SQL booléennes. Deux lignes sont
 considérées égales si tous leurs membres correspondance sont non NULL et
 égaux ; les lignes ne sont pas égales si au moins un membre
 correspondant est non NULL et différent ; sinon le résultat de cette
 comparaison de ligne est inconnue (NULL). Si tous les résultats ligne par
 ligne sont soit différents soit NULL, avec au moins un NULL, alors le
 résultat de <code class="token">IN</code> est NULL.
</p></div>

### 9\.24\.3\. <code class="literal">NOT IN</code> { id="FUNCTIONS-SUBQUERY-NOTIN" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> NOT IN (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 exactement une colonne. L'expression côté gauche est évaluée et comparée à
 chaque ligne du résultat de la sous-requête. Le résultat de <code class="token">NOT
  IN</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si seulement des lignes différentes
 sont trouvées dans la sous-requête (y compris dans le cas où la
 sous-requête ne renvoie pas de lignes). Le résultat vaut
 <span class="quote">« <span class="quote">false</span> »</span> si au moins une ligne identique est trouvée.
</p><p>
 Notez que si l'expression côté gauche renvoie NULL ou s'il n'existe pas de
 valeurs identiques côté droit et qu'au moins une ligne côté droit renvoie
 NULL, le résultat de la construction <code class="token">NOT IN</code> sera NULL, et
 non pas true. Ceci est en accord avec les règles standards du SQL pour les
 combinaisons booléennes de valeurs NULL.
</p><p>
 Tout comme <code class="token">EXISTS</code>, il est déconseillé de supposer que la
 sous-requête sera totalement évaluée.
</p><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> NOT IN (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté gauche de cette syntaxe pour <code class="token">NOT IN</code> est un
 constructeur de lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>. Le côté droit est une sous-requête
 entre parenthèses, qui doit renvoyer exactement autant de colonnes qu'il y
 a d'expressions du côté gauche. Les expressions du côté gauche sont
 évaluées et comparées ligne par ligne pour chaque ligne du résultat de la
 sous-requête. Le résultat de <code class="token">NOT IN</code> vaut <span class="quote">« <span class="quote">true</span> »</span>
 si seules des lignes différentes sont trouvées dans la sous-requête (y
 compris dans le cas où la sous-requête ne renvoie aucune ligne). Le
 résultat vaut <span class="quote">« <span class="quote">false</span> »</span> si aucune ligne identique n'est trouvée.
</p><p>
 Comme d'habitude, les valeurs NULL dans les lignes sont combinées d'après
 les règles standards en SQL pour les expressions booléennes. Deux lignes
 sont considérées identiques si tous leurs membres correspondant sont non
 NULL et égaux ; les lignes sont différentes si au moins un membre
 correspondant est non NULL et différent ; sinon le résultat de cette
 comparaison de lignes est inconnu (NULL). Si tous les résultats ligne par
 ligne sont soit différentes soit NULL, avec au moins un NULL, alors le
 résultat de <code class="token">NOT IN</code> is NULL.
</p></div>

### 9\.24\.4\. <code class="literal">ANY</code>/<code class="literal">SOME</code> { id="FUNCTIONS-SUBQUERY-ANY-SOME" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> <em class="replaceable"><code>operator</code></em> ANY (<em class="replaceable"><code>subquery</code></em>)
<em class="replaceable"><code>expression</code></em> <em class="replaceable"><code>operator</code></em> SOME (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 exactement une colonne. L'expression côté gauche est évaluée et comparée à
 chaque ligne du résultat de la sous-requête en utilisant l'opérateur
 <em class="replaceable"><code>operator</code></em> indiquée, qui doit renvoyer un résultat
 booléen. Le résultat de <code class="token">ANY</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si au
 moins une valeur true est obtenue dans le résultat. Le résultat vaut
 <span class="quote">« <span class="quote">false</span> »</span> si aucun résultat true n'est trouvé (y compris dans le
 cas où la sous-requête ne renvoie aucune ligne).
</p><p>
 <code class="token">SOME</code> est un synonyme pour <code class="token">ANY</code>.
 <code class="token">IN</code> est équivalent à <code class="literal">= ANY</code>.
</p><p>
 Notez qe s'il n'y a pas de succès et qu'au moins une ligne côté droit
 renvoie NULL comme résultat de l'opérateur, le résultat de la construction
 <code class="token">ANY</code> sera NULL, et non pas false. Ceci est en accord avec les
 règles SQL habituelles sur les combinaisons booléennes de valeurs NULL.
</p><p>
 Comme avec <code class="token">EXISTS</code>, il est déconseillé de supposer que la
 sous-requête sera totalement évaluée.
</p><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> ANY (<em class="replaceable"><code>subquery</code></em>)
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> SOME (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté gauche de cette syntaxe de <code class="token">ANY</code> est un constructeur
 de lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>.
 Le côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 autant de colonnes qu'il y a d'expressions sur la ligne côté gauche. Les
 expressions côté gauche sont évaluées et comparées ligne par ligne pour
 chaque ligne du résultat de la sous-requête, en utilisant l'opérateur
 <em class="replaceable"><code>operator</code></em> indiqué. Le résultat de
 <code class="token">ANY</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si la comparaison renvoie true
 pour au moins une ligne de la sous-requête. Le résultat vaut
 <span class="quote">« <span class="quote">false</span> »</span> si la comparaison renvoie false pour chaque ligne de
 la sous-requête (y compris dans le cas où la sous-requête ne renvoie aucune
 ligne). Le résultat est NULL si aucune comparaison avec une ligne de la
 sous-requête ne renvoie true, et qu'au mpoins une comparaison renvoie NULL.
</p><p>
 Voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.25.5. Comparaison de constructeur de lignes">Section 9.25.5</a> pour les détails sur la
 signification de la comparaison d'un constructeur de ligne.
</p></div>

### 9\.24\.5\. <code class="literal">ALL</code> { id="FUNCTIONS-SUBQUERY-ALL" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> <em class="replaceable"><code>operator</code></em> ALL (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 exactement une colonne. L'expression côté gauche est évaluée, et comparée à
 chaque ligne du résultat de la sous-requête en utilisant l'opérateur
 <em class="replaceable"><code>operator</code></em> indiqué, qui doit renvoyer un résultat
 booléen. Le résultat de <code class="token">ALL</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si
 toutes les lignes renvoient true (y compris dans le cas où la sous-requête
 ne renvoie aucune ligne). Le résultat vaut <span class="quote">« <span class="quote">false</span> »</span> si un
 résultat false est trouvé. Le résultat est NULL si aucune comparaison avec
 une ligne de la sous-requête renvoie false et au moins une comparaison
 renvoie NULL.
</p><p>
 <code class="token">NOT IN</code> est équivalent à <code class="literal">&lt;&gt; ALL</code>.
</p><p>
 Comme avec <code class="token">EXISTS</code>, il est déconseillé de supposer que la
 sous-requête sera totalement évaluée.
</p><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> ALL (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté gauche de cette forme de <code class="token">ALL</code> est un constructeur de
 lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>. Le
 côté droit est une sous-requête entre parenthèses, qui doit renvoyer
 exactement autant de colonnes qu'il y a d'expressions dans la ligne côté
 gauche. Les expressions côté gauche sont évaluées et comparées ligne par
 ligne à chaque ligne du résultat de la sous-requête, en utilisant
 l'opérateur <em class="replaceable"><code>operator</code></em> donné. Le résultat de
 <code class="token">ALL</code> vaut <span class="quote">« <span class="quote">true</span> »</span> si la comparaison renvoie true
 pour toutes les lignes de la sous-requête (y compris le cas où la
 sous-requête ne renvoie aucune ligne). Le résultat est <span class="quote">« <span class="quote">false</span> »</span>
 si la comparaison renvoie false pour une ligne de la sous-requête. Le
 résultat est NULL si aucune comparaison avec une ligne de la sous-requête
 renvoie false et au moins une comparaison renvoie NULL.
</p><p>
 Voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.25.5. Comparaison de constructeur de lignes">Section 9.25.5</a> pour les détails sur la
 signification d'une comparaison de constructeur de ligne.
</p></div>

### 9\.24\.6\. Comparaison de ligne simple { id="FUNCTIONS-SUBQUERY-SINGLE-ROW-COMP" }

<div class="pgContent"><a id="id-1.5.8.30.15.2" class="indexterm"></a><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté gauche est un constructeur de lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>. Le côté droit est une sous-requête
 entre parenthèses, qui doit renvoyer exactement autant de colonnes qu'il y
 a d'expressions dans la ligne côté gauche. De plus, la sous-requête ne peut
 pas renvoyer plus d'une ligne. (Si elle renvoie zéro ligne, le résultat est
 pris pour NULL.) Le côté gauche est évalué et comparé ligne par ligne à la
 ligne seule du résultat de la sous-requête.
</p><p>
 Voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.25.5. Comparaison de constructeur de lignes">Section 9.25.5</a> pour plus de détails sur la
 signification d'une comparaison de constructeur de lignes.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-merge-support.html" title="9.23. Fonctions de support pour la commande Merge"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.23. Fonctions de support pour la commande Merge</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-subquery.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-comparisons.html" title="9.25. Comparaisons de ligne et de tableau">9.25. Comparaisons de ligne et de tableau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/functions-subquery.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-subquery.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
