---
title: "F.37. seg -- un type de données pour les segments de ligne et pour les intervalles en virgule flottante"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">seg  --  un type de données pour les segments de ligne et pour
 les intervalles en virgule flottante</span><div class="supported-versions">Supported Versions: <a href="../18/seg.html">18</a> / <strong>17</strong> / <a href="../16/seg.html">16</a> / <a href="../15/seg.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="postgres-fdw.html" title="F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/seg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sepgsql.html" title="F.38. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels">F.38. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.37\. seg \-\- un type de données pour les segments de ligne et pour les intervalles en virgule flottante { id="SEG" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="seg.html#SEG-RATIONALE">F.37.1. Explications</a></span></dt><dt><span class="sect2"><a href="seg.html#SEG-SYNTAX">F.37.2. Syntaxe</a></span></dt><dt><span class="sect2"><a href="seg.html#SEG-PRECISION">F.37.3. Précision</a></span></dt><dt><span class="sect2"><a href="seg.html#SEG-USAGE">F.37.4. Utilisation</a></span></dt><dt><span class="sect2"><a href="seg.html#SEG-NOTES">F.37.5. Notes</a></span></dt><dt><span class="sect2"><a href="seg.html#SEG-CREDITS">F.37.6. Crédits</a></span></dt></dl></div><a id="id-1.11.7.48.2" class="indexterm"></a><p>
  Ce module code le type de données <code class="type">seg</code> pour représenter
  des segments de ligne ou des intervalles de nombres à virgule flottante.
  <code class="type">seg</code> peut représenter l'incertitude des points
  extrêmes d'un intervalle, ce qui le rend particulièrement utile pour représenter
  des mesures de laboratoires.
 </p><p>
  Ce module est considéré <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui indique qu'il peut
  être installé par des utilisateurs qui n'ont pas l'attribut
  <code class="literal">SUPERUSER</code> mais qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.37\.1\. Explications { id="SEG-RATIONALE" }

<div class="pgContent"><p>
   La géométrie des mesures est habituellement plus complexe qu'un point
   dans un continuum numérique. Une mesure est habituellement un segment
   de ce continuum avec des limites non définissables. Les mesures
   apparaissent comme des intervalles à cause de ce côté incertain et
   du hasard, ainsi qu'à cause du fait que la valeur mesurée peut
   naturellement être un intervalle indiquant certaines conditions comme
   une échelle de température pour la stabilité d'une protéine.
  </p><p>
   En utilisant le bon sens, il apparaît plus agréable de stocker de telles
   données sous la forme d'intervalle, plutôt que sous la forme d'une paire
   de nombres. En pratique, c'est même plus efficace dans la plupart des
   applications.
  </p><p>
   En allant plus loin, le côté souple des limites suggère que l'utilisation
   des types de données numériques traditionnels amène en fait une certaine
   perte d'informations. Pensez à ceci : votre instrument lit
   6.50, et vous saisissez cette valeur dans la base de données.
   Qu'obtenez-vous en la récupérant ? Regardez :

   </p><pre class="screen">
test=&gt; select 6.50 :: float8 as "pH";
 pH
---
6.5
(1 row)
   </pre><p>

   Dans le monde des mesures, 6.50 n'est pas identique à 6.5. La différence
   pourrait même être critique. Les personnes ayant réalisé l'expérience
   écrivent habituellement (et publient) les chiffres qu'ils connaissent.
   6.50 est en fait un intervalle incertain compris dans un intervalle
   plus grand et encore plus incertain, 6.5, le point central étant
   (probablement) la seule fonctionnalité commune qu'ils partagent. Nous
   ne voulons pas que de telles différences de données apparaissent de
   façon identique.
  </p><p>
   La conclusion ? il est agréable d'avoir un type de données spécial
   qui peut enregistrer les limites d'un intervalle avec une précision
   variable arbitraire. Variable dans le sens où chaque élément de données
   enregistre sa propre précision.
  </p><p>
   Vérifiez ceci :

   </p><pre class="screen">
test=&gt; select '6.25 .. 6.50'::seg as "pH";
          pH
------------
6.25 .. 6.50
(1 row)
   </pre><p>
  </p></div>

### F\.37\.2\. Syntaxe { id="SEG-SYNTAX" }

<div class="pgContent"><p>
   La représentation externe d'un intervalle se forme en utilisant un ou deux
   nombres à virgule flottante joint par l'opérateur d'échelle
   (<code class="literal">..</code> ou <code class="literal">...</code>). Sinon, il peut être
   spécifié comme un point central plus ou moins une déviation.
   Des indicateurs optionnels (<code class="literal">&lt;</code>,
   <code class="literal">&gt;</code> et <code class="literal">~</code>) peuvent aussi être stockés.
   (Néanmoins, ces indicateurs sont ignorés par la logique interne.)
   <a class="xref" href="seg.html#SEG-REPR-TABLE" title="Tableau F.27. Représentations externes de seg">Tableau F.27</a> donne un aperçu des représentations
   autorisées ; <a class="xref" href="seg.html#SEG-INPUT-EXAMPLES" title="Tableau F.28. Exemples d'entrées valides de type seg">Tableau F.28</a> montre quelques
   exemples.
  </p><p>
   Dans <a class="xref" href="seg.html#SEG-REPR-TABLE" title="Tableau F.27. Représentations externes de seg">Tableau F.27</a>, <em class="replaceable"><code>x</code></em>,
   <em class="replaceable"><code>y</code></em> et <em class="replaceable"><code>delta</code></em> dénotent
   des nombres à virgule flottante. <em class="replaceable"><code>x</code></em> et
   <em class="replaceable"><code>y</code></em>, mais pas <em class="replaceable"><code>delta</code></em>,
   peuvent être précédés par un indicateur de certitude :
  </p><div class="table" id="SEG-REPR-TABLE"><p class="title"><strong>Tableau F.27. Représentations externes de <code class="type">seg</code></strong></p><div class="table-contents"><table class="table" summary="Représentations externes de seg" border="1"><colgroup><col /><col /></colgroup><tbody><tr><td><code class="literal"><em class="replaceable"><code>x</code></em></code></td><td>Valeur seule (intervalle de longueur zéro)
      </td></tr><tr><td><code class="literal"><em class="replaceable"><code>x</code></em> .. <em class="replaceable"><code>y</code></em></code></td><td>Intervalle de <em class="replaceable"><code>x</code></em> à <em class="replaceable"><code>y</code></em>
      </td></tr><tr><td><code class="literal"><em class="replaceable"><code>x</code></em> (+-) <em class="replaceable"><code>delta</code></em></code></td><td>Intervalle de <em class="replaceable"><code>x</code></em> - <em class="replaceable"><code>delta</code></em> à
       <em class="replaceable"><code>x</code></em> + <em class="replaceable"><code>delta</code></em>
      </td></tr><tr><td><code class="literal"><em class="replaceable"><code>x</code></em> ..</code></td><td>Intervalle ouvert avec une limite inférieure <em class="replaceable"><code>x</code></em>
      </td></tr><tr><td><code class="literal">.. <em class="replaceable"><code>x</code></em></code></td><td>Intervalle ouvert avec une limite supérieure <em class="replaceable"><code>x</code></em>
      </td></tr></tbody></table></div></div><br class="table-break" /><div class="table" id="SEG-INPUT-EXAMPLES"><p class="title"><strong>Tableau F.28. Exemples d'entrées valides de type <code class="type">seg</code></strong></p><div class="table-contents"><table class="table" summary="Exemples d'entrées valides de type seg" border="1"><colgroup><col class="col1" /><col class="col2" /></colgroup><tbody><tr><td><code class="literal">5.0</code></td><td>
       Crée un segment de longueur zéro (un point si vous préférez)
      </td></tr><tr><td><code class="literal">~5.0</code></td><td>
       Crée un segment de taille nulle et enregistre
       <code class="literal">~</code> dans les données. <code class="literal">~</code> est ignoré
       par les opérations <code class="type">seg</code> mais conservé en commentaire.
      </td></tr><tr><td><code class="literal">&lt;5.0</code></td><td>
       Crée un point à 5.0. <code class="literal">&lt;</code> est ignoré mais conservé
       en commentaire.
      </td></tr><tr><td><code class="literal">&gt;5.0</code></td><td>
       Crée un point à 5.0. <code class="literal">&gt;</code> est ignoré mais conservé
       en commentaire.
      </td></tr><tr><td><code class="literal">5(+-)0.3</code></td><td>
       Crée un intervalle <code class="literal">4.7 .. 5.3</code>.
       Notez que la notation <code class="literal">(+-)</code> n'est pas conservée.
      </td></tr><tr><td><code class="literal">50 .. </code></td><td>Tout ce qui supérieur ou égal à 50</td></tr><tr><td><code class="literal">.. 0</code></td><td>Tout ce qui est inférieur ou égal à 0</td></tr><tr><td><code class="literal">1.5e-2 .. 2E-2 </code></td><td>Crée un intervalle <code class="literal">0.015 .. 0.02</code></td></tr><tr><td><code class="literal">1 ... 2</code></td><td>
       Identique à <code class="literal">1...2</code>, ou <code class="literal">1 .. 2</code>,
       ou <code class="literal">1..2</code>
       (les espaces autour de l'opérateur d'échelle sont ignorés)
      </td></tr></tbody></table></div></div><br class="table-break" /><p>
   Comme <code class="literal">...</code> est largement utilisé dans les sources de
   données, il est autorisé comme autre orthographe possible de
   <code class="literal">..</code>. Malheureusement, ceci crée une ambiguité pour
   l'analyseur : la limite supérieure dans <code class="literal">0...23</code> est
   <code class="literal">23</code> ou <code class="literal">0.23</code>. Ceci se résout en
   réclamant au moins un chiffre avant le point décimal dans tous les nombres
   de type <code class="type">seg</code>.
  </p><p>
   Comme vérification, <code class="type">seg</code> rejette les intervalles dont la limite
   inférieure est supérieure à la limite supérieure, par exemple
   <code class="literal">5 .. 2</code>.
  </p></div>

### F\.37\.3\. Précision { id="SEG-PRECISION" }

<div class="pgContent"><p>
   Les valeurs <code class="type">seg</code> sont stockées en interne sous la forme de paires
   de nombres en virgule flottante de 32 bits. Cela signifie que les nombres
   avec plus de sept chiffres significatifs sont tronqués.
  </p><p>
   Les nombres avec moins ou avec exactement sept chiffres significatifs
   conservent leur précision originale. C'est-à-dire que, si votre requête
   renvoie 0.00, vous serez sûr que les zéros qui suivent ne sont pas des
   conséquences du formatage : elles reflètent la précision de la donnée
   originale. Le nombre de zéro au début n'affecte pas la précision :
   deux chiffres significatifs sont considérés pour la valeur 0.0067.
  </p></div>

### F\.37\.4\. Utilisation { id="SEG-USAGE" }

<div class="pgContent"><p>
   Le module <code class="filename">seg</code> inclut une classe d'opérateurs pour les
   index GiST dans le cas des valeurs <code class="type">seg</code>. Les opérateurs
   supportés par la classe d'opérateurs GiST sont visibles dans <a class="xref" href="seg.html#SEG-GIST-OPERATORS" title="Tableau F.29. Opérateurs GiST du type Seg">Tableau F.29</a>.
  </p><div class="table" id="SEG-GIST-OPERATORS"><p class="title"><strong>Tableau F.29. Opérateurs GiST du type Seg</strong></p><div class="table-contents"><table class="table" summary="Opérateurs GiST du type Seg" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">&lt;&lt;</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier <code class="type">seg</code> est entièrement à gauche du second ?
        [a, b] &lt;&lt; [c, d] est vrai si b &lt; c.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">&gt;&gt;</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier <code class="type">seg</code> est entièrement à droite du second ?
        [a, b] &gt;&gt; [c, d] est vrai si a &gt; d.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">&amp;&lt;</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier <code class="type">seg</code> ne s'étend pas à droite du second ?
        [a, b] &amp;&lt; [c, d] est vrai si b &lt;= d.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">&amp;&gt;</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier <code class="type">seg</code> ne s'étend pas à gauche du second ?
        [a, b] &amp;&gt; [c, d] est vrai si a &gt;= c.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">=</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que les deux <code class="type">seg</code> sont égaux ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">&amp;&amp;</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que les deux <code class="type">seg</code> se chevauchent ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">@&gt;</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier <code class="type">seg</code> contient le second ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">seg</code> <code class="literal">&lt;@</code> <code class="type">seg</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le premier <code class="type">seg</code> est contenu dans le second ?
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   En plus des opérateurs ci-dessus, les opérateurs de comparaison habituels de
   <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> sont disponibles pour le type
   <code class="type">seg</code>. Ces opérateurs comparent en premier (a) à (c) et, s'ils
   sont égaux, comparent (b) à (d). Cela fait un bon tri dans la plupart des
   cas, ce qui est utile si vous voulez utiliser ORDER BY avec ce type.
  </p></div>

### F\.37\.5\. Notes { id="SEG-NOTES" }

<div class="pgContent"><p>
   Pour des exemples d'utilisation, voir les tests de régression
   <code class="filename">sql/seg.sql</code>.
  </p><p>
   Le mécanisme qui convertit <code class="literal">(+-)</code> en échelles standards
   n'est pas entièrement précis pour déterminer le nombre de chiffres
   significatifs pour les limites. Par exemple, si vous ajoutez un chiffre
   supplémentaire à la limite basse si l'intervalle résultat inclut une
   puissance de dix :

   </p><pre class="screen">
postgres=&gt; select '10(+-)1'::seg as seg;
      seg
---------
9.0 .. 11             -- should be: 9 .. 11
   </pre><p>
  </p><p>
   La performance d'un index R-tree peut dépendre largement de l'ordre des
   valeurs en entrée. Il pourrait être très utile de trier la table en entrée
   sur la colonne <code class="type">seg</code> ; voir le script
   <code class="filename">sort-segments.pl</code> pour un exemple.
  </p></div>

### F\.37\.6\. Crédits { id="SEG-CREDITS" }

<div class="pgContent"><p>
   Auteur original : Gene Selkov, Jr. <code class="email">&lt;<a class="email" href="mailto:selkovjr@mcs.anl.gov">selkovjr@mcs.anl.gov</a>&gt;</code>,
   Mathematics and Computer Science Division, Argonne National Laboratory.
  </p><p>
   Mes remerciements vont principalement au professeur Joe Hellerstein
   (<a class="ulink" href="http://db.cs.berkeley.edu/jmh/" target="_top">http://db.cs.berkeley.edu/jmh/</a>) pour avoir élucidé
   l'idée centrale de GiST (<a class="ulink" href="http://gist.cs.berkeley.edu/" target="_top">http://gist.cs.berkeley.edu/</a>). Mes remerciements aussi aux
   développeurs de PostgreSQL pour m'avoir permis de créer mon propre monde
   et de pouvoir y vivre sans perturbation. Argonne Lab et le département
   américain de l'énergie ont aussi toute ma gratitude pour les années de
   support dans ma recherche sur les bases de données.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="postgres-fdw.html" title="F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.36. postgres_fdw  -- 
   accéder à des données enregistrées dans des serveurs PostgreSQL
   externes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/seg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sepgsql.html" title="F.38. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels">F.38. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/seg.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/seg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
