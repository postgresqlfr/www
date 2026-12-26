<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.23. Expressions de sous-requêtes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-window.html" title="9.22. Fonctions de fenêtrage" /><link rel="next" href="functions-comparisons.html" title="9.24. Comparaisons de ligne et de tableau" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Expressions de sous-requêtes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-window.html" title="9.22. Fonctions de fenêtrage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-comparisons.html" title="9.24. Comparaisons de ligne et de tableau">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.22. Fonctions de fenêtrage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.24. Comparaisons de ligne et de tableau</td></tr></table></div><div class="sect1" id="FUNCTIONS-SUBQUERY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.23. Expressions de sous-requêtes <a href="#FUNCTIONS-SUBQUERY" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-EXISTS">9.23.1. <code class="literal">EXISTS</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-IN">9.23.2. <code class="literal">IN</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-NOTIN">9.23.3. <code class="literal">NOT IN</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-ANY-SOME">9.23.4. <code class="literal">ANY</code>/<code class="literal">SOME</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-ALL">9.23.5. <code class="literal">ALL</code></a></span></dt><dt><span class="sect2"><a href="functions-subquery.html#FUNCTIONS-SUBQUERY-SINGLE-ROW-COMP">9.23.6. Comparaison de ligne simple</a></span></dt></dl></div><a id="id-1.5.8.29.2" class="indexterm"></a><a id="id-1.5.8.29.3" class="indexterm"></a><a id="id-1.5.8.29.4" class="indexterm"></a><a id="id-1.5.8.29.5" class="indexterm"></a><a id="id-1.5.8.29.6" class="indexterm"></a><a id="id-1.5.8.29.7" class="indexterm"></a><a id="id-1.5.8.29.8" class="indexterm"></a><p>
Cette section décrit les expressions de sous-requêtes, compatible
<acronym class="acronym">SQL</acronym>, et disponible dans
<span class="productname">PostgreSQL</span>. Toutes les formes d'expression
documentées dans cette section renvoient des résultats booléens
(true/false).
</p><div class="sect2" id="FUNCTIONS-SUBQUERY-EXISTS"><div class="titlepage"><div><div><h3 class="title">9.23.1. <code class="literal">EXISTS</code> <a href="#FUNCTIONS-SUBQUERY-EXISTS" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div><div class="sect2" id="FUNCTIONS-SUBQUERY-IN"><div class="titlepage"><div><div><h3 class="title">9.23.2. <code class="literal">IN</code> <a href="#FUNCTIONS-SUBQUERY-IN" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div><div class="sect2" id="FUNCTIONS-SUBQUERY-NOTIN"><div class="titlepage"><div><div><h3 class="title">9.23.3. <code class="literal">NOT IN</code> <a href="#FUNCTIONS-SUBQUERY-NOTIN" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div><div class="sect2" id="FUNCTIONS-SUBQUERY-ANY-SOME"><div class="titlepage"><div><div><h3 class="title">9.23.4. <code class="literal">ANY</code>/<code class="literal">SOME</code> <a href="#FUNCTIONS-SUBQUERY-ANY-SOME" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
 Voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.24.5. Comparaison de constructeur de lignes">Section 9.24.5</a> pour les détails sur la
 signification de la comparaison d'un constructeur de ligne.
</p></div><div class="sect2" id="FUNCTIONS-SUBQUERY-ALL"><div class="titlepage"><div><div><h3 class="title">9.23.5. <code class="literal">ALL</code> <a href="#FUNCTIONS-SUBQUERY-ALL" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
 Voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.24.5. Comparaison de constructeur de lignes">Section 9.24.5</a> pour les détails sur la
 signification d'une comparaison de constructeur de ligne.
</p></div><div class="sect2" id="FUNCTIONS-SUBQUERY-SINGLE-ROW-COMP"><div class="titlepage"><div><div><h3 class="title">9.23.6. Comparaison de ligne simple <a href="#FUNCTIONS-SUBQUERY-SINGLE-ROW-COMP" class="id_link">#</a></h3></div></div></div><a id="id-1.5.8.29.15.2" class="indexterm"></a><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> (<em class="replaceable"><code>subquery</code></em>)
</pre><p>
 Le côté gauche est un constructeur de lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>. Le côté droit est une sous-requête
 entre parenthèses, qui doit renvoyer exactement autant de colonnes qu'il y
 a d'expressions dans la ligne côté gauche. De plus, la sous-requête ne peut
 pas renvoyer plus d'une ligne. (Si elle renvoie zéro ligne, le résultat est
 pris pour NULL.) Le côté gauche est évalué et comparé ligne par ligne à la
 ligne seule du résultat de la sous-requête.
</p><p>
 Voir <a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.24.5. Comparaison de constructeur de lignes">Section 9.24.5</a> pour plus de détails sur la
 signification d'une comparaison de constructeur de lignes.
</p></div></div></div></body></html>