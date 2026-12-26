<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.2. Fonctions et opérateurs de comparaison</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-logical.html" title="9.1. Opérateurs logiques" /><link rel="next" href="functions-math.html" title="9.3. Fonctions et opérateurs mathématiques" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs de comparaison</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-logical.html" title="9.1. Opérateurs logiques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-math.html" title="9.3. Fonctions et opérateurs mathématiques">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.1. Opérateurs logiques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.3. Fonctions et opérateurs mathématiques</td></tr></table></div><div class="sect1" id="FUNCTIONS-COMPARISON"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.2. Fonctions et opérateurs de comparaison <a href="#FUNCTIONS-COMPARISON" class="id_link">#</a></h2></div></div></div><a id="id-1.5.8.8.2" class="indexterm"></a><p>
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
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>