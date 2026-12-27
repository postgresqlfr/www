---
title: "9.22. Fonctions de fenêtrage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions de fenêtrage</span><div class="supported-versions">Supported Versions: <a href="../18/functions-window.html">18</a> / <strong>17</strong> / <a href="../16/functions-window.html">16</a> / <a href="../15/functions-window.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-merge-support.html" title="9.23. Fonctions de support pour la commande Merge">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.21. Fonctions d'agrégat </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.23. Fonctions de support pour la commande Merge</td></tr></table></div></div>

## 9\.22\. Fonctions de fenêtrage { id="FUNCTIONS-WINDOW" }

<div class="pgContent"><a id="id-1.5.8.28.2" class="indexterm"></a><p>
Les <em class="firstterm">fonctions de fenêtrage</em> fournissent des moyens
pour réaliser des calculs sur des ensembles de lignes relatives à la ligne
actuelle de la requête. Voir <a class="xref" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage">Section 3.5</a> pour une
introduction à cette fonctionnalité, et <a class="xref" href="sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS" title="4.2.8. Appels de fonction de fenêtrage">Section 4.2.8</a> pour les détails sur la syntaxe.
</p><p>
Les fonctions de fenêtrage natives sont montrées dans <a class="xref" href="functions-window.html#FUNCTIONS-WINDOW-TABLE" title="Tableau 9.65. Fonctions de fenêtrage à usage général">Tableau 9.65</a>. Notez que ces fonctions
<span class="emphasis"><em>doivent</em></span> être appelées en utilisant la syntaxe des
fonctions de fénêtrage, c'est-à-dire en utilisant une clause
<code class="literal">OVER</code>.
</p><p>
En plus de ces fonctions, toute fonction d'agrégat standard native ou
définie par un utilisateur (donc pas les agrégats à ensemble ordonné ou à
ensemble hypothétique) peut être utilisée comme une fonction de
fenêtrage ; voir <a class="xref" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">Section 9.21</a> pour une liste
des agrégats natifs. Les fonctions d'agrégat agissent comme des fonctions
de fenêtrage quand une clause <code class="literal">OVER</code> est utilisée pour
l'appel ; sinon elles agissent comme des agrégats standards et
renvoient une seule ligne pour un ensemble complet.
</p><div class="table" id="FUNCTIONS-WINDOW-TABLE"><p class="title"><strong>Tableau 9.65. Fonctions de fenêtrage à usage général</strong></p><div class="table-contents"><table class="table" summary="Fonctions de fenêtrage à usage général" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
     Fonction
    </p>
    <p>
     Description
    </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.1.1.1.1" class="indexterm"></a>
     <code class="function">row_number</code> ()
     → <code class="returnvalue">bigint</code>
    </p>
    <p>
     Renvoie le nombre de la ligne courante dans sa partition, en commençant
     à 1.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">rank</code> ()
     → <code class="returnvalue">bigint</code>
    </p>
    <p>
     Renvoie le range de la ligne courante, avec des trous ;
     c'est-à-dire le <code class="function">row_number</code> de la première ligne
     dans son groupe.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.3.1.1.1" class="indexterm"></a>
     <code class="function">dense_rank</code> ()
     → <code class="returnvalue">bigint</code>
    </p>
    <p>
     Renvoie le range de la ligne courante, sans trous ; cette
     fonction compte réellement les groupes.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.4.1.1.1" class="indexterm"></a>
     <code class="function">percent_rank</code> ()
     → <code class="returnvalue">double precision</code>
    </p>
    <p>
     Renvoie le rang relatif de la ligne courante, c'est-à-dire
     (<code class="function">rank</code> - 1) / (total de lignes dans la partition - 1).
     La valeur est donc comprise entre 0 et 1, les deux inclus.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.5.1.1.1" class="indexterm"></a>
     <code class="function">cume_dist</code> ()
     → <code class="returnvalue">double precision</code>
    </p>
    <p>
     Renvoie la distribution cumulative, c'est-à-dire (nombre de lignes dans
     la partition précédente ou nombre de groupes à partir de la ligne courante)
     / (total de lignes dans la partition).
     La valeur est donc comprise entre 1/<em class="parameter"><code>N</code></em> et 1.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.6.1.1.1" class="indexterm"></a>
     <code class="function">ntile</code> ( <em class="parameter"><code>num_buckets</code></em> <code class="type">integer</code> )
     → <code class="returnvalue">integer</code>
    </p>
    <p>
     Renvoie un entier entre 1 et la valeur argument, divisant la partition
     aussi également que possible.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.7.1.1.1" class="indexterm"></a>
     <code class="function">lag</code> ( <em class="parameter"><code>value</code></em> <code class="type">anycompatible</code>
     [<span class="optional">, <em class="parameter"><code>offset</code></em> <code class="type">integer</code>
      [<span class="optional">, <em class="parameter"><code>default</code></em> <code class="type">anycompatible</code> </span>]</span>] )
     → <code class="returnvalue">anycompatible</code>
    </p>
    <p>
     Renvoie <em class="parameter"><code>value</code></em> évaluée à la ligne qui se trouve
     à <em class="parameter"><code>offset</code></em> lignes avant la ligne actuelle dans la
     partition ; si une telle ligne n'existe pas, renvoie
     <em class="parameter"><code>default</code></em> à la place (qui doit être d'un type compatible
     avec <em class="parameter"><code>value</code></em>). <em class="parameter"><code>offset</code></em> et
     <em class="parameter"><code>default</code></em> sont évalués suivant la ligne actuelle.
     Par défaut, <em class="parameter"><code>offset</code></em> vaut 1 et
     <em class="parameter"><code>default</code></em> vaut <code class="literal">NULL</code>.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.8.1.1.1" class="indexterm"></a>
     <code class="function">lead</code> ( <em class="parameter"><code>value</code></em> <code class="type">anycompatible</code>
     [<span class="optional">, <em class="parameter"><code>offset</code></em> <code class="type">integer</code>
      [<span class="optional">, <em class="parameter"><code>default</code></em> <code class="type">anycompatible</code> </span>]</span>] )
     → <code class="returnvalue">anycompatible</code>
    </p>
    <p>
     Renvoie <em class="parameter"><code>value</code></em> évaluée à la ligne qui se trouve
     à <em class="parameter"><code>offset</code></em> lignes après la ligne actuelle dans la
     partition ; si une telle ligne n'existe pas, renvoie
     <em class="parameter"><code>default</code></em> à la place (qui doit être d'un type compatible
     que <em class="parameter"><code>value</code></em>). <em class="parameter"><code>offset</code></em> et
     <em class="parameter"><code>default</code></em> sont évalués suivant la ligne actuelle.
     Par défaut, <em class="parameter"><code>offset</code></em> vaut 1 et
     <em class="parameter"><code>default</code></em> vaut <code class="literal">NULL</code>.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.9.1.1.1" class="indexterm"></a>
     <code class="function">first_value</code> ( <em class="parameter"><code>value</code></em> <code class="type">anyelement</code> )
     → <code class="returnvalue">anyelement</code>
    </p>
    <p>
     Renvoie <em class="parameter"><code>value</code></em> évaluée à la première ligne de la
     fenêtre.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.10.1.1.1" class="indexterm"></a>
     <code class="function">last_value</code> ( <em class="parameter"><code>value</code></em> <code class="type">anyelement</code> )
     → <code class="returnvalue">anyelement</code>
    </p>
    <p>
     Renvoie <em class="parameter"><code>value</code></em> évaluée à la dernière ligne de la
     fenêtre.
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
    <a id="id-1.5.8.28.6.2.2.11.1.1.1" class="indexterm"></a>
    <code class="function">pg_get_partition_constraintdef</code> ( <em class="parameter"><code>table</code></em> <code class="type">oid</code> )
    → <code class="returnvalue">text</code>
   </p>
   <p>
    Reconstruit la définition d'une contrainte de partition.
    (C'est une reconstruction décompilée, pas le texte original de la commande.)
   </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.28.6.2.2.12.1.1.1" class="indexterm"></a>
     <code class="function">nth_value</code> ( <em class="parameter"><code>value</code></em> <code class="type">anyelement</code>, <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
     → <code class="returnvalue">anyelement</code>
    </p>
    <p>
     Renvoie <em class="parameter"><code>value</code></em> évaluée à la ligne qui se trouve
     à la <em class="parameter"><code>n</code></em>-ième ligne de la fenêtre (en comptant à
     partir de 1) ; renvoie <code class="literal">NULL</code> si cette ligne
     n'existe pas.
    </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
Toutes les fonctions listées dans <a class="xref" href="functions-window.html#FUNCTIONS-WINDOW-TABLE" title="Tableau 9.65. Fonctions de fenêtrage à usage général">Tableau 9.65</a>
dépendent de l'ordre de tri indiqué par la clause <code class="literal">ORDER
 BY</code> sur la définition de la fenêtre associée. Les lignes qui ne
sont pas distinctes lors de la seule considération des colonnes
<code class="literal">ORDER BY</code> sont des <em class="firstterm">peers</em>. Les
quatre fonctions de rang (y compris <code class="function">cume_dist</code>) sont
définies pour qu'elles donnent la même réponse pour toutes les lignes d'un
groupe peer.
</p><p>
Notez que les fonctions <code class="function">first_value</code>,
<code class="function">last_value</code> et <code class="function">nth_value</code> ne
prennent en compte que les lignes à l'intérieur d'une
<span class="quote">« <span class="quote">fenêtre</span> »</span>, qui, par défaut, contient les lignes du début de la
partition jusqu'au dernier peer de la ligne actuelle. Ceci risque de donner
des résultats sans intérêt pour <code class="function">last_value</code> et quelques
fois aussi pour <code class="function">nth_value</code>. Vous pouvez redéfinir la
fenêtre en ajoutant une spécification convenable (<code class="literal">RANGE</code>,
<code class="literal">ROWS</code> ou <code class="literal">GROUPS</code>) à la clause
<code class="literal">OVER</code>. Voir <a class="xref" href="sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS" title="4.2.8. Appels de fonction de fenêtrage">Section 4.2.8</a>
pour plus d'informations.
</p><p>
Quand une fonction d'agrégat est utilisée comme fonction de fenêtrage, elle
agrège les lignes dans la fenêtre de la ligne courante. Un agrégat utilisé
avec <code class="literal">ORDER BY</code> et la définition par défaut de la fenêtre
produit un type de comportement du style <span class="quote">« <span class="quote">somme mouvante</span> »</span>, qui
pourrait être ou pas ce qui est souhaité. Pour obtenir l'agrégat sur la
partition complète, n'utilisez pas <code class="literal">ORDER BY</code> ou utilisez
<code class="literal">ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED
 FOLLOWING</code>. Les autres spécifications de fenêtre peuvent être
utilisées pour obtenir d'autres effets.
</p><div class="note"><h3 class="title">Note</h3><p>
 Le standard SQL définit une option <code class="literal">RESPECT NULLS</code> ou
 <code class="literal">IGNORE NULLS</code> pour les fonctions
 <code class="function">lead</code>, <code class="function">lag</code>,
 <code class="function">first_value</code>, <code class="function">last_value</code> et
 <code class="function">nth_value</code>. Ceci n'est pas couvert dans
 <span class="productname">PostgreSQL</span> : le comportement est toujours
 identique au comportement par défaut du standard, autrement dit
 <code class="literal">RESPECT NULLS</code>. De même, les options du standard
 <code class="literal">FROM FIRST</code> et <code class="literal">FROM LAST</code> pour
 <code class="function">nth_value</code> ne sont pas supportées : seul le
 comportement par défaut, <code class="literal">FROM FIRST</code>, l'est. (Vous
 pouvez obtenir le résultat de <code class="literal">FROM LAST</code> en inversant le
 tri <code class="literal">ORDER BY</code>.)
</p></div></div>
