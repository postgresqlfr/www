---
title: "9.18. Expressions conditionnelles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Expressions conditionnelles</span><div class="supported-versions">Supported Versions: <a href="../18/functions-conditional.html">18</a> / <a href="../17/functions-conditional.html">17</a> / <a href="../16/functions-conditional.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.17. Fonctions de manipulation de séquence</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-conditional.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-array.html" title="9.19. Fonctions et opérateurs tableau">9.19. Fonctions et opérateurs tableau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.18\. Expressions conditionnelles { id="FUNCTIONS-CONDITIONAL" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-CASE">9.18.1. <code class="literal">CASE</code></a></span></dt><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-COALESCE-NVL-IFNULL">9.18.2. <code class="literal">COALESCE</code></a></span></dt><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-NULLIF">9.18.3. <code class="literal">NULLIF</code></a></span></dt><dt><span class="sect2"><a href="functions-conditional.html#FUNCTIONS-GREATEST-LEAST">9.18.4. <code class="literal">GREATEST</code> et <code class="literal">LEAST</code></a></span></dt></dl></div><a id="id-1.5.8.24.2" class="indexterm"></a><a id="id-1.5.8.24.3" class="indexterm"></a><p>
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
 </p></div></div>

### 9\.18\.1\. <code class="literal">CASE</code> { id="FUNCTIONS-CASE" }

<div class="pgContent"><p>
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
  </p></div>

```sql
SELECT ... WHERE CASE WHEN x <> 0 THEN y/x > 1.5 ELSE false END;
  
```

<div class="pgContent"><p>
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
  </p></div></div>

### 9\.18\.2\. <code class="literal">COALESCE</code> { id="FUNCTIONS-COALESCE-NVL-IFNULL" }

<div class="pgContent"><a id="id-1.5.8.24.8.2" class="indexterm"></a><a id="id-1.5.8.24.8.3" class="indexterm"></a><a id="id-1.5.8.24.8.4" class="indexterm"></a><pre class="synopsis">
<code class="function">COALESCE</code>(<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
 </pre><p>
  La fonction <code class="function">COALESCE</code> renvoie le premier de ses
  arguments non NULL. NULL est renvoyé seulement si tous les arguments sont
  NULL. Elle est souvent utilisée pour substituer une valeur par défaut pour
  les valeurs NULL quand les données sont récupérées pour affichage. Par
  exemple :
  </p></div>

```sql
SELECT COALESCE(description, short_description, '(none)') ...
  
```

<div class="pgContent"><p>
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
 </p></div>

### 9\.18\.3\. <code class="literal">NULLIF</code> { id="FUNCTIONS-NULLIF" }

<div class="pgContent"><a id="id-1.5.8.24.9.2" class="indexterm"></a><pre class="synopsis">
<code class="function">NULLIF</code>(<em class="replaceable"><code>value1</code></em>, <em class="replaceable"><code>value2</code></em>)
 </pre><p>
  La fonction <code class="function">NULLIF</code> renvoie une valeur NULL si
  <em class="replaceable"><code>value1</code></em> est égal à
  <em class="replaceable"><code>value2</code></em> ; sinon, elle renvoie
  <em class="replaceable"><code>value1</code></em>. Elle peut être utilisée pour réaliser
  l'opération inverse de l'exemple <code class="function">COALESCE</code> donné
  ci-dessus :
  </p></div>

```sql
SELECT NULLIF(value, '(none)') ...
  
```

<div class="pgContent"><p>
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
 </p></div>

### 9\.18\.4\. <code class="literal">GREATEST</code> et <code class="literal">LEAST</code> { id="FUNCTIONS-GREATEST-LEAST" }

<div class="pgContent"><a id="id-1.5.8.24.10.2" class="indexterm"></a><a id="id-1.5.8.24.10.3" class="indexterm"></a><pre class="synopsis">
<code class="function">GREATEST</code>(<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
 </pre><pre class="synopsis">
<code class="function">LEAST</code>(<em class="replaceable"><code>value</code></em> [<span class="optional">, ...</span>])
 </pre><p>
  Les fonctions <code class="function">GREATEST</code> et <code class="function">LEAST</code>
  sélectionnent la valeur la plus grande ou la plus petite d'une liste
  d'expressions. Les expressions doivent toutes être convertibles en un
  type de donnée commun, qui sera le type du résultat (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a> pour les détails). Les valeurs NULL de la
  liste sont ignorées. Le résultat sera NULL seulement si toutes les
  expressions sont évaluées à NULL.
 </p><p>
  Notez que <code class="function">GREATEST</code> and <code class="function">LEAST</code> ne
  font pas partie du standard SQL mais sont une extension courante.
  Certaines autres bases de données les font renvoyer NULL si un argument
  est NULL, plutôt que quand toutes sont NULL.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.17. Fonctions de manipulation de séquence</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-conditional.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-array.html" title="9.19. Fonctions et opérateurs tableau">9.19. Fonctions et opérateurs tableau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/functions-conditional.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-conditional.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
