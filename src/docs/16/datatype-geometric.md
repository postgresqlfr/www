---
title: "8.8. Types géométriques"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types géométriques</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-geometric.html">18</a> / <a href="../17/datatype-geometric.html">17</a> / <strong>16</strong> / <a href="../15/datatype-geometric.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-enum.html" title="8.7. Types énumération"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.7. Types énumération</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-geometric.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-net-types.html" title="8.9. Types adresses réseau">8.9. Types adresses réseau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.8\. Types géométriques { id="DATATYPE-GEOMETRIC" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-GEOMETRIC-POINTS">8.8.1. Points</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-LINE">8.8.2. Lines</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-LSEG">8.8.3. Segments de droite</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-GEOMETRIC-BOXES">8.8.4. Boîtes</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-GEOMETRIC-PATHS">8.8.5. Chemins</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-POLYGON">8.8.6. Polygones</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-CIRCLE">8.8.7. Cercles</a></span></dt></dl></div><p>
   Les types de données géométriques représentent des objets à deux
   dimensions. Le <a class="xref" href="datatype-geometric.html#DATATYPE-GEO-TABLE" title="Tableau 8.20. Types géométriques">Tableau 8.20</a> liste les types
   disponibles dans <span class="productname">PostgreSQL</span>.
  </p><div class="table" id="DATATYPE-GEO-TABLE"><p class="title"><strong>Tableau 8.20. Types géométriques</strong></p><div class="table-contents"><table class="table" summary="Types géométriques" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /><col class="col4" /></colgroup><thead><tr><th>Nom</th><th>Taille de stockage</th><th>Description</th><th>Représentation</th></tr></thead><tbody><tr><td><code class="type">point</code></td><td>16 octets</td><td>Point du plan</td><td>(x,y)</td></tr><tr><td><code class="type">line</code></td><td>24 octets</td><td>Ligne infinie</td><td>{A,B,C}</td></tr><tr><td><code class="type">lseg</code></td><td>32 octets</td><td>Segment de droite fini</td><td>((x1,y1),(x2,y2))</td></tr><tr><td><code class="type">box</code></td><td>32 octets</td><td>Boîte rectangulaire</td><td>((x1,y1),(x2,y2))</td></tr><tr><td><code class="type">path</code></td><td>16+16n octets</td><td>Chemin fermé (similaire à un polygone)</td><td>((x1,y1),...)</td></tr><tr><td><code class="type">path</code></td><td>16+16n octets</td><td>Chemin ouvert</td><td>[(x1,y1),...]</td></tr><tr><td><code class="type">polygon</code></td><td>40+16n octets</td><td>Polygone (similaire à un chemin fermé)</td><td>((x1,y1),...)</td></tr><tr><td><code class="type">circle</code></td><td>24 octets</td><td>Cercle</td><td>&lt;(x,y),r&gt; (point central et rayon)</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour tous ces types, les coordonnées individuelles sont enregistrées comme
   des nombres <code class="type">double precision</code> (<code class="type">float8</code>).
  </p><p>
   Un large ensemble de fonctions et d'opérateurs permettent d'effectuer
   différentes opérations géométriques, comme l'échelonnage, la translation,
   la rotation, la détermination des intersections. Elles sont expliquées dans
   la <a class="xref" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie">Section 9.11</a>.
  </p></div>

### 8\.8\.1\. Points { id="DATATYPE-GEOMETRIC-POINTS" }

<div class="pgContent"><a id="id-1.5.7.16.6.2" class="indexterm"></a><p>
    Les points sont les briques fondamentales des types géométriques.
    Les valeurs de type <code class="type">point</code> sont indiquées à l'aide d'une des
    syntaxes suivantes :
    </p><pre class="synopsis">( <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em> )
  <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em></pre><p>

     où <em class="replaceable"><code>x</code></em> et <em class="replaceable"><code>y</code></em> sont les coordonnées respectives
     sous forme de nombre à virgule flottante.
    </p><p>
     Les points sont affichés en utilisant la première syntaxe.
    </p></div>

### 8\.8\.2\. Lines { id="DATATYPE-LINE" }

<div class="pgContent"><a id="id-1.5.7.16.7.2" class="indexterm"></a><p>
     Les lignes sont représentées par l'équation linéaire
     <em class="replaceable"><code>A</code></em>x + <em class="replaceable"><code>B</code></em>y + <em class="replaceable"><code>C</code></em> = 0,
     où <em class="replaceable"><code>A</code></em> et <em class="replaceable"><code>B</code></em> ne valent
     pas zéro tous les deux. Les valeurs de type <code class="type">line</code> sont fournies
     et récupérées sous la forme suivante :
</p><pre class="synopsis">
{ <em class="replaceable"><code>A</code></em>, <em class="replaceable"><code>B</code></em>, <em class="replaceable"><code>C</code></em> }
    </pre><p>

    Il est également possible d'utiliser n'importe laquelle des formes
    suivantes pour la saisie :

    </p><pre class="synopsis">
[ ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> ) ]
( ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> ) )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> )
    <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   ,   <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em>
    </pre><p>

    où
    <code class="literal">(<em class="replaceable"><code>x1</code></em>,<em class="replaceable"><code>y1</code></em>)</code>
    et
    <code class="literal">(<em class="replaceable"><code>x2</code></em>,<em class="replaceable"><code>y2</code></em>)</code>
    sont deux points différents sur la ligne.
   </p></div>

### 8\.8\.3\. Segments de droite { id="DATATYPE-LSEG" }

<div class="pgContent"><a id="id-1.5.7.16.8.2" class="indexterm"></a><a id="id-1.5.7.16.8.3" class="indexterm"></a><p>
    Les segments de ligne sont représentés par des paires de points qui sont
    les points finaux du segment. Les valeurs de type <code class="type">lseg</code> sont
    précisées en utilisant une des syntaxes suivantes :

    </p><pre class="synopsis">[ ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> ) ]
( ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> ) )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> )
    <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   ,   <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em></pre><p>

     où
     <code class="literal">(<em class="replaceable"><code>x1</code></em>,<em class="replaceable"><code>y1</code></em>)</code>
     et
     <code class="literal">(<em class="replaceable"><code>x2</code></em>,<em class="replaceable"><code>y2</code></em>)</code>
     sont les points aux extrémités du segment.
    </p><p>
     Les segments de ligne sont affichés en utilisant la première syntaxe.
    </p></div>

### 8\.8\.4\. Boîtes { id="DATATYPE-GEOMETRIC-BOXES" }

<div class="pgContent"><a id="id-1.5.7.16.9.2" class="indexterm"></a><a id="id-1.5.7.16.9.3" class="indexterm"></a><p>
      Les boîtes (rectangles) sont représentées par les paires de points des coins
      opposés de la boîte selon une des syntaxes suivantes :

      </p><pre class="synopsis">( ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> ) )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ( <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em> )
    <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   ,   <em class="replaceable"><code>x2</code></em> , <em class="replaceable"><code>y2</code></em></pre><p>

     où
     <code class="literal">(<em class="replaceable"><code>x1</code></em>,<em class="replaceable"><code>y1</code></em>)</code>
     et
     <code class="literal">(<em class="replaceable"><code>x2</code></em>,<em class="replaceable"><code>y2</code></em>)</code>
     sont les coins opposés du rectangle.
    </p><p>
     Les rectangles sont affichés selon la deuxième syntaxe.
    </p><p>
     Les deux coins
     opposés peuvent être fournis en entrée, mais les valeurs seront réordonnées
     pour stocker les coins en haut à droite et en bas à gauche, dans cet ordre.
    </p></div>

### 8\.8\.5\. Chemins { id="DATATYPE-GEOMETRIC-PATHS" }

<div class="pgContent"><a id="id-1.5.7.16.10.2" class="indexterm"></a><p>
     Les chemins ( type <code class="type">path</code> )
     sont représentés par des listes de points connectés.
     Ils peuvent être <em class="firstterm">ouverts</em>, si le premier et
     le dernier point ne sont pas considérés comme connectés, ou <em class="firstterm">fermés</em>,
     si le premier et le dernier point sont considérés comme connectés.
    </p><p>
     Les valeurs de type <code class="type">path</code> sont saisies selon une des syntaxes
     suivantes :

</p><pre class="synopsis">
[ ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ... , ( <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> ) ]
( ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ... , ( <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> ) )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ... , ( <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   , ... ,   <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> )
    <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   , ... ,   <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em></pre><p>

    où les points sont les extrémités des segments de droite qui forment
    le chemin. Les crochets (<code class="literal">[]</code>) indiquent un chemin ouvert
    alors que les parenthèses (<code class="literal">()</code>) indiquent un chemin fermé.
    Quand les parenthèses externes sont omises, comme dans les syntaxes trois
    à cinq, un chemin fermé est utilisé.
    </p><p>
     Les chemins sont affichés selon la première ou la seconde syntaxe appropriée.
    </p></div>

### 8\.8\.6\. Polygones { id="DATATYPE-POLYGON" }

<div class="pgContent"><a id="id-1.5.7.16.11.2" class="indexterm"></a><p>
     Les polygones (type <code class="type">polygon</code>) sont représentés par des
     listes de points (les vertex du polygone). Ils sont très similaires à
     des chemins fermés ; la différence sémantique essentielle est qu'un
     polygone est considéré comme incluant l'aire à l'intérieur alors que ce
     n'est pas le cas pour un chemin.
    </p><p>
     Une différence d'implémentation importante entre les polygones et les
     chemins est que la représentation enregistrée d'un polygone inclut sa
     boite la plus petite. Ceci accélère certaines opérations de recherche, bien
     que le calcul de la boîte ajoute une surcharge lors de la construction
     de nouveaux polygones.
    </p><p>
     Les valeurs de type <code class="type">polygon</code> sont saisies selon une des
     syntaxes suivantes :

</p><pre class="synopsis">( ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ... , ( <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> ) )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em> ) , ... , ( <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> )
  ( <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   , ... ,   <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em> )
    <em class="replaceable"><code>x1</code></em> , <em class="replaceable"><code>y1</code></em>   , ... ,   <em class="replaceable"><code>xn</code></em> , <em class="replaceable"><code>yn</code></em></pre><p>

     où les points sont les extrémités des segments de droite
     qui forment les limites du polygone.
    </p><p>
     Les polygones sont affichés selon la première syntaxe.
    </p></div>

### 8\.8\.7\. Cercles { id="DATATYPE-CIRCLE" }

<div class="pgContent"><a id="id-1.5.7.16.12.2" class="indexterm"></a><p>
     Les cercles (type <code class="type">circle</code>) sont représentés par un point
     central et un rayon. Les valeurs de type <code class="type">circle</code> sont saisies
     selon une des syntaxes suivantes :

</p><pre class="synopsis">&lt; ( <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em> ) , <em class="replaceable"><code>r</code></em> &gt;
( ( <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em> ) , <em class="replaceable"><code>r</code></em> )
  ( <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em> ) , <em class="replaceable"><code>r</code></em>
    <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em>   , <em class="replaceable"><code>r</code></em>  </pre><p>

     où
     <code class="literal">(<em class="replaceable"><code>x</code></em>,<em class="replaceable"><code>y</code></em>)</code>
     est le point central et <em class="replaceable"><code>r</code></em> le rayon du cercle.
    </p><p>
     Les cercles sont affichés selon la première syntaxe.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-enum.html" title="8.7. Types énumération"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.7. Types énumération</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-geometric.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-net-types.html" title="8.9. Types adresses réseau">8.9. Types adresses réseau <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datatype-geometric.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
