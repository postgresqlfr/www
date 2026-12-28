---
title: "9.11. Fonctions et opérateurs de géométrie"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs de géométrie</span><div class="supported-versions">Supported Versions: <a href="../18/functions-geometry.html">18</a> / <a href="../17/functions-geometry.html">17</a> / <a href="../16/functions-geometry.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-enum.html" title="9.10. Fonctions de support d&#x27;enum"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.10. Fonctions de support d&#x27;enum</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-geometry.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-net.html" title="9.12. Fonctions et opérateurs pour les adresses réseau">9.12. Fonctions et opérateurs pour les adresses réseau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.11\. Fonctions et opérateurs de géométrie { id="FUNCTIONS-GEOMETRY" }

<div class="pgContent"><p>
  Les types géométriques <code class="type">point</code>, <code class="type">box</code>,
  <code class="type">lseg</code>, <code class="type">line</code>, <code class="type">path</code>,
  <code class="type">polygon</code> et <code class="type">circle</code> ont un large ensemble des
  fonctions et opérateurs de support natifs, affichés dans <a class="xref" href="functions-geometry.html#FUNCTIONS-GEOMETRY-OP-TABLE" title="Tableau 9.36. Opérateurs géométriques">Tableau 9.36</a>, <a class="xref" href="functions-geometry.html#FUNCTIONS-GEOMETRY-FUNC-TABLE" title="Tableau 9.37. Fonctions géométriques">Tableau 9.37</a> et <a class="xref" href="functions-geometry.html#FUNCTIONS-GEOMETRY-CONV-TABLE" title="Tableau 9.38. Fonctions de conversion de type géométrique">Tableau 9.38</a>.
 </p><div class="table" id="FUNCTIONS-GEOMETRY-OP-TABLE"><p class="title"><strong>Tableau 9.36. Opérateurs géométriques</strong></p><div class="table-contents"><table class="table" summary="Opérateurs géométriques" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Opérateur
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">+</code> <code class="type">point</code>
       → <code class="returnvalue"><em class="replaceable"><code>geometric_type</code></em></code>
      </p>
      <p>
       Ajoute les coordonnées du deuxième <code class="type">point</code> à celles du
       premier argument, réalisant ainsi la translation. Disponible pour les
       types <code class="type">point</code>, <code class="type">box</code>, <code class="type">path</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(1,1),(0,0)' + point '(2,0)'</code>
       → <code class="returnvalue">(3,1),(2,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">path</code> <code class="literal">+</code> <code class="type">path</code>
       → <code class="returnvalue">path</code>
      </p>
      <p>
       Concatène deux chemins ouverts (renvoie NULL si un des chemins est fermé).
      </p>
      <p>
       <code class="literal">path '[(0,0),(1,1)]' + path '[(2,2),(3,3),(4,4)]'</code>
       → <code class="returnvalue">[(0,0),(1,1),(2,2),(3,3),(4,4)]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">-</code> <code class="type">point</code>
       → <code class="returnvalue"><em class="replaceable"><code>geometric_type</code></em></code>
      </p>
      <p>
       Soustrait les coordonnées du deuxième <code class="type">point</code> de celle de
       chaque point du premier argument, réalisant ainsi la translation.
       Disponible pour les types <code class="type">point</code>, <code class="type">box</code>,
       <code class="type">path</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(1,1),(0,0)' - point '(2,0)'</code>
       → <code class="returnvalue">(-1,1),(-2,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">*</code> <code class="type">point</code>
       → <code class="returnvalue"><em class="replaceable"><code>geometric_type</code></em></code>
      </p>
      <p>
       Multiplie chaque point du premier argument avec le second
       <code class="type">point</code> (traitant un point comme étant un nombre complexe
       représenté par une partie réelle et une partie imaginaire, et
       réalisant ainsi une multiplication standard complexe). Si on
       interprète le deuxième <code class="type">point</code> comme un vecteur, ceci est
       équivalent à mettre à l'échelle la taille et la distance de l'objet de
       l'origine par la longueur de la vecteur, et en faisant une rotation en
       sens inverse de l'horloge autour de l'origine par l'angle du vecteur
       sur l'axe <em class="replaceable"><code>x</code></em>. Disponible pour les types
       <code class="type">point</code>, <code class="type">box</code>,<a href="#ftn.FUNCTIONS-GEOMETRY-ROTATION-FN" class="footnote"><sup class="footnote" id="FUNCTIONS-GEOMETRY-ROTATION-FN">[a]</sup></a>
       <code class="type">path</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">path '((0,0),(1,0),(1,1))' * point '(3.0,0)'</code>
       → <code class="returnvalue">((0,0),(3,0),(3,3))</code>
      </p>
      <p>
       <code class="literal">path '((0,0),(1,0),(1,1))' * point(cosd(45), sind(45))</code>
       → <code class="returnvalue">((0,0),​(0.7071067811865475,0.7071067811865475),​(0,1.414213562373095))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">/</code> <code class="type">point</code>
       → <code class="returnvalue"><em class="replaceable"><code>geometric_type</code></em></code>
      </p>
      <p>
       Divise chaque point du premier argument par le deuxième
       <code class="type">point</code> (traitant un point comme étant un nombre complexe
       représenté par les parties réelle et imaginaire, et réalisant la
       division complexe standard). Si on interprète le deuxième
       <code class="type">point</code> comme un vecteur, ceci est équivalent à mettre à
       l'échelle la taille et la distance de l'objet à partir de l'origine
       sur la longueur du vecteur et en faisant une rotation en sens inverse
       de l'horloge autour de l'origine par l'angle du vecteur sur l'axe
       <em class="replaceable"><code>x</code></em>. Disponible pour les types
       <code class="type">point</code>, <code class="type">box</code>,<a href="functions-geometry.html#ftn.FUNCTIONS-GEOMETRY-ROTATION-FN" class="footnoteref"><sup class="footnoteref">[a]</sup></a> <code class="type">path</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">path '((0,0),(1,0),(1,1))' / point '(2.0,0)'</code>
       → <code class="returnvalue">((0,0),(0.5,0),(0.5,0.5))</code>
      </p>
      <p>
       <code class="literal">path '((0,0),(1,0),(1,1))' / point(cosd(45), sind(45))</code>
       → <code class="returnvalue">((0,0),​(0.7071067811865476,-0.7071067811865476),​(1.4142135623730951,0))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">@-@</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule la longueur totale.
       Disponible pour les types <code class="type">lseg</code>, <code class="type">path</code>.
      </p>
      <p>
       <code class="literal">@-@ path '[(0,0),(1,0),(1,1)]'</code>
       → <code class="returnvalue">2</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">@@</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le point central.
       Disponible pour les types <code class="type">box</code>, <code class="type">lseg</code>, <code class="type">path</code>,
       <code class="type">polygon</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">@@ box '(2,2),(0,0)'</code>
       → <code class="returnvalue">(1,1)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">#</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de points.
       Disponible pour les types <code class="type">path</code>, <code class="type">polygon</code>.
      </p>
      <p>
       <code class="literal"># path '((1,0),(0,1),(-1,0))'</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">#</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le point d'intersection, ou NULL s'il n'y en a pas.
       Disponible pour les types <code class="type">lseg</code>, <code class="type">line</code>.
      </p>
      <p>
       <code class="literal">lseg '[(0,0),(1,1)]' # lseg '[(1,0),(0,1)]'</code>
       → <code class="returnvalue">(0.5,0.5)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">box</code> <code class="literal">#</code> <code class="type">box</code>
       → <code class="returnvalue">box</code>
      </p>
      <p>
       Calcule l'intersection de deux boîtes, ou NULL s'il n'y en a pas.
      </p>
      <p>
       <code class="literal">box '(2,2),(-1,-1)' # box '(1,1),(-2,-2)'</code>
       → <code class="returnvalue">(1,1),(-1,-1)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">##</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le point le plus proche du premier objet à partir du deuxième
       objet. Disponible pour ces paires de types :
       (<code class="type">point</code>, <code class="type">box</code>),
       (<code class="type">point</code>, <code class="type">lseg</code>),
       (<code class="type">point</code>, <code class="type">line</code>),
       (<code class="type">lseg</code>, <code class="type">box</code>),
       (<code class="type">lseg</code>, <code class="type">lseg</code>),
       (<code class="type">line</code>, <code class="type">lseg</code>).
      </p>
      <p>
       <code class="literal">point '(0,0)' ## lseg '[(2,0),(0,2)]'</code>
       → <code class="returnvalue">(1,1)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&lt;-&gt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule la distance entre les objets. Disponible pour les sept types
       géométriques, pour toutes les combinaisons du
       <code class="type">point</code> avec un autre type géométrique, et pour ces paires
       supplémentaires de types : (<code class="type">box</code>, <code class="type">lseg</code>),
       (<code class="type">lseg</code>, <code class="type">line</code>), (<code class="type">polygon</code>,
       <code class="type">circle</code>) (et les cas de commutation).
      </p>
      <p>
       <code class="literal">circle '&lt;(0,0),1&gt;' &lt;-&gt; circle '&lt;(5,0),1&gt;'</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">@&gt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet contient le second ?
       Disponible pour ces paires de types :
       (<code class="literal">box</code>, <code class="literal">point</code>),
       (<code class="literal">box</code>, <code class="literal">box</code>),
       (<code class="literal">path</code>, <code class="literal">point</code>),
       (<code class="literal">polygon</code>, <code class="literal">point</code>),
       (<code class="literal">polygon</code>, <code class="literal">polygon</code>),
       (<code class="literal">circle</code>, <code class="literal">point</code>),
       (<code class="literal">circle</code>, <code class="literal">circle</code>).
      </p>
      <p>
       <code class="literal">circle '&lt;(0,0),2&gt;' @&gt; point '(1,1)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&lt;@</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet est contenu dans le second ?
       Disponibles pour ces paires de types :
       (<code class="literal">point</code>, <code class="literal">box</code>),
       (<code class="literal">point</code>, <code class="literal">lseg</code>),
       (<code class="literal">point</code>, <code class="literal">line</code>),
       (<code class="literal">point</code>, <code class="literal">path</code>),
       (<code class="literal">point</code>, <code class="literal">polygon</code>),
       (<code class="literal">point</code>, <code class="literal">circle</code>),
       (<code class="literal">box</code>, <code class="literal">box</code>),
       (<code class="literal">lseg</code>, <code class="literal">box</code>),
       (<code class="literal">lseg</code>, <code class="literal">line</code>),
       (<code class="literal">polygon</code>, <code class="literal">polygon</code>),
       (<code class="literal">circle</code>, <code class="literal">circle</code>).
      </p>
      <p>
       <code class="literal">point '(1,1)' &lt;@ circle '&lt;(0,0),2&gt;'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&amp;&amp;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que ces objets se surchargent ? (Un point en commun rend ceci vrai.)
       Disponible pour <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(1,1),(0,0)' &amp;&amp; box '(2,2),(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&lt;&lt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet est strictement à gauche du second ?
       Disponible pour <code class="type">point</code>, <code class="type">box</code>,
       <code class="type">polygon</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">circle '&lt;(0,0),1&gt;' &lt;&lt; circle '&lt;(5,0),1&gt;'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&gt;&gt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet est strictement à droite du second ?
       Disponible pour <code class="type">point</code>, <code class="type">box</code>,
       <code class="type">polygon</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">circle '&lt;(5,0),1&gt;' &gt;&gt; circle '&lt;(0,0),1&gt;'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&amp;&lt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet ne s'étend pas à droite du second ?
       Disponible pour <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(1,1),(0,0)' &amp;&lt; box '(2,2),(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&amp;&gt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet ne s'étend pas à gauche du second ?
       Disponible pour <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(3,3),(0,0)' &amp;&gt; box '(2,2),(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&lt;&lt;|</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet se trouve strictement en dessous du second ?
       Disponible pour <code class="type">point</code>, <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(3,3),(0,0)' &lt;&lt;| box '(5,5),(3,4)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">|&gt;&gt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet se trouve strictement au-dessus du second ?
       Disponible pour <code class="type">point</code>, <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(5,5),(3,4)' |&gt;&gt; box '(3,3),(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">&amp;&lt;|</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet ne s'étend pas au-dessus du second ?
       Disponible pour <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(1,1),(0,0)' &amp;&lt;| box '(2,2),(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">|&amp;&gt;</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet ne s'étend pas en dessous du second ?
       Disponible pour <code class="type">box</code>, <code class="type">polygon</code>,
       <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">box '(3,3),(0,0)' |&amp;&gt; box '(2,2),(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">box</code> <code class="literal">&lt;^</code> <code class="type">box</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet est en-dessous du second (les coins peuvent
       se toucher) ?
      </p>
      <p>
       <code class="literal">box '((1,1),(0,0))' &lt;^ box '((2,2),(1,1))'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">box</code> <code class="literal">&gt;^</code> <code class="type">box</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le premier objet se trouve au dessus du second (les coins
       peuvent se toucher) ?
      </p>
      <p>
       <code class="literal">box '((2,2),(1,1))' &gt;^ box '((1,1),(0,0))'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">?#</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que ces objets s'intersectent ?
       Disponible pour ces paires de types :
       (<code class="type">box</code>, <code class="type">box</code>),
       (<code class="type">lseg</code>, <code class="type">box</code>),
       (<code class="type">lseg</code>, <code class="type">lseg</code>),
       (<code class="type">lseg</code>, <code class="type">line</code>),
       (<code class="type">line</code>, <code class="type">box</code>),
       (<code class="type">line</code>, <code class="type">line</code>),
       (<code class="type">path</code>, <code class="type">path</code>).
      </p>
      <p>
       <code class="literal">lseg '[(-1,0),(1,0)]' ?# box '(2,2),(-2,-2)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">?-</code> <code class="type">line</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p class="func_signature">
       <code class="literal">?-</code> <code class="type">lseg</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       La lign est-elle horizontale ?
      </p>
      <p>
       <code class="literal">?- lseg '[(-1,0),(1,0)]'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">point</code> <code class="literal">?-</code> <code class="type">point</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Les points sont-ils alignés horizontalement (autrement dit, même coordonnée y) ?
      </p>
      <p>
       <code class="literal">point '(1,0)' ?- point '(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">?|</code> <code class="type">line</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p class="func_signature">
       <code class="literal">?|</code> <code class="type">lseg</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       La ligne est-elle verticale ?
      </p>
      <p>
       <code class="literal">?| lseg '[(-1,0),(1,0)]'</code>
       → <code class="returnvalue">f</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">point</code> <code class="literal">?|</code> <code class="type">point</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Les points sont-ils alignés verticalement (autrement dit, même coordonnée x) ?
      </p>
      <p>
       <code class="literal">point '(0,1)' ?| point '(0,0)'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">line</code> <code class="literal">?-|</code> <code class="type">line</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p class="func_signature">
       <code class="type">lseg</code> <code class="literal">?-|</code> <code class="type">lseg</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Les lignes sont-elles perpendiculaires ?
      </p>
      <p>
       <code class="literal">lseg '[(0,0),(0,1)]' ?-| lseg '[(0,0),(1,0)]'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">line</code> <code class="literal">?||</code> <code class="type">line</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p class="func_signature">
       <code class="type">lseg</code> <code class="literal">?||</code> <code class="type">lseg</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Les lignes sont-elles parallèles ?
      </p>
      <p>
       <code class="literal">lseg '[(-1,0),(1,0)]' ?|| lseg '[(-1,2),(1,2)]'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <em class="replaceable"><code>geometric_type</code></em> <code class="literal">~=</code> <em class="replaceable"><code>geometric_type</code></em>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Ces objets sont-ils les mêmes ?
       Disponible pour <code class="type">point</code>, <code class="type">box</code>,
       <code class="type">polygon</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">polygon '((0,0),(1,1))' ~= polygon '((1,1),(0,0))'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr></tbody><tbody class="footnotes"><tr><td colspan="1"><div id="ftn.FUNCTIONS-GEOMETRY-ROTATION-FN" class="footnote"><p><a href="#FUNCTIONS-GEOMETRY-ROTATION-FN" class="para"><sup class="para">[a] </sup></a>Faire une
         <span class="quote">« <span class="quote">Rotation</span> »</span> d'une boîte avec ces opérateurs déplace
         seulement ses coins : la boîte est toujours considérée avoir des
         côtés parallèles sur les axes. De ce fait, la taille de la boîte n'est
         pas préservée, bien qu'une vraie rotation le ferait.</p></div></td></tr></tbody></table></div></div><br class="table-break" /><div class="caution"><h3 class="title">Attention</h3><p>
   Notez que l'opérateur <span class="quote">« <span class="quote">same as</span> »</span>, <code class="literal">~=</code>,
   représente la notion habituelle d'égalité pour les types
   <code class="type">point</code>, <code class="type">box</code>, <code class="type">polygon</code> et
   <code class="type">circle</code>. Certains types géométriques ont aussi un opérateur
   <code class="literal">=</code> mais <code class="literal">=</code> compare seulement des
   <span class="emphasis"><em>aires</em></span> égales. Les autres opérateurs de comparaison
   scalaires (<code class="literal">&lt;=</code> et ainsi de suite), si disponibles
   pour ces types, comparent aussi des aires.
  </p></div><div class="note"><h3 class="title">Note</h3><p>
   Avant <span class="productname">PostgreSQL</span> 14, les opérateurs
   de comparaison au-dessus / en dessous <code class="type">point</code>
   <code class="literal">&lt;&lt;|</code> <code class="type">point</code> et <code class="type">point</code>
   <code class="literal">|&gt;&gt;</code> <code class="type">point</code> étaient respectivement
   appelés <code class="literal">&lt;^</code> et <code class="literal">&gt;^</code>. Ces
   noms sont toujours disponibles, mais sont dépréciés et seront éventuellement
   supprimés.
  </p></div><div class="table" id="FUNCTIONS-GEOMETRY-FUNC-TABLE"><p class="title"><strong>Tableau 9.37. Fonctions géométriques</strong></p><div class="table-contents"><table class="table" summary="Fonctions géométriques" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">area</code> ( <em class="replaceable"><code>geometric_type</code></em> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule l'aire.
       Disponible pour <code class="type">box</code>, <code class="type">path</code>, <code class="type">circle</code>.
       Une entrée <code class="type">path</code> doit être terminée, sinon NULL est
       renvoyé. De plus, si <code class="type">path</code> s'intersecte lui-même, le
       résultat pourrait ne pas avoir de signification.
      </p>
      <p>
       <code class="literal">area(box '(2,2),(0,0)')</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">center</code> ( <em class="replaceable"><code>geometric_type</code></em> )
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le point central.
       Disponible pour <code class="type">box</code>, <code class="type">lseg</code>,
       <code class="type">polygon</code>, <code class="type">circle</code>.
      </p>
      <p>
       <code class="literal">center(box '(1,2),(0,0)')</code>
       → <code class="returnvalue">(0.5,1)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">diagonal</code> ( <code class="type">box</code> )
       → <code class="returnvalue">lseg</code>
      </p>
      <p>
       Extrait la diagonale de la boîte sous la forme d'un segment de ligne
       (identique à <code class="function">lseg(box)</code>).
      </p>
      <p>
       <code class="literal">diagonal(box '(1,2),(0,0)')</code>
       → <code class="returnvalue">[(1,2),(0,0)]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">diameter</code> ( <code class="type">circle</code> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule le diamètre d'un cercle.
      </p>
      <p>
       <code class="literal">diameter(circle '&lt;(0,0),2&gt;')</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">height</code> ( <code class="type">box</code> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule la taille verticale d'une boîte.
      </p>
      <p>
       <code class="literal">height(box '(1,2),(0,0)')</code>
       → <code class="returnvalue">2</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">isclosed</code> ( <code class="type">path</code> )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Le chemin est-il fermé ?
      </p>
      <p>
       <code class="literal">isclosed(path '((0,0),(1,1),(2,0))')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.7.1.1.1" class="indexterm"></a>
       <code class="function">isopen</code> ( <code class="type">path</code> )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Le chemin est-il ouvert ?
      </p>
      <p>
       <code class="literal">isopen(path '[(0,0),(1,1),(2,0)]')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.8.1.1.1" class="indexterm"></a>
       <code class="function">length</code> ( <em class="replaceable"><code>geometric_type</code></em> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule la longueur totale.
       Disponible pour <code class="type">lseg</code>, <code class="type">path</code>.
      </p>
      <p>
       <code class="literal">length(path '((-1,0),(1,0))')</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">npoints</code> ( <em class="replaceable"><code>geometric_type</code></em> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de points.
       Disponible pour <code class="type">path</code>, <code class="type">polygon</code>.
      </p>
      <p>
       <code class="literal">npoints(path '[(0,0),(1,1),(2,0)]')</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">pclose</code> ( <code class="type">path</code> )
       → <code class="returnvalue">path</code>
      </p>
      <p>
       Convertit le chemin en un chemin fermé.
      </p>
      <p>
       <code class="literal">pclose(path '[(0,0),(1,1),(2,0)]')</code>
       → <code class="returnvalue">((0,0),(1,1),(2,0))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.11.1.1.1" class="indexterm"></a>
       <code class="function">popen</code> ( <code class="type">path</code> )
       → <code class="returnvalue">path</code>
      </p>
      <p>
       Convertit le chemin en un chemin ouvert.
      </p>
      <p>
       <code class="literal">popen(path '((0,0),(1,1),(2,0))')</code>
       → <code class="returnvalue">[(0,0),(1,1),(2,0)]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">radius</code> ( <code class="type">circle</code> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule le rayon du cercle.
      </p>
      <p>
       <code class="literal">radius(circle '&lt;(0,0),2&gt;')</code>
       → <code class="returnvalue">2</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.13.1.1.1" class="indexterm"></a>
       <code class="function">slope</code> ( <code class="type">point</code>, <code class="type">point</code> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule la pente d'une ligne tracée entre les deux points.
      </p>
      <p>
       <code class="literal">slope(point '(0,0)', point '(2,1)')</code>
       → <code class="returnvalue">0.5</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.6.2.2.14.1.1.1" class="indexterm"></a>
       <code class="function">width</code> ( <code class="type">box</code> )
       → <code class="returnvalue">double precision</code>
      </p>
      <p>
       Calcule la taille horizontale d'une boîte.
      </p>
      <p>
       <code class="literal">width(box '(1,2),(0,0)')</code>
       → <code class="returnvalue">1</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="table" id="FUNCTIONS-GEOMETRY-CONV-TABLE"><p class="title"><strong>Tableau 9.38. Fonctions de conversion de type géométrique</strong></p><div class="table-contents"><table class="table" summary="Fonctions de conversion de type géométrique" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">box</code> ( <code class="type">circle</code> )
       → <code class="returnvalue">box</code>
      </p>
      <p>
       Calcule la boîte inscrite dans un cercle.
      </p>
      <p>
       <code class="literal">box(circle '&lt;(0,0),2&gt;')</code>
       → <code class="returnvalue">(1.414213562373095,1.414213562373095),​(-1.414213562373095,-1.414213562373095)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">box</code> ( <code class="type">point</code> )
       → <code class="returnvalue">box</code>
      </p>
      <p>
       Convertit le point en boîte vide.
      </p>
      <p>
       <code class="literal">box(point '(1,0)')</code>
       → <code class="returnvalue">(1,0),(1,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">box</code> ( <code class="type">point</code>, <code class="type">point</code> )
       → <code class="returnvalue">box</code>
      </p>
      <p>
       Convertit deux points (utilisés comme coins) en une boîte.
      </p>
      <p>
       <code class="literal">box(point '(0,1)', point '(1,0)')</code>
       → <code class="returnvalue">(1,1),(0,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">box</code> ( <code class="type">polygon</code> )
       → <code class="returnvalue">box</code>
      </p>
      <p>
       Calcule la boîte englobante d'un polygone.
      </p>
      <p>
       <code class="literal">box(polygon '((0,0),(1,1),(2,0))')</code>
       → <code class="returnvalue">(2,1),(0,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">bound_box</code> ( <code class="type">box</code>, <code class="type">box</code> )
       → <code class="returnvalue">box</code>
      </p>
      <p>
       Calcule la boîte englobante de deux boîtes.
      </p>
      <p>
       <code class="literal">bound_box(box '(1,1),(0,0)', box '(4,4),(3,3)')</code>
       → <code class="returnvalue">(4,4),(0,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">circle</code> ( <code class="type">box</code> )
       → <code class="returnvalue">circle</code>
      </p>
      <p>
       Calcule le plus petit cercle englobant une boîte.
      </p>
      <p>
       <code class="literal">circle(box '(1,1),(0,0)')</code>
       → <code class="returnvalue">&lt;(0.5,0.5),0.7071067811865476&gt;</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">circle</code> ( <code class="type">point</code>, <code class="type">double precision</code> )
       → <code class="returnvalue">circle</code>
      </p>
      <p>
       Calcule le cercle à partir de son centre et de son rayon.
      </p>
      <p>
       <code class="literal">circle(point '(0,0)', 2.0)</code>
       → <code class="returnvalue">&lt;(0,0),2&gt;</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">circle</code> ( <code class="type">polygon</code> )
       → <code class="returnvalue">circle</code>
      </p>
      <p>
       Convertit un poligône en cercle. Le centre du cercle est la moyenne
       des positions des points du polygone, et le rayon est la distance
       moyenne des points du polygone à partir de ce centre.
      </p>
      <p>
       <code class="literal">circle(polygon '((0,0),(1,3),(2,0))')</code>
       → <code class="returnvalue">&lt;(1,1),1.6094757082487299&gt;</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">line</code> ( <code class="type">point</code>, <code class="type">point</code> )
       → <code class="returnvalue">line</code>
      </p>
      <p>
       Convertit deux points en une ligne qui les traverse.
      </p>
      <p>
       <code class="literal">line(point '(-1,0)', point '(1,0)')</code>
       → <code class="returnvalue">{0,-1,0}</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">lseg</code> ( <code class="type">box</code> )
       → <code class="returnvalue">lseg</code>
      </p>
      <p>
       Extrait la diagonale de la boîte en un segment de ligne.
      </p>
      <p>
       <code class="literal">lseg(box '(1,0),(-1,0)')</code>
       → <code class="returnvalue">[(1,0),(-1,0)]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">lseg</code> ( <code class="type">point</code>, <code class="type">point</code> )
       → <code class="returnvalue">lseg</code>
      </p>
      <p>
       Construit le segment de ligne à partir de deux points finaux.
      </p>
      <p>
       <code class="literal">lseg(point '(-1,0)', point '(1,0)')</code>
       → <code class="returnvalue">[(-1,0),(1,0)]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">path</code> ( <code class="type">polygon</code> )
       → <code class="returnvalue">path</code>
      </p>
      <p>
       Convertit un polygone en un chemin fermé avec la même liste de points.
      </p>
      <p>
       <code class="literal">path(polygon '((0,0),(1,1),(2,0))')</code>
       → <code class="returnvalue">((0,0),(1,1),(2,0))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.13.1.1.1" class="indexterm"></a>
       <code class="function">point</code> ( <code class="type">double precision</code>, <code class="type">double precision</code> )
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule un point à partir de ses coordonnées.
      </p>
      <p>
       <code class="literal">point(23.4, -44.5)</code>
       → <code class="returnvalue">(23.4,-44.5)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">point</code> ( <code class="type">box</code> )
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le centre d'une boîte.
      </p>
      <p>
       <code class="literal">point(box '(1,0),(-1,0)')</code>
       → <code class="returnvalue">(0,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">point</code> ( <code class="type">circle</code> )
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le centre d'un cercle.
      </p>
      <p>
       <code class="literal">point(circle '&lt;(0,0),2&gt;')</code>
       → <code class="returnvalue">(0,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">point</code> ( <code class="type">lseg</code> )
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le centre d'un segment de ligne.
      </p>
      <p>
       <code class="literal">point(lseg '[(-1,0),(1,0)]')</code>
       → <code class="returnvalue">(0,0)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">point</code> ( <code class="type">polygon</code> )
       → <code class="returnvalue">point</code>
      </p>
      <p>
       Calcule le centre d'un polygone (la moyenne des positions
       des points du polygone).
      </p>
      <p>
       <code class="literal">point(polygon '((0,0),(1,1),(2,0))')</code>
       → <code class="returnvalue">(1,0.3333333333333333)</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.17.7.2.2.18.1.1.1" class="indexterm"></a>
       <code class="function">polygon</code> ( <code class="type">box</code> )
       → <code class="returnvalue">polygon</code>
      </p>
      <p>
       Convertit une boîte en un polygone à 4 points.
      </p>
      <p>
       <code class="literal">polygon(box '(1,1),(0,0)')</code>
       → <code class="returnvalue">((0,0),(0,1),(1,1),(1,0))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">polygon</code> ( <code class="type">circle</code> )
       → <code class="returnvalue">polygon</code>
      </p>
      <p>
       Convertit un cercle en un polygone à 12 points.
      </p>
      <p>
       <code class="literal">polygon(circle '&lt;(0,0),2&gt;')</code>
       → <code class="returnvalue">((-2,0),​(-1.7320508075688774,0.9999999999999999),​(-1.0000000000000002,1.7320508075688772),​(-1.2246063538223773e-16,2),​(0.9999999999999996,1.7320508075688774),​(1.732050807568877,1.0000000000000007),​(2,2.4492127076447545e-16),​(1.7320508075688776,-0.9999999999999994),​(1.0000000000000009,-1.7320508075688767),​(3.673819061467132e-16,-2),​(-0.9999999999999987,-1.732050807568878),​(-1.7320508075688767,-1.0000000000000009))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">polygon</code> ( <code class="type">integer</code>, <code class="type">circle</code> )
       → <code class="returnvalue">polygon</code>
      </p>
      <p>
       Convertit un cercle en un polygone à <em class="replaceable"><code>n</code></em> points.
      </p>
      <p>
       <code class="literal">polygon(4, circle '&lt;(3,0),1&gt;')</code>
       → <code class="returnvalue">((2,0),​(3,1),​(4,1.2246063538223773e-16),​(3,-1))</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">polygon</code> ( <code class="type">path</code> )
       → <code class="returnvalue">polygon</code>
      </p>
      <p>
       Convertit un chemin fermé en un polygone avec la même liste de points.
      </p>
      <p>
       <code class="literal">polygon(path '((0,0),(1,1),(2,0))')</code>
       → <code class="returnvalue">((0,0),(1,1),(2,0))</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Il est possible d'accéder aux deux nombres composants d'un
  <code class="type">point</code> comme si le point était un tableau avec les index 0 et
  1. Par exemple, si <code class="literal">t.p</code> est une colonne
  <code class="type">point</code>, alors <code class="literal">SELECT p[0] FROM t</code> récupère
  la coordonnée X et <code class="literal">UPDATE t SET p[1] = ...</code> modifie la
  coordonnée Y. De la même façon, une valeur de type <code class="type">box</code> ou
  <code class="type">lseg</code> peut être traitée comme un tableau de deux valeurs
  <code class="type">point</code>.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-enum.html" title="9.10. Fonctions de support d&#x27;enum"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.10. Fonctions de support d&#x27;enum</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-geometry.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-net.html" title="9.12. Fonctions et opérateurs pour les adresses réseau">9.12. Fonctions et opérateurs pour les adresses réseau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/functions-geometry.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-geometry.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
