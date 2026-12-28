---
title: "9.2. Fonctions et opérateurs de comparaison"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs de comparaison</span><div class="supported-versions">Supported Versions: <a href="../18/functions-comparison.html">18</a> / <strong>17</strong> / <a href="../16/functions-comparison.html">16</a> / <a href="../15/functions-comparison.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-logical.html" title="9.1. Opérateurs logiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.1. Opérateurs logiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-comparison.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-math.html" title="9.3. Fonctions et opérateurs mathématiques">9.3. Fonctions et opérateurs mathématiques <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.2\. Fonctions et opérateurs de comparaison { id="FUNCTIONS-COMPARISON" }

<div class="pgContent"><a id="id-1.5.8.8.2" class="indexterm"></a><p>
   Les opérateurs de comparaison habituels sont disponibles comme indiqués
   dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a>.
  </p><div class="table" id="FUNCTIONS-COMPARISON-OP-TABLE"><p class="title"><strong>Tableau 9.1. Opérateurs de comparaison</strong></p><div class="table-contents"><table class="table" summary="Opérateurs de comparaison" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Opérateur</th><th>Description</th></tr></thead><tbody><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">&lt;</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Inférieur à</td></tr><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">&gt;</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Supérieur à</td></tr><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">&lt;=</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Inférieur ou égal à</td></tr><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">&gt;=</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Supérieur ou égal à</td></tr><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">=</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Égal</td></tr><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">&lt;&gt;</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Différent</td></tr><tr><td>
       <em class="replaceable"><code>datatype</code></em> <code class="literal">!=</code> <em class="replaceable"><code>datatype</code></em>
       → <code class="returnvalue">boolean</code>
      </td><td>Différent</td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">&lt;&gt;</code> est la notation du standard SQL  <span class="quote">« <span class="quote">non
     égal</span> »</span>. <code class="literal">!=</code> est un alias, converti en
    <code class="literal">&lt;&gt;</code> au tout début de l'analyse. De ce fait, il
    n'est pas possible d'implémenter des opérateurs <code class="literal">!=</code> et
    <code class="literal">&lt;&gt;</code> qui se comporteraient différemment.
   </p></div><p>
   Ces opérateurs de comparaison sont disponibles pour les types de données
   natifs qui ont un tri naturel, incluant les types des nombres, des chaînes
   et des dates/heures. De plus, les tableaux, types composites et
   intervalles peuvent être comparés si le type de données de leurs éléments
   sont comparables.
  </p><p>
   Il est généralement possible de comparer les valeurs de types de données
   en relation ; par exemple <code class="type">integer</code>
   <code class="literal">&gt;</code> <code class="type">bigint</code> fonctionnera. Certains cas de
   ce type sont implémentés directement par des opérateurs de comparaison
   <span class="quote">« <span class="quote">inter-type</span> »</span>, mais si aucun opérateur de ce type n'est
   disponible, l'analyseur va forcer une conversion de type du type le plus
   spécifique au type le plus global., et appliquer l'opérateur de
   comparaison correspondant.
  </p><p>
   Comme indiqué ci-dessus, tous les opérateurs de comparaison sont des
   opérateurs binaires, renvoyant des valeurs de type <code class="type">boolean</code>.
   De ce fait, les expressions comme <code class="literal">1 &lt; 2 &lt; 3</code> ne
   sont pas valides (parce qu'il n'existe pas d'opérateur
   <code class="literal">&lt;</code> comparant une valeur booléenne avec
   <code class="literal">3</code>). Utilisez les prédicats <code class="literal">BETWEEN</code>
   affichés ci-dessous pour réaliser des tests sur des intervalles.
  </p><p>
   Il existe aussi des prédicats de comparaison, comme indiqués dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-PRED-TABLE" title="Tableau 9.2. Prédicats de comparaison">Tableau 9.2</a>. Ils se comportent comme des
   opérateurs, mais disposent d'une syntaxe spéciale mandatée par le standard
   SQL.
  </p><div class="table" id="FUNCTIONS-COMPARISON-PRED-TABLE"><p class="title"><strong>Tableau 9.2. Prédicats de comparaison</strong></p><div class="table-contents"><table class="table" summary="Prédicats de comparaison" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Prédicat
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">BETWEEN</code> <em class="replaceable"><code>datatype</code></em> <code class="literal">AND</code> <em class="replaceable"><code>datatype</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Entre (les points de départ et d'arrêt sont inclus).
       </p>
       <p>
        <code class="literal">2 BETWEEN 1 AND 3</code>
        → <code class="returnvalue">t</code>
       </p>
       <p>
        <code class="literal">2 BETWEEN 3 AND 1</code>
        → <code class="returnvalue">f</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">NOT BETWEEN</code> <em class="replaceable"><code>datatype</code></em> <code class="literal">AND</code> <em class="replaceable"><code>datatype</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Pas entre (la négation de <code class="literal">BETWEEN</code>).
       </p>
       <p>
        <code class="literal">2 NOT BETWEEN 1 AND 3</code>
        → <code class="returnvalue">f</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">BETWEEN SYMMETRIC</code> <em class="replaceable"><code>datatype</code></em> <code class="literal">AND</code> <em class="replaceable"><code>datatype</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Entre, après le tri des valeurs de départ et d'arrêt.
       </p>
       <p>
        <code class="literal">2 BETWEEN SYMMETRIC 3 AND 1</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">NOT BETWEEN SYMMETRIC</code> <em class="replaceable"><code>datatype</code></em> <code class="literal">AND</code> <em class="replaceable"><code>datatype</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Pas entre, après le tri des valeurs de départ et d'arrêt.
       </p>
       <p>
        <code class="literal">2 NOT BETWEEN SYMMETRIC 3 AND 1</code>
        → <code class="returnvalue">f</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">IS DISTINCT FROM</code> <em class="replaceable"><code>datatype</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Différent, en traitant les valeurs NULL comme des valeurs comparables
        entre elles.
       </p>
       <p>
        <code class="literal">1 IS DISTINCT FROM NULL</code>
        → <code class="returnvalue">t</code> (plutôt que <code class="literal">NULL</code>)
       </p>
       <p>
        <code class="literal">NULL IS DISTINCT FROM NULL</code>
        → <code class="returnvalue">f</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">IS NOT DISTINCT FROM</code> <em class="replaceable"><code>datatype</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Égal, en traitant les valeurs NULL comme des valeurs comparables entre
        elles.
       </p>
       <p>
        <code class="literal">1 IS NOT DISTINCT FROM NULL</code>
        → <code class="returnvalue">f</code> (plutôt que <code class="literal">NULL</code>)
       </p>
       <p>
        <code class="literal">NULL IS NOT DISTINCT FROM NULL</code>
        → <code class="returnvalue">t</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">IS NULL</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si la valeur est NULL.
       </p>
       <p>
        <code class="literal">1.5 IS NULL</code>
        → <code class="returnvalue">f</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">IS NOT NULL</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si la valeur n'est pas NULL
       </p>
       <p>
        <code class="literal">'null' IS NOT NULL</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">ISNULL</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si la valeur est NULL (syntaxe non standard).
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>datatype</code></em> <code class="literal">NOTNULL</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si la valeur n'est pas NULL (syntaxe non standard).
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">boolean</code> <code class="literal">IS TRUE</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si l'expression booléenne vaut true.
       </p>
       <p>
        <code class="literal">true IS TRUE</code>
        → <code class="returnvalue">t</code>
       </p>
       <p>
        <code class="literal">NULL::boolean IS TRUE</code>
        → <code class="returnvalue">f</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">boolean</code> <code class="literal">IS NOT TRUE</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si l'expression booléenne ne vaut pas true (donc false ou NULL).
       </p>
       <p>
        <code class="literal">true IS NOT TRUE</code>
        → <code class="returnvalue">f</code>
       </p>
       <p>
        <code class="literal">NULL::boolean IS NOT TRUE</code>
        → <code class="returnvalue">t</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">boolean</code> <code class="literal">IS FALSE</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si l'expression booléenne vaut false.
       </p>
       <p>
        <code class="literal">true IS FALSE</code>
        → <code class="returnvalue">f</code>
       </p>
       <p>
        <code class="literal">NULL::boolean IS FALSE</code>
        → <code class="returnvalue">f</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">boolean</code> <code class="literal">IS NOT FALSE</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si l'expression booléenne ne vaut pas false (donc soit true soit
        NULL).
       </p>
       <p>
        <code class="literal">true IS NOT FALSE</code>
        → <code class="returnvalue">t</code>
       </p>
       <p>
        <code class="literal">NULL::boolean IS NOT FALSE</code>
        → <code class="returnvalue">t</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">boolean</code> <code class="literal">IS UNKNOWN</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si l'expression booléenne renvoie inconnu.
       </p>
       <p>
        <code class="literal">true IS UNKNOWN</code>
        → <code class="returnvalue">f</code>
       </p>
       <p>
        <code class="literal">NULL::boolean IS UNKNOWN</code>
        → <code class="returnvalue">t</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">boolean</code> <code class="literal">IS NOT UNKNOWN</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si l'expression booléenne renvoie true ou false.
       </p>
       <p>
        <code class="literal">true IS NOT UNKNOWN</code>
        → <code class="returnvalue">t</code>
       </p>
       <p>
        <code class="literal">NULL::boolean IS NOT UNKNOWN</code>
        → <code class="returnvalue">f</code> (plutôt que <code class="literal">NULL</code>)
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   <a id="id-1.5.8.8.11.1" class="indexterm"></a>
   <a id="id-1.5.8.8.11.2" class="indexterm"></a>
   Le prédicat <code class="token">BETWEEN</code> simplifie les tests d'intervalle :
   </p><pre class="synopsis">
<em class="replaceable"><code>a</code></em> BETWEEN <em class="replaceable"><code>x</code></em> AND <em class="replaceable"><code>y</code></em>
   </pre><p>
   est équivalent à :
   </p><pre class="synopsis">
<em class="replaceable"><code>a</code></em> &gt;= <em class="replaceable"><code>x</code></em> AND <em class="replaceable"><code>a</code></em> &lt;= <em class="replaceable"><code>y</code></em>
   </pre><p>
   Notez que <code class="token">BETWEEN</code> traite les valeurs de départ et d'arrêt
   comme inclus à l'intervalle. <code class="literal">BETWEEN SYMMETRIC</code> est
   identique à <code class="literal">BETWEEN</code> sauf qu'il n'y a pas d'obligation
   que l'argument de gauche de <code class="literal">AND</code> soit inférieur ou égale
   à l'argument de droite. Dans le cas contraire, les deux arguments sont
   automatiquement inversés pour qu'un intervalle non vide soit toujours de
   rigueur.

  </p><p>
   Les différentes variantes de <code class="literal">BETWEEN</code> sont implémentées
   dans les termes des opérateurs de comparaison standard et, de ce fait,
   fonctionneront pour tout type de données qui peut être comparé.
  </p><div class="note"><h3 class="title">Note</h3><p>
    L'utilisation de <code class="literal">AND</code> dans la syntaxe
    <code class="literal">BETWEEN</code> crée une ambiguité avec l'utilisation de
    <code class="literal">AND</code> comme opérateur logique. Pour résoudre ceci, seul
    un ensemble limité de types d'expression est autorisé comme deuxième
    argument d'une clause <code class="literal">BETWEEN</code>. Si vous avez besoin
    d'écrire une sous-expression plus complexe dans
    <code class="literal">BETWEEN</code>, ajoutez des parenthèses autour de la
    sous-expression.
   </p></div><p>
   <a id="id-1.5.8.8.14.1" class="indexterm"></a>
   <a id="id-1.5.8.8.14.2" class="indexterm"></a>
   Les opérateurs de comparaison habituels renvoient NULL (signifiant
   <span class="quote">« <span class="quote">inconnu</span> »</span>), et non pas true ou false, si l'argument
   est NULL. Par exemple, <code class="literal">7 = NULL</code> renvoie NULL, tout
   autant que <code class="literal">7 &lt;&gt; NULL</code>. Si ce comportement n'est
   pas adéquat, utilisez les prédicats <code class="literal">IS [<span class="optional"> NOT </span>]
    DISTINCT FROM</code> :
   </p><pre class="synopsis">
<em class="replaceable"><code>a</code></em> IS DISTINCT FROM <em class="replaceable"><code>b</code></em>
<em class="replaceable"><code>a</code></em> IS NOT DISTINCT FROM <em class="replaceable"><code>b</code></em>
   </pre><p>
   Pour les valeurs non NULL, <code class="literal">IS DISTINCT FROM</code> est
   identique à l'opérateur <code class="literal">&lt;&gt;</code>. Néanmoins, si les
   deux arguments sont NULL, il renvoie false et si un seul des deux
   arguments est NULL, il renvoie true. De la même façon, <code class="literal">IS NOT
    DISTINCT FROM</code> est identique à <code class="literal">=</code> pour les
   arguments non NULL, mais il renvoie true quand les deux arguments sont
   NULL et false quand un seul argument est NULL. De ce fait, ces prédicats
   agissent comme si NULL était une valeur normale, plus
   qu'<span class="quote">« <span class="quote">inconnue</span> »</span>.
  </p><p>
   <a id="id-1.5.8.8.15.1" class="indexterm"></a>
   <a id="id-1.5.8.8.15.2" class="indexterm"></a>
   <a id="id-1.5.8.8.15.3" class="indexterm"></a>
   <a id="id-1.5.8.8.15.4" class="indexterm"></a>
   Pour vérifier si une valeur est NULL ou non, utilisez le prédicat :
   </p><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> IS NULL
<em class="replaceable"><code>expression</code></em> IS NOT NULL
   </pre><p>
   ou les prédicats équivalents, mais non standards :
   </p><pre class="synopsis">
<em class="replaceable"><code>expression</code></em> ISNULL
<em class="replaceable"><code>expression</code></em> NOTNULL
   </pre><p>
   <a id="id-1.5.8.8.15.7" class="indexterm"></a>
  </p><p>
   N'écrivez <span class="emphasis"><em>pas</em></span>
   <code class="literal"><em class="replaceable"><code>expression</code></em> = NULL</code> car
   <code class="literal">NULL</code> n'est pas <span class="quote">« <span class="quote">égal à</span> »</span>
   <code class="literal">NULL</code>. (La valeur NULL représente une valeur inconnue,
   et il n'est pas possible de savoir si deux valeurs inconnues sont égales.)
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Certaines applications pourraient s'attendre que
    <code class="literal"><em class="replaceable"><code>expression</code></em> = NULL</code> renvoient
    true si <em class="replaceable"><code>expression</code></em> s'évalue à la valeur NULL.
    Il est hautement recommandé que ces applications soient modifiées pour se
    conformer au standard SQL. Néanmoins, si cela ne peut pas se faire, le
    paramètre <a class="xref" href="runtime-config-compatible.html#GUC-TRANSFORM-NULL-EQUALS">transform_null_equals</a> est disponible. S'il
    est activé, <span class="productname">PostgreSQL</span> convertira les clauses
    <code class="literal">x = NULL</code> en <code class="literal">x IS NULL</code>.
   </p></div><p>
   Si l'<em class="replaceable"><code>expression</code></em> est une valeur ligne, alors
   <code class="literal">IS NULL</code> est true quand l'expression de ligne elle-même
   est NULL ou quand tous les champs de la ligne sont NULL, alors que
   <code class="literal">IS NOT NULL</code> est true quand l'expression de ligne
   elle-même est non NULL et que tous les champs de la ligne sont non NULL. À
   cause de ce comportement, <code class="literal">IS NULL</code> et <code class="literal">IS NOT
    NULL</code> ne renvoient pas toujours des résultats inversés pour les
   expressions de ligne ; en particulier, une expression de ligne qui
   contient des champs NULL et non NULL renverra false pour les deux tests.
   par exemple :

</p></div>

```sql
SELECT ROW(1,2.5,'this is a test') = ROW(1, 3, 'not the same');

SELECT ROW(table.*) IS NULL FROM table;  -- detect all-null rows

SELECT ROW(table.*) IS NOT NULL FROM table;  -- detect all-non-null rows

SELECT NOT(ROW(table.*) IS NOT NULL) FROM TABLE; -- detect at least one null in rows
```

<div class="pgContent"><p>

   Dans certains cas, il pourrait être préférable d'écrire
   <em class="replaceable"><code>ligne</code></em> <code class="literal">IS DISTINCT FROM NULL</code>
   ou <em class="replaceable"><code>ligne</code></em> <code class="literal">IS NOT DISTINCT FROM
    NULL</code>, qui va simplement vérifier si la valeur de ligne globale
   est NULL, sans tester les champs de la ligne.
  </p><p>
   <a id="id-1.5.8.8.19.1" class="indexterm"></a>
   <a id="id-1.5.8.8.19.2" class="indexterm"></a>
   <a id="id-1.5.8.8.19.3" class="indexterm"></a>
   <a id="id-1.5.8.8.19.4" class="indexterm"></a>
   <a id="id-1.5.8.8.19.5" class="indexterm"></a>
   <a id="id-1.5.8.8.19.6" class="indexterm"></a>
   Les valeurs booléennes peuvent aussi être testées en utilisant les prédicats
   </p><pre class="synopsis">
<em class="replaceable"><code>boolean_expression</code></em> IS TRUE
<em class="replaceable"><code>boolean_expression</code></em> IS NOT TRUE
<em class="replaceable"><code>boolean_expression</code></em> IS FALSE
<em class="replaceable"><code>boolean_expression</code></em> IS NOT FALSE
<em class="replaceable"><code>boolean_expression</code></em> IS UNKNOWN
<em class="replaceable"><code>boolean_expression</code></em> IS NOT UNKNOWN
   </pre><p>
   Ils renverront toujours true ou false, jamais une valeur NULL, même quand
   l'opérande est NULL. Un argument NULL est traité comme la valeur logique
   <span class="quote">« <span class="quote">inconnue</span> »</span>. Notez que <code class="literal">IS UNKNOWN</code> et
   <code class="literal">IS NOT UNKNOWN</code> sont identiques à <code class="literal">IS
    NULL</code> et <code class="literal">IS NOT NULL</code>, respectivement, sauf que
   l'expression en argument doit être de type booléen.
  </p><p>
  Quelques fonctions de comparaison sont aussi disponibles, comme indiquées
  dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-FUNC-TABLE" title="Tableau 9.3. Fonctions de comparaison">Tableau 9.3</a>.
 </p><div class="table" id="FUNCTIONS-COMPARISON-FUNC-TABLE"><p class="title"><strong>Tableau 9.3. Fonctions de comparaison</strong></p><div class="table-contents"><table class="table" summary="Fonctions de comparaison" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.8.21.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">num_nonnulls</code> ( <code class="literal">VARIADIC</code> <code class="type">"any"</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'arguments non NULL.
      </p>
      <p>
       <code class="literal">num_nonnulls(1, NULL, 2)</code>
       → <code class="returnvalue">2</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.8.21.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">num_nulls</code> ( <code class="literal">VARIADIC</code> <code class="type">"any"</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'arguments NULL.
      </p>
      <p>
       <code class="literal">num_nulls(1, NULL, 2)</code>
       → <code class="returnvalue">1</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-logical.html" title="9.1. Opérateurs logiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.1. Opérateurs logiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-comparison.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-math.html" title="9.3. Fonctions et opérateurs mathématiques">9.3. Fonctions et opérateurs mathématiques <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/functions-comparison.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-comparison.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
