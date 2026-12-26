<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.24. Comparaisons de ligne et de tableau</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-subquery.html" title="9.23. Expressions de sous-requêtes" /><link rel="next" href="functions-srf.html" title="9.25. Fonctions renvoyant des ensembles" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Comparaisons de ligne et de tableau</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-subquery.html" title="9.23. Expressions de sous-requêtes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-srf.html" title="9.25. Fonctions renvoyant des ensembles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.23. Expressions de sous-requêtes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.25. Fonctions renvoyant des ensembles</td></tr></table></div><div class="sect1" id="FUNCTIONS-COMPARISONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.24. Comparaisons de ligne et de tableau <a href="#FUNCTIONS-COMPARISONS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-comparisons.html#FUNCTIONS-COMPARISONS-IN-SCALAR">9.24.1. <code class="literal">IN</code></a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#FUNCTIONS-COMPARISONS-NOT-IN">9.24.2. <code class="literal">NOT IN</code></a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#FUNCTIONS-COMPARISONS-ANY-SOME">9.24.3. <code class="literal">ANY</code>/<code class="literal">SOME</code> (array)</a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#FUNCTIONS-COMPARISONS-ALL">9.24.4. <code class="literal">ALL</code> (array)</a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#ROW-WISE-COMPARISON">9.24.5. Comparaison de constructeur de lignes</a></span></dt><dt><span class="sect2"><a href="functions-comparisons.html#COMPOSITE-TYPE-COMPARISON">9.24.6. Comparaison de type composite</a></span></dt></dl></div><a id="id-1.5.8.30.2" class="indexterm"></a><a id="id-1.5.8.30.3" class="indexterm"></a><a id="id-1.5.8.30.4" class="indexterm"></a><a id="id-1.5.8.30.5" class="indexterm"></a><a id="id-1.5.8.30.6" class="indexterm"></a><a id="id-1.5.8.30.7" class="indexterm"></a><a id="id-1.5.8.30.8" class="indexterm"></a><a id="id-1.5.8.30.9" class="indexterm"></a><a id="id-1.5.8.30.10" class="indexterm"></a><a id="id-1.5.8.30.11" class="indexterm"></a><a id="id-1.5.8.30.12" class="indexterm"></a><p>
Cette section décrit plusieurs constructions spécialisées pour réaliser
plusieurs comparaisons entre des groupes de valeurs. Ces formes sont
syntaxiquement en relation avec les formes de sous-requêtes de la section
précédente, mais n'impliquent pas de sous-requêtes. Les formes qui
impliquent des sous-expressions de tableau sont des extensions
<span class="productname">PostgreSQL</span> ; le reste est compatible avec
la norme <acronym class="acronym">SQL</acronym>. Toutes les formes d'expression documentées
dans cette section renvoient des résultats booléens (true/false).
</p><div class="sect2" id="FUNCTIONS-COMPARISONS-IN-SCALAR"><div class="titlepage"><div><div><h3 class="title">9.24.1. <code class="literal">IN</code> <a href="#FUNCTIONS-COMPARISONS-IN-SCALAR" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div><div class="sect2" id="FUNCTIONS-COMPARISONS-NOT-IN"><div class="titlepage"><div><div><h3 class="title">9.24.2. <code class="literal">NOT IN</code> <a href="#FUNCTIONS-COMPARISONS-NOT-IN" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
 </p></div></div><div class="sect2" id="FUNCTIONS-COMPARISONS-ANY-SOME"><div class="titlepage"><div><div><h3 class="title">9.24.3. <code class="literal">ANY</code>/<code class="literal">SOME</code> (array) <a href="#FUNCTIONS-COMPARISONS-ANY-SOME" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div><div class="sect2" id="FUNCTIONS-COMPARISONS-ALL"><div class="titlepage"><div><div><h3 class="title">9.24.4. <code class="literal">ALL</code> (array) <a href="#FUNCTIONS-COMPARISONS-ALL" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div><div class="sect2" id="ROW-WISE-COMPARISON"><div class="titlepage"><div><div><h3 class="title">9.24.5. Comparaison de constructeur de lignes <a href="#ROW-WISE-COMPARISON" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
<em class="replaceable"><code>row_constructor</code></em> <em class="replaceable"><code>operator</code></em> <em class="replaceable"><code>row_constructor</code></em>
</pre><p>
 Chaque côté est un constructeur de lignes, comme décrit dans <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">Section 4.2.13</a>. Les deux constructeurs de lignes
 doivent avoir le même nombre de champs. L'<em class="replaceable"><code>operator</code></em>
 indiqué est appliqué à chaque partie de champs correspondants. (Comme les
 champs peuvent être de type différent, cela signifie qu'un opérateur différent spécifique peut être sélectionné pour chaque paire.) Tous les opérateurs
 sélectionnés doivent être des membres d'une classe d'opérateurs B-tree,
 ou être la négation d'un membre <code class="literal">=</code> d'une classe d'opérateurs
 B-tree, signifiant que la comparaison du constructeur de lignes est seulement
 possible quand l'opérateur <em class="replaceable"><code>operator</code></em> est
 <code class="literal">=</code>,
 <code class="literal">&lt;&gt;</code>,
 <code class="literal">&lt;</code>,
 <code class="literal">&lt;=</code>,
 <code class="literal">&gt;</code> ou
 <code class="literal">&gt;=</code>,
 ou a une sémantique similaire à l'un d'entre eux.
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
</p><pre class="synopsis">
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
</p></div><div class="sect2" id="COMPOSITE-TYPE-COMPARISON"><div class="titlepage"><div><div><h3 class="title">9.24.6. Comparaison de type composite <a href="#COMPOSITE-TYPE-COMPARISON" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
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
</p></div></div></div></body></html>