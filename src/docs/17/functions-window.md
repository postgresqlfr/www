---
title: "9.22. Fonctions de fenêtrage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions de fenêtrage</span><div class="supported-versions">Supported Versions: <a href="../18/functions-window.html">18</a> / <strong>17</strong> / <a href="../16/functions-window.html">16</a> / <a href="../15/functions-window.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-aggregate.html" title="9.21. Fonctions d&#x27;agrégat"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.21. Fonctions d&#x27;agrégat</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-window.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-merge-support.html" title="9.23. Fonctions de support pour la commande Merge">9.23. Fonctions de support pour la commande Merge <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
</p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-aggregate.html" title="9.21. Fonctions d&#x27;agrégat"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.21. Fonctions d&#x27;agrégat</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-window.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-merge-support.html" title="9.23. Fonctions de support pour la commande Merge">9.23. Fonctions de support pour la commande Merge <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/functions-window.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-window.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
