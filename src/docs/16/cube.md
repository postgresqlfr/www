---
title: "F.11. cube -- un type de données cube multidimensionnel"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">cube  --  un type de données cube multidimensionnel</span><div class="supported-versions">Supported Versions: <a href="../18/cube.html">18</a> / <a href="../17/cube.html">17</a> / <strong>16</strong> / <a href="../15/cube.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="citext.html" title="F.10. citext  --  un type chaîne de caractères insensible à la casse"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.10. citext  --  un type chaîne de caractères insensible à la casse</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/cube.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dblink.html" title="F.12. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL">F.12. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.11\. cube \-\- un type de données cube multidimensionnel { id="CUBE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="cube.html#CUBE-SYNTAX">F.11.1. Syntaxe</a></span></dt><dt><span class="sect2"><a href="cube.html#CUBE-PRECISION">F.11.2. Précision</a></span></dt><dt><span class="sect2"><a href="cube.html#CUBE-USAGE">F.11.3. Utilisation</a></span></dt><dt><span class="sect2"><a href="cube.html#CUBE-DEFAULTS">F.11.4. Par défaut</a></span></dt><dt><span class="sect2"><a href="cube.html#CUBE-NOTES">F.11.5. Notes</a></span></dt><dt><span class="sect2"><a href="cube.html#CUBE-CREDITS">F.11.6. Crédits</a></span></dt></dl></div><a id="id-1.11.7.22.2" class="indexterm"></a><p>
  Ce module code le type de données <code class="type">cube</code> pour
  représenter des cubes à plusieurs dimensions.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.11\.1\. Syntaxe { id="CUBE-SYNTAX" }

<div class="pgContent"><p>
   <a class="xref" href="cube.html#CUBE-REPR-TABLE" title="Tableau F.2. Représentations externes d'un cube">Tableau F.2</a> affiche les représentations externes
   valides pour le type <code class="type">cube</code>. <em class="replaceable"><code>x</code></em>,
   <em class="replaceable"><code>y</code></em>, etc. dénotent des nombres flottants.
  </p><div class="table" id="CUBE-REPR-TABLE"><p class="title"><strong>Tableau F.2. Représentations externes d'un cube</strong></p><div class="table-contents"><table class="table" summary="Représentations externes d'un cube" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Syntaxe externe</th><th>Signification</th></tr></thead><tbody><tr><td><code class="literal"><em class="replaceable"><code>x</code></em></code></td><td>point uni-dimensionnel (ou intervalle unidimensionnel de longueur
       nulle)
      </td></tr><tr><td><code class="literal">(<em class="replaceable"><code>x</code></em>)</code></td><td>Identique à ci-dessus</td></tr><tr><td><code class="literal"><em class="replaceable"><code>x1</code></em>,<em class="replaceable"><code>x2</code></em>,...,<em class="replaceable"><code>xn</code></em></code></td><td>Un point dans un espace à n dimensions, représenté en interne
       comme un cube de volume nul
      </td></tr><tr><td><code class="literal">(<em class="replaceable"><code>x1</code></em>,<em class="replaceable"><code>x2</code></em>,...,<em class="replaceable"><code>xn</code></em>)</code></td><td>Identique à ci-dessus</td></tr><tr><td><code class="literal">(<em class="replaceable"><code>x</code></em>),(<em class="replaceable"><code>y</code></em>)</code></td><td>Intervalle uni-dimensionnel débutant à
       <em class="replaceable"><code>x</code></em> et finissant à
       <em class="replaceable"><code>y</code></em> ou vice-versa ; l'ordre n'importe pas
      </td></tr><tr><td><code class="literal">[(<em class="replaceable"><code>x</code></em>),(<em class="replaceable"><code>y</code></em>)]</code></td><td>Identique à ci-dessus</td></tr><tr><td><code class="literal">(<em class="replaceable"><code>x1</code></em>,...,<em class="replaceable"><code>xn</code></em>),(<em class="replaceable"><code>y1</code></em>,...,<em class="replaceable"><code>yn</code></em>)</code></td><td>Cube à n dimensions représenté par paires de coins diagonalement opposés
      </td></tr><tr><td><code class="literal">[(<em class="replaceable"><code>x1</code></em>,...,<em class="replaceable"><code>xn</code></em>),(<em class="replaceable"><code>y1</code></em>,...,<em class="replaceable"><code>yn</code></em>)]</code></td><td>Identique à ci-dessus</td></tr></tbody></table></div></div><br class="table-break" /><p>
   L'ordre de saisie des coins opposés d'un cube n'a aucune importance. Les
   fonctions <code class="type">cube</code> s'occupent de la bascule nécessaire à
   l'obtention d'une représentation uniforme <span class="quote">« <span class="quote">bas gauche, haut
    droit</span> »</span>. Quand les coins coincident, le type <code class="type">cube</code>
   enregistre un coin ainsi que le drapeau <span class="quote">« <span class="quote">is point</span> »</span> pour éviter
   de perdre de l'espace.
  </p><p>
   Les espaces sont ignorées,
   <code class="literal">[(<em class="replaceable"><code>x</code></em>),(<em class="replaceable"><code>y</code></em>)]</code>
   est donc identique à
   <code class="literal">[ ( <em class="replaceable"><code>x</code></em> ), ( <em class="replaceable"><code>y</code></em> ) ]</code>.
  </p></div>

### F\.11\.2\. Précision { id="CUBE-PRECISION" }

<div class="pgContent"><p>
   Les valeurs sont enregistrées en interne sous la forme de nombres en
   virgule flottante. Cela signifie que les nombres avec plus de 16 chiffres
   significatifs sont tronqués.
  </p></div>

### F\.11\.3\. Utilisation { id="CUBE-USAGE" }

<div class="pgContent"><p>
   <a class="xref" href="cube.html#CUBE-OPERATORS-TABLE" title="Tableau F.3. Opérateurs pour cube">Tableau F.3</a> affiche les opérateurs spécialisés
   fournis par le type <code class="type">cube</code>.
  </p><div class="table" id="CUBE-OPERATORS-TABLE"><p class="title"><strong>Tableau F.3. Opérateurs pour cube</strong></p><div class="table-contents"><table class="table" summary="Opérateurs pour cube" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">&amp;&amp;</code> <code class="type">cube</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que les cubes se superposent ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">@&gt;</code> <code class="type">cube</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier cube contient le second ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">&lt;@</code> <code class="type">cube</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier cube est contenu dans le second ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">-&gt;</code> <code class="type">integer</code>
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Extrait les <em class="parameter"><code>n</code></em>-ième coordonnées du cube
        (à partir de 1)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">~&gt;</code> <code class="type">integer</code>
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Extrait les <em class="parameter"><code>n</code></em>-ième coordonnées du cube,
        en comptant ainsi :  <em class="parameter"><code>n</code></em> = 2
        * <em class="parameter"><code>k</code></em> - 1 indique la limite inférieure de la
        <em class="parameter"><code>k</code></em>-ième dimension, <em class="parameter"><code>n</code></em> = 2
        * <em class="parameter"><code>k</code></em> indique la limite supérieure de la
        <em class="parameter"><code>k</code></em>-ième dimension. Un paramètre négatif
        <em class="parameter"><code>n</code></em> désigne la valeur inverse de la coordonnée
        positive correspondante. Cet opérateur est conçu pour le support
        KNN-GiST.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">&lt;-&gt;</code> <code class="type">cube</code>
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Calcule la distance Euclidienne entre deux cubes.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">&lt;#&gt;</code> <code class="type">cube</code>
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Calcule la distance taxicab (métrique L-1) entre deux cubes.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">cube</code> <code class="literal">&lt;=&gt;</code> <code class="type">cube</code>
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Calcule la distance Chebyshev (métrique L-inf) entre deux cubes.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   En plus des opérateurs ci-dessus, les opérateurs de comparaison usuels
   indiqués dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> sont disponibles
   pour le type <code class="type">cube</code>. Ces opérateurs comparent tout d'abord les
   premiers coordonnées et, si ces derniers sont égaux, comparent les
   deuxièmes coordonnées. Ils existent principalement pour supporter la classe
   d'opérateur d'index b-tree pour <code class="type">cube</code>, qui peut seulement être
   utile par exemple si vous souhaitez une contrainte UNIQUE sur une colonne
   <code class="type">cube</code>.
   Autrement, l'ordonnancement n'a pas d'usage concret.
  </p><p>
   Le module <code class="filename">cube</code> fournit aussi une classe d'opérateurs
   pour index GiST pour les valeurs <code class="type">cube</code>. Un index GiST peut être
   utilisé sur le type <code class="type">cube</code> pour chercher des valeurs en
   utilisant les opérateurs <code class="literal">=</code>,
   <code class="literal">&amp;&amp;</code>, <code class="literal">@&gt;</code> et
   <code class="literal">&lt;@</code> dans les clauses <code class="literal">WHERE</code>.
  </p><p>
   De plus, un index GiST <code class="type">cube</code> peut être utilisé pour trouver
   les plus proches voisins en utilisant les opérateurs de métriques
   <code class="literal">&lt;-&gt;</code>, <code class="literal">&lt;#&gt;</code> et
   <code class="literal">&lt;=&gt;</code> dans les clauses <code class="literal">ORDER BY</code>.
   Par exemple, le plus proche voisin du point 3-D (0.5, 0.5, 0.5) peut
   être trouvé de façon efficace avec :
   </p></div>

```sql
SELECT c FROM test ORDER BY c <-> cube(array[0.5,0.5,0.5]) LIMIT 1;
   
```

<div class="pgContent"><p>
  </p><p>
   L'opérateur <code class="literal">~&gt;</code> peut aussi être utilisé de cette façon
   pour récupérer efficacement les premières valeurs triées par une coordonnée
   sélectionnée. Par exemple, pour obtenir les quelques premiers cubes triés
   par la première coordonnée (coin bas gauche) ascendante, il est possible
   d'utiliser la requête suivante :
   </p></div>

```sql
SELECT c FROM test ORDER BY c ~> 1 LIMIT 5;
   
```

<div class="pgContent"><p>
   Et pour obtenir des cubes 2-D triés par la première coordonnée du coin
   haut droit descendant :
   </p></div>

```sql
SELECT c FROM test ORDER BY c ~> 3 DESC LIMIT 5;
   
```

<div class="pgContent"><p>
  </p><p>
   <a class="xref" href="cube.html#CUBE-FUNCTIONS-TABLE" title="Tableau F.4. Fonctions cube">Tableau F.4</a> indique les fonctions disponibles.
  </p><div class="table" id="CUBE-FUNCTIONS-TABLE"><p class="title"><strong>Tableau F.4. Fonctions cube</strong></p><div class="table-contents"><table class="table" summary="Fonctions cube" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube</code> ( <code class="type">float8</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un cube uni-dimensionnel de coordonnées identiques.
       </p>
       <p>
        <code class="literal">cube(1)</code>
        → <code class="returnvalue">(1)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube</code> ( <code class="type">float8</code>, <code class="type">float8</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un cube uni-dimensionnel.
       </p>
       <p>
        <code class="literal">cube(1, 2)</code>
        → <code class="returnvalue">(1),(2)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube</code> ( <code class="type">float8[]</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un cube de volume nul en utilisant les coordonnées
        définies par le tableau.
       </p>
       <p>
        <code class="literal">cube(ARRAY[1,2,3])</code>
        → <code class="returnvalue">(1, 2, 3)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube</code> ( <code class="type">float8[]</code>, <code class="type">float8[]</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un cube avec les coordonnées haut droit et
        bas gauche définies par deux tableaux de flottants, obligatoirement
        de même taille.
       </p>
       <p>
        <code class="literal">cube(ARRAY[1,2], ARRAY[3,4])</code>
        → <code class="returnvalue">(1, 2),(3, 4)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube</code> ( <code class="type">cube</code>, <code class="type">float8</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un nouveau cube en ajoutant une dimension à un cube
        existant, avec les mêmes valeurs pour les deux points finaux de la
        nouvelle coordonnée. Ceci est utile pour construire des cubes pièce par
        pièce à partir de valeurs calculées.
       </p>
       <p>
        <code class="literal">cube('(1,2),(3,4)'::cube, 5)</code>
        → <code class="returnvalue">(1, 2, 5),(3, 4, 5)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube</code> ( <code class="type">cube</code>, <code class="type">float8</code>, <code class="type">float8</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un nouveau cube en ajoutant une dimension à un cube existant.
        Ceci est utile pour construire des cubes pièce par pièce à partir de
        valeurs calculées.
       </p>
       <p>
        <code class="literal">cube('(1,2),(3,4)'::cube, 5, 6)</code>
        → <code class="returnvalue">(1, 2, 5),(3, 4, 6)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_dim</code> ( <code class="type">cube</code> )
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Renvoie le nombre de dimensions du cube.
       </p>
       <p>
        <code class="literal">cube_dim('(1,2),(3,4)')</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_ll_coord</code> ( <code class="type">cube</code>, <code class="type">integer</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la <em class="replaceable"><code>n</code></em>-ième valeur de coordonnée pour
        le coin bas gauche du cube.
       </p>
       <p>
        <code class="literal">cube_ll_coord('(1,2),(3,4)', 2)</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_ur_coord</code> ( <code class="type">cube</code>, <code class="type">integer</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la <em class="replaceable"><code>n</code></em>-ième valeur de coordonnée pour
        le coin haut droite du cube.
       </p>
       <p>
        <code class="literal">cube_ur_coord('(1,2),(3,4)', 2)</code>
        → <code class="returnvalue">4</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_is_point</code> ( <code class="type">cube</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Renvoie true si le cube est un point, autrement dit si
        les deux coins de définition sont identiques.
       </p>
       <p>
        <code class="literal">cube_is_point(cube(1,1))</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_distance</code> ( <code class="type">cube</code>, <code class="type">cube</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la distance entre deux cubes. Si les deux cubes sont des
        points, il s'agit de la fonction de distance habituelle.
       </p>
       <p>
        <code class="literal">cube_distance('(1,2)', '(3,4)')</code>
        → <code class="returnvalue">2.8284271247461903</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_subset</code> ( <code class="type">cube</code>, <code class="type">integer[]</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Crée un nouveau cube à partir d'un cube existant, en utilisant
        une liste d'index de dimension à partir d'un tableau. Peut être utilisé
        pour extraire les points finaux d'une seule dimension ou pour supprimer
        les dimensions, ou pour les réordonner comme souhaité.
       </p>
       <p>
        <code class="literal">cube_subset(cube('(1,3,5),(6,7,8)'), ARRAY[2])</code>
        → <code class="returnvalue">(3),(7)</code>
       </p>
       <p>
        <code class="literal">cube_subset(cube('(1,3,5),(6,7,8)'), ARRAY[3,2,1,1])</code>
        → <code class="returnvalue">(5, 3, 1, 1),(8, 7, 6, 6)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_union</code> ( <code class="type">cube</code>, <code class="type">cube</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Produit l'union de deux cubes.
       </p>
       <p>
        <code class="literal">cube_union('(1,2)', '(3,4)')</code>
        → <code class="returnvalue">(1, 2),(3, 4)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_inter</code> ( <code class="type">cube</code>, <code class="type">cube</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Produit l'intersection de deux cubes.
       </p>
       <p>
        <code class="literal">cube_inter('(1,2)', '(3,4)')</code>
        → <code class="returnvalue">(3, 4),(1, 2)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">cube_enlarge</code> ( <em class="parameter"><code>c</code></em> <code class="type">cube</code>, <em class="parameter"><code>r</code></em> <code class="type">double</code>, <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Augmente la taille du cube suivant le radius
        <em class="replaceable"><code>r</code></em> spécifié sur au moins
        <em class="replaceable"><code>n</code></em> dimensions. Si le radius est négatif, le
        cube est réduit. Toutes les dimensions définies sont modifiées par le
        radius <em class="replaceable"><code>r</code></em>. Les coordonnées bas-gauche sont
        réduites de <em class="replaceable"><code>r</code></em> et les coordonnées haut-droite
        sont augmentées de <em class="replaceable"><code>r</code></em>. Si une coordonnée bas-
        gauche est augmentée suffisamment pour être plus importante que la
        coordonnée haute-droite (ceci peut seulement survenir quand
        <em class="replaceable"><code>r</code></em> &lt; 0), alors les deux coordonnées sont
        configurées avec leur moyenne. Si <em class="replaceable"><code>n</code></em> est
        supérieur au nombre de dimensions définies et que le cube est grossi
        (<em class="replaceable"><code>r</code></em> &gt; 0), alors les dimensions
        supplémentaires sont ajoutées pour tout
        <em class="replaceable"><code>n</code></em> ; 0 est utilisé comme valeur initiale
        pour les coordonnées supplémentaires. Cette fonction est utile pour
        créer les <span class="quote">« <span class="quote">bounding boxes</span> »</span> autour d'un point permettant de
        chercher les points les plus proches.
       </p>
       <p>
        <code class="literal">cube_enlarge('(1,2),(3,4)', 0.5, 3)</code>
        → <code class="returnvalue">(0.5, 1.5, -0.5),(3.5, 4.5, 0.5)</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.11\.4\. Par défaut { id="CUBE-DEFAULTS" }

<div class="pgContent"><p>
   Cette union :
  </p></div>

```sql
select cube_union('(0,5,2),(2,3,1)', '0');
cube_union
-------------------
(0, 0, 0),(2, 5, 2)
(1 row)
  
```

<div class="pgContent"><p>
   n'est pas en contradiction avec le bon sens. Pas plus que l'intersection :
  </p></div>

```sql
select cube_inter('(0,-1),(1,1)', '(-2),(2)');
cube_inter
-------------
(0, 0),(1, 0)
(1 row)
  
```

<div class="pgContent"><p>
   Dans toutes les opérations binaires sur des boîtes de tailles différentes,
   la plus petite est une projection cartésienne,
   c'est-à-dire qu'il y a des zéros à la place des coordonnées omises dans la représentation
   sous forme de chaîne. Les exemples ci-dessus sont équivalents à :
  </p><pre class="programlisting">
cube_union('(0,5,2),(2,3,1)','(0,0,0),(0,0,0)');
cube_inter('(0,-1),(1,1)','(-2,0),(2,0)');
  </pre><p>
   Le prédicat de contenance suivant utilise la syntaxe en points alors qu'en
   fait, le second argument est représenté en interne par une boîte. Cette
   syntaxe rend inutile la définition du type point et des fonctions
   pour les prédicats (boîte,point).
  </p></div>

```sql
select cube_contains('(0,0),(1,1)', '0.5,0.5');
cube_contains
--------------
t
(1 row)
  
```

### F\.11\.5\. Notes { id="CUBE-NOTES" }

<div class="pgContent"><p>
   Pour des exemples d'utilisation, voir les tests de régression
   <code class="filename">sql/cube.sql</code>.
  </p><p>
   Pour éviter toute mauvaise utilisation, le nombre de dimensions des cubes
   est limité à 100. Cela se configure dans <code class="filename">cubedata.h</code>.
  </p></div>

### F\.11\.6\. Crédits { id="CUBE-CREDITS" }

<div class="pgContent"><p>
   Auteur d'origine : Gene Selkov, Jr. <code class="email">&lt;<a class="email" href="mailto:selkovjr@mcs.anl.gov">selkovjr@mcs.anl.gov</a>&gt;</code>,
   Mathematics and Computer Science Division, Argonne National Laboratory.
  </p><p>
   Mes remerciements vont tout particulièrement au professeur Joe Hellerstein
   (<a class="ulink" href="https://dsf.berkeley.edu/jmh/" target="_top">https://dsf.berkeley.edu/jmh/</a>) qui a su extraire
   l'idée centrale de GiST (<a class="ulink" href="http://gist.cs.berkeley.edu/" target="_top">http://gist.cs.berkeley.edu/</a>), et à son étudiant précédant,
   Andy Dong pour son
   exemple rédigé dans Illustra. Mes remerciements vont également aux
   développeurs de PostgreSQL qui m'ont permis de créer mon propre monde
   et de pouvoir y vivre sans être dérangé. Toute ma gratitude aussi à
   Argonne Lab et au département américain de l'énergie pour les années de
   support dans mes recherches sur les bases de données.
  </p><p>
   Des modifications mineures ont été effectuées sur ce module par Bruno Wolff
   III <code class="email">&lt;<a class="email" href="mailto:bruno@wolff.to">bruno@wolff.to</a>&gt;</code> en août/septembre 2002. Elles incluent
   la modification de la précision (de simple à double) et l'ajout de
   quelques nouvelles fonctions.
  </p><p>
   Des mises à jour supplémentaires ont été réalisées par Joshua Reich
   <code class="email">&lt;<a class="email" href="mailto:josh@root.net">josh@root.net</a>&gt;</code> en juillet 2006. Elles concernent
   l'ajout de <code class="literal">cube(float8[], float8[])</code> et le nettoyage du code pour
   utiliser le protocole d'appel V1 à la place de la forme V0 maintenant
   obsolète.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="citext.html" title="F.10. citext  --  un type chaîne de caractères insensible à la casse"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.10. citext  --  un type chaîne de caractères insensible à la casse</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/cube.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dblink.html" title="F.12. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL">F.12. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/cube.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/cube.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
