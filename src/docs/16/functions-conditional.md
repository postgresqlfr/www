<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.18. Expressions conditionnelles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence" /><link rel="next" href="functions-array.html" title="9.19. Fonctions et opérateurs tableau" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Expressions conditionnelles</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-array.html" title="9.19. Fonctions et opérateurs tableau">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.17. Fonctions de manipulation de séquence </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.19. Fonctions et opérateurs tableau</td></tr></table></div><div class="sect1" id="FUNCTIONS-CONDITIONAL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.18. Expressions conditionnelles <a href="#FUNCTIONS-CONDITIONAL" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-CASE">9.18.1. <code class="literal">CASE</code></a></span></dt><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-COALESCE-NVL-IFNULL">9.18.2. <code class="literal">COALESCE</code></a></span></dt><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-NULLIF">9.18.3. <code class="literal">NULLIF</code></a></span></dt><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-GREATEST-LEAST">9.18.4. <code class="literal">GREATEST</code> et <code class="literal">LEAST</code></a></span></dt></dl></div><a id="id-1.5.8.24.2" class="indexterm"></a><a id="id-1.5.8.24.3" class="indexterm"></a><p>
 Cette section décrit les expressions conditionnelles compatibles
 <acronym class="acronym">SQL</acronym> disponibles dans
 <span class="productname">PostgreSQL</span>.
</p><div class="tip"><h3 class="title">Astuce</h3><p>
  Si vos besoins dépassent les possibilités de ces expressions
  conditionnelles, il faudrait considérer l'écriture d'une fonction serveur
  dans un langage de programmation plus expressif.
 </p></div><div class="note"><h3 class="title">Note</h3><p>
  Bien que <code class="token">COALESCE</code>, <code class="token">GREATEST</code> et
  <code class="token">LEAST</code> sont syntaxiquement similaires aux fonctions, ce ne
  sont pas des fonctions ordinaires et, de ce fait, ne peuvent pas être
  utilisées avec des arguments de tableau <code class="token">VARIADIC</code>.
 </p></div><div class="sect2" id="FUNCTIONS-CASE"><div class="titlepage"><div><div><h3 class="title">9.18.1. <code class="literal">CASE</code> <a href="#FUNCTIONS-CASE" class="id_link">#</a></h3></div></div></div><p>
  L'expression <acronym class="acronym">SQL</acronym> <code class="token">CASE</code> est une expression
  conditionnelle générique, similaire à des instructions if/else dans les
  autres langages de programmation :

  </p><pre class="synopsis">
CASE WHEN <em class="replaceable"><code>condition</code></em> THEN <em class="replaceable"><code>result</code></em>
     [<span class="optional">WHEN ...</span>]
     [<span class="optional">ELSE <em class="replaceable"><code>result</code></em></span>]
END
  </pre><p>

  Les clauses <code class="token">CASE</code> peuvent être utilisées partout où une
  expression est valide. Chaque <em class="replaceable"><code>condition</code></em> est une
  expression qui renvoie un résultat <code class="type">boolean</code>. Si le résultat de
  la condition est true, la valeur de l'expression <code class="token">CASE</code> est le résultat
  <em class="replaceable"><code>result</code></em> qui suit la condition, et le reste de l'expression
  <code class="token">CASE</code> n'est pas traité. Si le résultat de la condition ne vaut pas
  true, toutes les clauses <code class="token">WHEN</code> suivants sont examinées de la même
  manière. Si aucun <code class="token">WHEN</code>
  <em class="replaceable"><code>condition</code></em> ne renvoie true, la valeur de l'expression
  <code class="token">CASE</code> est le <em class="replaceable"><code>result</code></em> de la clause
  <code class="token">ELSE</code>. S'il n'y a pas de clause <code class="token">ELSE</code> et qu'aucune
  condition ne vaut true, le résultat est NULL.
 </p><p>
  An example:
  </p><pre class="screen">
SELECT * FROM test;

 a
---
 1
 2
 3


SELECT a,
       CASE WHEN a=1 THEN 'one'
            WHEN a=2 THEN 'two'
            ELSE 'other'
       END
    FROM test;

 a | case
---+-------
 1 | one
 2 | two
 3 | other
  </pre><p>
 </p><p>
  Les types de données de toutes les expressions <em class="replaceable"><code>result</code></em>
  doivent être convertibles en un seul type de sortie. Voir
  <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a> pour plus de détails.
 </p><p>
  Il existe une forme <span class="quote">« <span class="quote">simple</span> »</span> d'expression <code class="token">CASE</code>
  qui est une variante de la forme générale ci-dessus :

  </p><pre class="synopsis">
CASE <em class="replaceable"><code>expression</code></em>
    WHEN <em class="replaceable"><code>value</code></em> THEN <em class="replaceable"><code>result</code></em>
    [<span class="optional">WHEN ...</span>]
    [<span class="optional">ELSE <em class="replaceable"><code>result</code></em></span>]
END
  </pre><p>

  La première <em class="replaceable"><code>expression</code></em> est calculée, puis
  comparée à chacune des expressions <em class="replaceable"><code>value</code></em> dans
  les clauses <code class="token">WHEN</code> jusqu'à ce qu'une valeur égale soit
  trouvée. Si aucune égalité n'est trouvée, l'expression
  <em class="replaceable"><code>result</code></em> de la clause <code class="token">ELSE</code> (ou une
  valeur NULL) est renvoyée. Ceci est similaire à l'instruction
  <code class="function">switch</code> en C.
 </p><p>
  L'exemple ci-dessus peut être écrit en utilisant la syntaxe simple
  <code class="token">CASE</code> :
  </p><pre class="screen">
SELECT a,
       CASE a WHEN 1 THEN 'one'
              WHEN 2 THEN 'two'
              ELSE 'other'
       END
    FROM test;

 a | case
---+-------
 1 | one
 2 | two
 3 | other
  </pre><p>
 </p><p>
  Une expression <code class="token">CASE</code> n'évalue pas les sous-expressions qui
  ne sont pas nécessaires pour déterminer le résultat. Par exemple, voici
  une façon possible d'éviter une erreur de division par zéro :
  </p><pre class="programlisting">
SELECT ... WHERE CASE WHEN x &lt;&gt; 0 THEN y/x &gt; 1.5 ELSE false END;
  </pre><p>
 </p><div class="note"><h3 class="title">Note</h3><p>
   Comme décrit dans <a class="xref" href="sql-expressions.html#SYNTAX-EXPRESS-EVAL" title="4.2.14. Règles d'évaluation des expressions">Section 4.2.14</a>, il existe
   différentes situations pour lesquelles les sous-expressions d'une
   expression sont évaluées à différents moments, donc le principe pour
   lequel <span class="quote">« <span class="quote"><code class="token">CASE</code> évalue seulement les sous-expressions
    nécessaires</span> »</span> n'est pas sûr. Par exemple, une sous-expression
   constante <code class="literal">1/0</code> pourrait donner une erreur de division
   par zéro lors de l'optimisation de la requête, même si elle est dans une
   partie du <code class="token">CASE</code> qui n'aurait pas été exécutée au moment de
   l'exécution.
  </p></div></div><div class="sect2" id="FUNCTIONS-COALESCE-NVL-IFNULL"><div class="titlepage"><div><div><h3 class="title">9.18.2. <code class="literal">COALESCE</code> <a href="#FUNCTIONS-COALESCE-NVL-IFNULL" class="id_link">#</a></h3></div></div></div><a id="id-1.5.8.24.8.2" class="indexterm"></a><a id="id-1.5.8.24.8.3" class="indexterm"></a><a id="id-1.5.8.24.8.4" class="indexterm"></a><pre class="synopsis">
<code class="function">COALESCE</code>(<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
 </pre><p>
  La fonction <code class="function">COALESCE</code> renvoie le premier de ses
  arguments non NULL. NULL est renvoyé seulement si tous les arguments sont
  NULL. Elle est souvent utilisée pour substituer une valeur par défaut pour
  les valeurs NULL quand les données sont récupérées pour affichage. Par
  exemple :
  </p><pre class="programlisting">
SELECT COALESCE(description, short_description, '(none)') ...
  </pre><p>
  Ceci renvoie <code class="varname">description</code> si ce champ n'est pas NULL,
  sinon <code class="varname">short_description</code> si ce champ n'est pas NULL, et
  sinon <code class="literal">(none)</code>.
 </p><p>
  Les arguments doivent tous être convertibles vers un type de données
  commun, qui* sera le type du résultat (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a> pour les détails).
 </p><p>
  Comme une expression <code class="token">CASE</code>, <code class="function">COALESCE</code>
  évalue seulement les arguments qui sont nécessaires pour déterminer le
  résultat ; c'est-à-dire les arguments à droite du premier argument
  non NULL ne sont pas évalués. Cette fonction du standard SQL fournit des
  possibilités similaires à <code class="function">NVL</code> et
  <code class="function">IFNULL</code>, qui sont utilisées dans d'autres systèmes de
  bases de données.
 </p></div><div class="sect2" id="FUNCTIONS-NULLIF"><div class="titlepage"><div><div><h3 class="title">9.18.3. <code class="literal">NULLIF</code> <a href="#FUNCTIONS-NULLIF" class="id_link">#</a></h3></div></div></div><a id="id-1.5.8.24.9.2" class="indexterm"></a><pre class="synopsis">
<code class="function">NULLIF</code>(<em class="replaceable"><code>value1</code></em>, <em class="replaceable"><code>value2</code></em>)
 </pre><p>
  La fonction <code class="function">NULLIF</code> renvoie une valeur NULL si
  <em class="replaceable"><code>value1</code></em> est égal à
  <em class="replaceable"><code>value2</code></em> ; sinon, elle renvoie
  <em class="replaceable"><code>value1</code></em>. Elle peut être utilisée pour réaliser
  l'opération inverse de l'exemple <code class="function">COALESCE</code> donné
  ci-dessus :
  </p><pre class="programlisting">
SELECT NULLIF(value, '(none)') ...
  </pre><p>
  Dans cet exemple, si <code class="literal">value</code> vaut
  <code class="literal">(none)</code>, NULL est renvoyé, sinon la valeur de
  <code class="literal">value</code> est renvoyée.
 </p><p>
  Les deux arguments doit être de types comparables. Pour être spécifique,
  ils sont comparés exactement comme si vous aviez écrit
  <code class="literal"><em class="replaceable"><code>value1</code></em>
   = <em class="replaceable"><code>value2</code></em></code>, donc il doit y avoir un
  opérateur <code class="literal">=</code> convenable de disponible.
 </p><p>
  Le résultat a le même type que le premier argument  --  mais il existe
  une subtilité. Ce qui est réellement renvoyé est le premier argument de
  l'opérateur <code class="literal">=</code> impliqué et, dans certains cas, aura été
  promu pour correspondre au type du deuxième argument. Par exemple,
  <code class="literal">NULLIF(1, 2.2)</code> renvoie <code class="type">numeric</code> parce qu'il
  n'y a pas d'opérateur <code class="type">integer</code> <code class="literal">=</code>
  <code class="type">numeric</code>, seulement un <code class="type">numeric</code>
  <code class="literal">=</code> <code class="type">numeric</code>.
 </p></div><div class="sect2" id="FUNCTIONS-GREATEST-LEAST"><div class="titlepage"><div><div><h3 class="title">9.18.4. <code class="literal">GREATEST</code> et <code class="literal">LEAST</code> <a href="#FUNCTIONS-GREATEST-LEAST" class="id_link">#</a></h3></div></div></div><a id="id-1.5.8.24.10.2" class="indexterm"></a><a id="id-1.5.8.24.10.3" class="indexterm"></a><pre class="synopsis">
<code class="function">GREATEST</code>(<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
 </pre><pre class="synopsis">
<code class="function">LEAST</code>(<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
 </pre><p>
  Les fonctions <code class="function">GREATEST</code> et <code class="function">LEAST</code>
  sélectionnent la valeur la plus grande ou la plus petite d'une liste
  d'expressions. Les expressions doivent toutes être convertibles en un
  type de donnée commun, qui sera le type du résultat (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a> pour les détails).
 </p><p>
  Les valeurs NULL sont ignorées dans la liste d'arguments. Le résultat sera
  NULL seulement si tous les expressions s'évaluent à NULL. (Ceci dévie du standard SQL. D'après le standard, la valeur de retour est NULL si un argument est NULL.
  Certaines autres bases se comportent ainsi.)
 </p></div></div></div></body></html>