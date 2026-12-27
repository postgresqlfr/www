---
title: "9.1. Opérateurs logiques"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Opérateurs logiques</span><div class="supported-versions">Supported Versions: <a href="../18/functions-logical.html">18</a> / <a href="../17/functions-logical.html">17</a> / <a href="../16/functions-logical.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-comparison.html" title="9.2. Fonctions et opérateurs de comparaison">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 9. Fonctions et opérateurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.2. Fonctions et opérateurs de comparaison</td></tr></table></div></div>

## 9\.1\. Opérateurs logiques { id="FUNCTIONS-LOGICAL" }

<div class="pgContent"><a id="id-1.5.8.7.2" class="indexterm"></a><a id="id-1.5.8.7.3" class="indexterm"></a><p>
   Les opérateurs logiques habituels sont disponibles :

   <a id="id-1.5.8.7.4.1" class="indexterm"></a>

   <a id="id-1.5.8.7.4.2" class="indexterm"></a>

   <a id="id-1.5.8.7.4.3" class="indexterm"></a>

   <a id="id-1.5.8.7.4.4" class="indexterm"></a>

   <a id="id-1.5.8.7.4.5" class="indexterm"></a>

   <a id="id-1.5.8.7.4.6" class="indexterm"></a>

   </p><pre class="synopsis">
<code class="type">boolean</code> <code class="literal">AND</code> <code class="type">boolean</code> → <code class="returnvalue">boolean</code>
<code class="type">boolean</code> <code class="literal">OR</code> <code class="type">boolean</code> → <code class="returnvalue">boolean</code>
<code class="literal">NOT</code> <code class="type">boolean</code> → <code class="returnvalue">boolean</code>
   </pre><p>

   Le <acronym class="acronym">SQL</acronym> utilise un système logique en trois valeurs,
   avec true, false et <code class="literal">null</code>, qui représente une valeur
   <span class="quote">« <span class="quote">inconnue</span> »</span>. Voici les tables de vérités :

   </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th><em class="replaceable"><code>a</code></em></th><th><em class="replaceable"><code>b</code></em></th><th><em class="replaceable"><code>a</code></em> AND <em class="replaceable"><code>b</code></em></th><th><em class="replaceable"><code>a</code></em> OR <em class="replaceable"><code>b</code></em></th></tr></thead><tbody><tr><td>TRUE</td><td>TRUE</td><td>TRUE</td><td>TRUE</td></tr><tr><td>TRUE</td><td>FALSE</td><td>FALSE</td><td>TRUE</td></tr><tr><td>TRUE</td><td>NULL</td><td>NULL</td><td>TRUE</td></tr><tr><td>FALSE</td><td>FALSE</td><td>FALSE</td><td>FALSE</td></tr><tr><td>FALSE</td><td>NULL</td><td>FALSE</td><td>NULL</td></tr><tr><td>NULL</td><td>NULL</td><td>NULL</td><td>NULL</td></tr></tbody></table></div><p>

   </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /></colgroup><thead><tr><th><em class="replaceable"><code>a</code></em></th><th>NOT <em class="replaceable"><code>a</code></em></th></tr></thead><tbody><tr><td>TRUE</td><td>FALSE</td></tr><tr><td>FALSE</td><td>TRUE</td></tr><tr><td>NULL</td><td>NULL</td></tr></tbody></table></div><p>
  </p><p>
   Les opérateurs <code class="literal">AND</code> et <code class="literal">OR</code> sont
   commutatifs, c'est-à-dire que vous pouvez intervertir les opérandes gauche
   et droit sans changer le résultat. (Néanmoins, il n'est pas garanti que
   l'opérande gauche est évaluée avant l'opérande droit. Voir <a class="xref" href="sql-expressions.html#SYNTAX-EXPRESS-EVAL" title="4.2.14. Règles d'évaluation des expressions">Section 4.2.14</a> pour plus d'informations sur l'ordre
   d'évaluation des sous-expressions.)
  </p></div>
