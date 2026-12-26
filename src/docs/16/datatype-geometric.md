<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.8. Types géométriques</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-enum.html" title="8.7. Types énumération" /><link rel="next" href="datatype-net-types.html" title="8.9. Types adresses réseau" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types géométriques</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-enum.html" title="8.7. Types énumération">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-net-types.html" title="8.9. Types adresses réseau">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.7. Types énumération </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.9. Types adresses réseau</td></tr></table></div><div class="sect1" id="DATATYPE-GEOMETRIC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.8. Types géométriques <a href="#DATATYPE-GEOMETRIC" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-GEOMETRIC-POINTS">8.8.1. Points</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-LINE">8.8.2. Lines</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-LSEG">8.8.3. Segments de droite</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-GEOMETRIC-BOXES">8.8.4. Boîtes</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-GEOMETRIC-PATHS">8.8.5. Chemins</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-POLYGON">8.8.6. Polygones</a></span></dt><dt><span class="sect2"><a href="datatype-geometric.html#DATATYPE-CIRCLE">8.8.7. Cercles</a></span></dt></dl></div><p>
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
  </p><div class="sect2" id="DATATYPE-GEOMETRIC-POINTS"><div class="titlepage"><div><div><h3 class="title">8.8.1. Points <a href="#DATATYPE-GEOMETRIC-POINTS" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.6.2" class="indexterm"></a><p>
    Les points sont les briques fondamentales des types géométriques.
    Les valeurs de type <code class="type">point</code> sont indiquées à l'aide d'une des
    syntaxes suivantes :
    </p><pre class="synopsis">( <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em> )
  <em class="replaceable"><code>x</code></em> , <em class="replaceable"><code>y</code></em></pre><p>

     où <em class="replaceable"><code>x</code></em> et <em class="replaceable"><code>y</code></em> sont les coordonnées respectives
     sous forme de nombre à virgule flottante.
    </p><p>
     Les points sont affichés en utilisant la première syntaxe.
    </p></div><div class="sect2" id="DATATYPE-LINE"><div class="titlepage"><div><div><h3 class="title">8.8.2. Lines <a href="#DATATYPE-LINE" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.7.2" class="indexterm"></a><p>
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
   </p></div><div class="sect2" id="DATATYPE-LSEG"><div class="titlepage"><div><div><h3 class="title">8.8.3. Segments de droite <a href="#DATATYPE-LSEG" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.8.2" class="indexterm"></a><a id="id-1.5.7.16.8.3" class="indexterm"></a><p>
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
    </p></div><div class="sect2" id="DATATYPE-GEOMETRIC-BOXES"><div class="titlepage"><div><div><h3 class="title">8.8.4. Boîtes <a href="#DATATYPE-GEOMETRIC-BOXES" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.9.2" class="indexterm"></a><a id="id-1.5.7.16.9.3" class="indexterm"></a><p>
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
    </p></div><div class="sect2" id="DATATYPE-GEOMETRIC-PATHS"><div class="titlepage"><div><div><h3 class="title">8.8.5. Chemins <a href="#DATATYPE-GEOMETRIC-PATHS" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.10.2" class="indexterm"></a><p>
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
    </p></div><div class="sect2" id="DATATYPE-POLYGON"><div class="titlepage"><div><div><h3 class="title">8.8.6. Polygones <a href="#DATATYPE-POLYGON" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.11.2" class="indexterm"></a><p>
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
    </p></div><div class="sect2" id="DATATYPE-CIRCLE"><div class="titlepage"><div><div><h3 class="title">8.8.7. Cercles <a href="#DATATYPE-CIRCLE" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.16.12.2" class="indexterm"></a><p>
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
    </p></div></div></div></body></html>