---
title: "9.24. Expressions de sous-requêtes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Expressions de sous-requêtes</span><div class="supported-versions">Supported Versions: <a href="../18/functions-subquery.html">18</a> / <strong>17</strong> / <a href="../16/functions-subquery.html">16</a> / <a href="../15/functions-subquery.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-merge-support.html" title="9.23. Fonctions de support pour la commande Merge">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-comparisons.html" title="9.25. Comparaisons de ligne et de tableau">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.23. Fonctions de support pour la commande Merge </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.25. Comparaisons de ligne et de tableau</td></tr></table></div></div>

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
</p></div>
