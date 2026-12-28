---
title: "9.19. Fonctions et opérateurs tableau"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs tableau</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/functions-array.html">17</a> / <a href="../16/functions-array.html">16</a> / <a href="../15/functions-array.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-conditional.html" title="9.18. Expressions conditionnelles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.18. Expressions conditionnelles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-array.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-range.html" title="9.20. Fonctions et opérateurs sur les intervalles simple/multiple">9.20. Fonctions et opérateurs sur les intervalles simple/multiple <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.19\. Fonctions et opérateurs tableau { id="FUNCTIONS-ARRAY" }

<div class="pgContent"><p>
 <a class="xref" href="functions-array.html#ARRAY-OPERATORS-TABLE" title="Tableau 9.56. Opérateurs de tableau">Tableau 9.56</a> montre les opérateurs spécialisés
 disponibles pour les types tableau. En plus de ces derniers, les opérateurs
 habituels de comparaison montrés dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> sont disponibles pour les
 tableaux. Les opérateurs de comparaison comparent le contenu des tableaux
 éléments par éléments, en utilisant la fonction de comparaison B-tree par
 défaut pour le type de données de l'élément, et trient en se basant sur la
 première différence rencontrée. Dans les tableaux multi-dimensionnels, les
 éléments sont visités dans l'ordre des lignes (le dernier indice varie plus
 rapidement). Si les contenus de deux tableaux sont identiques mais que leur
 dimension est différente, la première différence dans l'information de
 dimension détermine l'ordre de tri.
</p><div class="table" id="ARRAY-OPERATORS-TABLE"><p class="title"><strong>Tableau 9.56. Opérateurs de tableau</strong></p><div class="table-contents"><table class="table" summary="Opérateurs de tableau" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Opérateur
     </p>
     <p>
      Description
     </p>
     <p>
      Exemple(s)
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <code class="type">anyarray</code> <code class="literal">@&gt;</code> <code class="type">anyarray</code>
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Est-ce que le premier tableau contient le second, autrement dit,
      est-ce que chaque élément apparaissant dans le deuxième tableau est
      égal à un élément du premier tableau ? (les duplicats ne sont pas
      traités spécialement, donc <code class="literal">ARRAY[1]</code> et
      <code class="literal">ARRAY[1,1]</code> sont tous les deux considérés comme
      contenant l'autre.)
     </p>
     <p>
      <code class="literal">ARRAY[1,4,3] @&gt; ARRAY[3,1,3]</code>
      → <code class="returnvalue">t</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="type">anyarray</code> <code class="literal">&lt;@</code> <code class="type">anyarray</code>
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Est-ce que le premier tableau est contenu par le second ?
     </p>
     <p>
      <code class="literal">ARRAY[2,2,7] &lt;@ ARRAY[1,7,4,2,6]</code>
      → <code class="returnvalue">t</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="type">anyarray</code> <code class="literal">&amp;&amp;</code> <code class="type">anyarray</code>
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Est-ce que les tableaux se surchargent, autrement dit ont des éléments
      en commun ?
     </p>
     <p>
      <code class="literal">ARRAY[1,4,3] &amp;&amp; ARRAY[2,1]</code>
      → <code class="returnvalue">t</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="type">anycompatiblearray</code> <code class="literal">||</code> <code class="type">anycompatiblearray</code>
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Concatène les deux tableaux. Concaténer un tableau NULL ou un tableau
      vide est une opération vide ; sinon les tableaux doivent avoir le
      même nombre de dimensions (comme illustré dans le premier exemple)
      ou différer de 1 dans le nombre de dimensions (comme illustré dans le
      second exemple).
      Si les tableaux n'ont pas des éléments de types identiques, ils seront convertis
      dans un type commun (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>).
     </p>
     <p>
      <code class="literal">ARRAY[1,2,3] || ARRAY[4,5,6,7]</code>
      → <code class="returnvalue">{1,2,3,4,5,6,7}</code>
     </p>
     <p>
      <code class="literal">ARRAY[1,2,3] || ARRAY[[4,5,6],[7,8,9.9]]</code>
      → <code class="returnvalue">{{1,2,3},{4,5,6},{7,8,9.9}}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="type">anycompatible</code> <code class="literal">||</code> <code class="type">anycompatiblearray</code>
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Concatène un élément au début d'un tableau (qui doit être vide ou à une
      dimension).
     </p>
     <p>
      <code class="literal">3 || ARRAY[4,5,6]</code>
      → <code class="returnvalue">{3,4,5,6}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="type">anycompatiblearray</code> <code class="literal">||</code> <code class="type">anycompatible</code>
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Concatène un élément à la fin d'un tableau (qui doit être vide ou à une
      dimension).
     </p>
     <p>
      <code class="literal">ARRAY[4,5,6] || 7</code>
      → <code class="returnvalue">{4,5,6,7}</code>
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 Voir <a class="xref" href="arrays.html" title="8.15. Tableaux">Section 8.15</a> pour plus de détails sur le comportement
 des opérateurs pour tableau. Voir <a class="xref" href="indexes-types.html" title="11.2. Types d'index">Section 11.2</a> pour plus
 de détails sur les opérateurs supportant des opérations indexées.
</p><p>
 <a class="xref" href="functions-array.html#ARRAY-FUNCTIONS-TABLE" title="Tableau 9.57. Fonctions tableau">Tableau 9.57</a> montre les fonctions disponibles
 pour utilisation avec des types tableau. Voir <a class="xref" href="arrays.html" title="8.15. Tableaux">Section 8.15</a>
 pour plus d'informations et d'exemples sur l'utilisation de ces fonctions.
</p><div class="table" id="ARRAY-FUNCTIONS-TABLE"><p class="title"><strong>Tableau 9.57. Fonctions tableau</strong></p><div class="table-contents"><table class="table" summary="Fonctions tableau" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p>
     <p>
      Exemple(s)
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">array_append</code> ( <code class="type">anycompatiblearray</code>, <code class="type">anycompatible</code> )
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Ajoute un élément à la fin d'un tableau (identique à l'opérateur
      <code class="type">anycompatiblearray</code> <code class="literal">||</code> <code class="type">anycompatible</code>).
     </p>
     <p>
      <code class="literal">array_append(ARRAY[1,2], 3)</code>
      → <code class="returnvalue">{1,2,3}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">array_cat</code> ( <code class="type">anycompatiblearray</code>, <code class="type">anycompatiblearray</code> )
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Concatène deux tableaux (identique à l'opérateur
      <code class="type">anycompatiblearray</code> <code class="literal">||</code> <code class="type">anycompatiblearray</code>).
     </p>
     <p>
      <code class="literal">array_cat(ARRAY[1,2,3], ARRAY[4,5])</code>
      → <code class="returnvalue">{1,2,3,4,5}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">array_dims</code> ( <code class="type">anyarray</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie une représentation textuelle des dimensions du tableau.
     </p>
     <p>
      <code class="literal">array_dims(ARRAY[[1,2,3], [4,5,6]])</code>
      → <code class="returnvalue">[1:2][1:3]</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.4.1.1.1" class="indexterm"></a>
      <code class="function">array_fill</code> ( <code class="type">anyelement</code>, <code class="type">integer[]</code>
      [<span class="optional">, <code class="type">integer[]</code> </span>] )
      → <code class="returnvalue">anyarray</code>
     </p>
     <p>
      Renvoie un tableau rempli de copies de la valeur donnée, ayant les
      dimensions de longueurs spécifiés par le deuxième argument. Le
      troisième argument optionnel fournit des valeurs de limite basse pour
      chaque dimension (qui vaut par défaut <code class="literal">1</code>).
     </p>
     <p>
      <code class="literal">array_fill(11, ARRAY[2,3])</code>
      → <code class="returnvalue">{{11,11,11},{11,11,11}}</code>
     </p>
     <p>
      <code class="literal">array_fill(7, ARRAY[3], ARRAY[2])</code>
      → <code class="returnvalue">[2:4]={7,7,7}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.5.1.1.1" class="indexterm"></a>
      <code class="function">array_length</code> ( <code class="type">anyarray</code>, <code class="type">integer</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie la longueur de la dimension réclamée du tableau.
      (Renvoie NULL à la place de 0 pour des dimensions vides ou manquantes.)
     </p>
     <p>
      <code class="literal">array_length(array[1,2,3], 1)</code>
      → <code class="returnvalue">3</code>
     </p>
     <p>
      <code class="literal">array_length(array[]::int[], 1)</code>
      → <code class="returnvalue">NULL</code>
     </p>
     <p>
      <code class="literal">array_length(array['text'], 2)</code>
      → <code class="returnvalue">NULL</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.6.1.1.1" class="indexterm"></a>
      <code class="function">array_lower</code> ( <code class="type">anyarray</code>, <code class="type">integer</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie la limite basse de la dimension réclamée du tableau.
     </p>
     <p>
      <code class="literal">array_lower('[0:2]={1,2,3}'::integer[], 1)</code>
      → <code class="returnvalue">0</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.7.1.1.1" class="indexterm"></a>
      <code class="function">array_ndims</code> ( <code class="type">anyarray</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie le nombre de dimensions du tableau.
     </p>
     <p>
      <code class="literal">array_ndims(ARRAY[[1,2,3], [4,5,6]])</code>
      → <code class="returnvalue">2</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">array_position</code> ( <code class="type">anycompatiblearray</code>, <code class="type">anycompatible</code> [<span class="optional">, <code class="type">integer</code> </span>] )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie l'indice de la première occurrence du second argument dans le
      tableau, ou <code class="literal">NULL</code> s'il n'est pas présent. Si le
      troisième argument est donné, la recherche commence à cet indice. Le
      tableau doit être d'une dimension. Les comparaisons se font en
      utilisant les sémantiques de <code class="literal">IS NOT DISTINCT FROM</code>,
      donc il est possible de rechercher un <code class="literal">NULL</code>.
     </p>
     <p>
      <code class="literal">array_position(ARRAY['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'], 'mon')</code>
      → <code class="returnvalue">2</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">array_positions</code> ( <code class="type">anycompatiblearray</code>, <code class="type">anycompatible</code> )
      → <code class="returnvalue">integer[]</code>
     </p>
     <p>
      Renvoie un tableau des indices de toutes les occurrences du deuxième
      argument dans le tableau donné comme premier argument. Le tableau doit
      être à une dimension. Les comparaisons sont effectuées en utilisant
      les sémantiques de <code class="literal">IS NOT DISTINCT FROM</code>, il est
      donc possible de rechercher un <code class="literal">NULL</code>.
      <code class="literal">NULL</code> n'est renvoyé que si le tableau vaut
      <code class="literal">NULL</code> ; si la valeur n'est pas trouvée dans le
      tableau, un tableau vide est renvoyé.
     </p>
     <p>
      <code class="literal">array_positions(ARRAY['A','A','B','A'], 'A')</code>
      → <code class="returnvalue">{1,2,4}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.10.1.1.1" class="indexterm"></a>
      <code class="function">array_prepend</code> ( <code class="type">anycompatible</code>, <code class="type">anycompatiblearray</code> )
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Ajoute un élément au début d'un tableau (identique à l'opérateur
      <code class="type">anyelement</code> <code class="literal">||</code> <code class="type">anyarray</code>).
     </p>
     <p>
      <code class="literal">array_prepend(1, ARRAY[2,3])</code>
      → <code class="returnvalue">{1,2,3}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.11.1.1.1" class="indexterm"></a>
      <code class="function">array_remove</code> ( <code class="type">anycompatiblearray</code>, <code class="type">anycompatible</code> )
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Supprime tous les éléments identiques à la valeur donnée à partir du
      tableau. Le tableau doit être à une dimension. Les comparaisons sont
      faites en utilisant les sémantiques de <code class="literal">IS NOT DISTINCT
       FROM</code>, dont il est possible de supprimer un
      <code class="literal">NULL</code>.
     </p>
     <p>
      <code class="literal">array_remove(ARRAY[1,2,3,2], 2)</code>
      → <code class="returnvalue">{1,3}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.12.1.1.1" class="indexterm"></a>
      <code class="function">array_replace</code> ( <code class="type">anycompatiblearray</code>, <code class="type">anycompatible</code>, <code class="type">anyelement</code> )
      → <code class="returnvalue">anycompatiblearray</code>
     </p>
     <p>
      Remplace chaque élément de tableau égal au second argument avec le
      troisième argument.
     </p>
     <p>
      <code class="literal">array_replace(ARRAY[1,2,5,4], 5, 3)</code>
      → <code class="returnvalue">{1,2,3,4}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.25.6.2.2.13.1.1.1" class="indexterm"></a>
     <code class="function">array_reverse</code> ( <code class="type">anyarray</code> )
     → <code class="returnvalue">anyarray</code>
    </p>
    <p>
     Inverse la première dimension du tableau.
    </p>
    <p>
     <code class="literal">array_reverse(ARRAY[[1,2],[3,4],[5,6]])</code>
     → <code class="returnvalue">{{5,6},{3,4},{1,2}}</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.25.6.2.2.14.1.1.1" class="indexterm"></a>
     <code class="function">array_sample</code> ( <em class="parameter"><code>array</code></em> <code class="type">anyarray</code>, <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
     → <code class="returnvalue">anyarray</code>
    </p>
    <p>
     Renvoie un tableau de <em class="parameter"><code>n</code></em> éléments sélectionnés au
     hasard dans <em class="parameter"><code>array</code></em>. <em class="parameter"><code>n</code></em> ne peut
     pas dépasser la longueur de la première dimension de
     <em class="parameter"><code>array</code></em>. Si <em class="parameter"><code>array</code></em> est
     multi-dimensionnel, un <span class="quote">« <span class="quote">item</span> »</span> est une partie ayant un premier
     indice indiqué.
    </p>
    <p>
     <code class="literal">array_sample(ARRAY[1,2,3,4,5,6], 3)</code>
     → <code class="returnvalue">{2,6,1}</code>
    </p>
    <p>
     <code class="literal">array_sample(ARRAY[[1,2],[3,4],[5,6]], 2)</code>
     → <code class="returnvalue">{{5,6},{1,2}}</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.25.6.2.2.15.1.1.1" class="indexterm"></a>
     <code class="function">array_shuffle</code> ( <code class="type">anyarray</code> )
     → <code class="returnvalue">anyarray</code>
    </p>
    <p>
     Mélange au hasard la première dimension du tableau.
    </p>
    <p>
     <code class="literal">array_shuffle(ARRAY[[1,2],[3,4],[5,6]])</code>
     → <code class="returnvalue">{{5,6},{1,2},{3,4}}</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.25.6.2.2.16.1.1.1" class="indexterm"></a>
     <code class="function">array_sort</code> (
       <em class="parameter"><code>array</code></em> <code class="type">anyarray</code>
       [<span class="optional">, <em class="parameter"><code>descending</code></em> <code class="type">boolean</code>
       [<span class="optional">, <em class="parameter"><code>nulls_first</code></em> <code class="type">boolean</code>
       </span>]</span>] )
     → <code class="returnvalue">anyarray</code>
    </p>
    <p>
     Trie la première dimension du tableau. L'ordre de tri est déterminé par l'ordre
     de tri par défaut du type des éléments du tableau ; néanmoins si le type
     d'éléments est collationnable, la collation à utilier peut être spécifié en
     ajoutant une clause <code class="literal">COLLATE</code> à l'argument
     <em class="parameter"><code>array</code></em>.
    </p>
    <p>
     Si <em class="parameter"><code>descending</code></em> est true, alors trie en ordre descendant,
     sinon tri ascendant. Si omis, le tri par défaut est ascendant. Si
     <em class="parameter"><code>nulls_first</code></em> est true, alors les NULL apparaissent
     avant les valeurs non NULL, sinon les NULL apparaissent après les valeurs
     non NULL. Si omis, <em class="parameter"><code>nulls_first</code></em> est considéré comme
     ayant la même valeur que <em class="parameter"><code>descending</code></em>.
    </p>
    <p>
     <code class="literal">array_sort(ARRAY[[2,4],[2,1],[6,5]])</code>
     → <code class="returnvalue">{{2,1},{2,4},{6,5}}</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="FUNCTION-ARRAY-TO-STRING" class="indexterm"></a>
      <code class="function">array_to_string</code> ( <em class="parameter"><code>array</code></em> <code class="type">anyarray</code>, <em class="parameter"><code>delimiter</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>null_string</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Convertit chaque élément de tableau en sa représentation textuelle, et
      les concatène en les séparant par la chaîne <em class="parameter"><code>delimiter</code></em>.
      Si <em class="parameter"><code>null_string</code></em> est indiqué et ne vaut pas
      <code class="literal">NULL</code>, alors les entrées de tableau <code class="literal">NULL</code>
      sont représentées par cette chaîne ; sinon elles sont omises.
      Voir aussi <a class="link" href="functions-string.html#FUNCTION-STRING-TO-ARRAY"><code class="function">string_to_array</code></a>.
     </p>
     <p>
      <code class="literal">array_to_string(ARRAY[1, 2, 3, NULL, 5], ',', '*')</code>
      → <code class="returnvalue">1,2,3,*,5</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.18.1.1.1" class="indexterm"></a>
      <code class="function">array_upper</code> ( <code class="type">anyarray</code>, <code class="type">integer</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie la limite haute de la dimension demandée du tableau.
     </p>
     <p>
      <code class="literal">array_upper(ARRAY[1,8,3,7], 1)</code>
      → <code class="returnvalue">4</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.19.1.1.1" class="indexterm"></a>
      <code class="function">cardinality</code> ( <code class="type">anyarray</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie le nombre total d'éléments dans le tableau, ou 0 si le tableau
      est vide.
     </p>
     <p>
      <code class="literal">cardinality(ARRAY[[1,2],[3,4]])</code>
      → <code class="returnvalue">4</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.20.1.1.1" class="indexterm"></a>
      <code class="function">trim_array</code> ( <em class="parameter"><code>array</code></em> <code class="type">anyarray</code>, <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
      → <code class="returnvalue">anyarray</code>
     </p>
     <p>
      Coupe un tableau en supprimant les <em class="parameter"><code>n</code></em> derniers éléments.
      Si le tableau est multidimensionnel, seule la première dimension est coupée.
     </p>
     <p>
      <code class="literal">trim_array(ARRAY[1,2,3,4,5,6], 2)</code>
      → <code class="returnvalue">{1,2,3,4}</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.25.6.2.2.21.1.1.1" class="indexterm"></a>
      <code class="function">unnest</code> ( <code class="type">anyarray</code> )
      → <code class="returnvalue">setof anyelement</code>
     </p>
     <p>
      Étend un tableau en un ensemble de lignes. Les éléments du tableau sont
      lus dans l'ordre de stockage.
     </p>
     <p>
      <code class="literal">unnest(ARRAY[1,2])</code>
      → <code class="returnvalue"></code>
      </p><pre class="programlisting">
 1
 2
</pre><p>
       </p>
       <p>
        <code class="literal">unnest(ARRAY[['foo','bar'],['baz','quux']])</code>
        → <code class="returnvalue"></code>
</p><pre class="programlisting">
 foo
 bar
 baz
 quux
      </pre><p>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="function">unnest</code> ( <code class="type">anyarray</code>, <code class="type">anyarray</code> [<span class="optional">, ... </span>] )
      → <code class="returnvalue">setof anyelement, anyelement [, ... ]</code>
     </p>
     <p>
      Étend plusieurs tableaux (potentiellement de types de données
      différents) en un ensemble de lignes. Si les tableaux ne sont pas de la
      même longueur, alors les plus courts sont alignés avec des
      <code class="literal">NULL</code>. Cette forme est seulement autorisée dans la
      clause FROM d'une requête ; voir <a class="xref" href="queries-table-expressions.html#QUERIES-TABLEFUNCTIONS" title="7.2.1.4. Fonctions de table">Section 7.2.1.4</a>.
     </p>
     <p>
      <code class="literal">select * from unnest(ARRAY[1,2], ARRAY['foo','bar','baz']) as x(a,b)</code>
      → <code class="returnvalue"></code>
      </p><pre class="programlisting">
 a |  b
---+-----
 1 | foo
 2 | bar
   | baz
      </pre><p>
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 Voir aussi <a class="xref" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">Section 9.21</a> sur la fonction d'agrégat
 <code class="function">array_agg</code> pour une utilisation avec les tableaux.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-conditional.html" title="9.18. Expressions conditionnelles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.18. Expressions conditionnelles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-array.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-range.html" title="9.20. Fonctions et opérateurs sur les intervalles simple/multiple">9.20. Fonctions et opérateurs sur les intervalles simple/multiple <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/functions-array.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-array.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
