<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.11. Types de recherche plein texte</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-bit.html" title="8.10. Type chaîne de bits" /><link rel="next" href="datatype-uuid.html" title="8.12. Type UUID" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types de recherche plein texte</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-bit.html" title="8.10. Type chaîne de bits">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-uuid.html" title="8.12. Type UUID">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.10. Type chaîne de bits </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.12. Type <acronym class="acronym">UUID</acronym></td></tr></table></div><div class="sect1" id="DATATYPE-TEXTSEARCH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.11. Types de recherche plein texte <a href="#DATATYPE-TEXTSEARCH" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-textsearch.html#DATATYPE-TSVECTOR">8.11.1. <code class="type">tsvector</code></a></span></dt><dt><span class="sect2"><a href="datatype-textsearch.html#DATATYPE-TSQUERY">8.11.2. <code class="type">tsquery</code></a></span></dt></dl></div><a id="id-1.5.7.19.2" class="indexterm"></a><a id="id-1.5.7.19.3" class="indexterm"></a><p>
    <span class="productname">PostgreSQL</span> fournit deux types de données conçus
    pour supporter la recherche plein texte qui est l'activité de recherche
    via une collection de <em class="firstterm">documents</em> en langage naturel
    pour situer ceux qui correspondent le mieux à une
    <em class="firstterm">requête</em>. Le type <code class="type">tsvector</code> représente un
    document dans une forme optimisée pour la recherche plein texte alors que le
    type <code class="type">tsquery</code> représente de façon similaire une requête.
    <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> fournit une explication détaillée de cette
    capacité et <a class="xref" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">Section 9.13</a> résume les fonctions
    et opérateurs en relation.
   </p><div class="sect2" id="DATATYPE-TSVECTOR"><div class="titlepage"><div><div><h3 class="title">8.11.1. <code class="type">tsvector</code> <a href="#DATATYPE-TSVECTOR" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.19.5.2" class="indexterm"></a><p>
     Une valeur <code class="type">tsvector</code> est une liste triée de
     <em class="firstterm">lexemes</em> distincts, qui sont des mots qui ont été
     <em class="firstterm">normalisés</em> pour fusionner différentes variantes du
     même mot apparaissant (voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus de détails).
     Trier et éliminer les duplicats se font automatiquement lors des entrées,
     comme indiqué dans cet exemple :

</p><pre class="programlisting">
SELECT 'a fat cat sat on a mat and ate a fat rat'::tsvector;
                      tsvector
----------------------------------------------------
 'a' 'and' 'ate' 'cat' 'fat' 'mat' 'on' 'rat' 'sat'
       </pre><p>

       Pour représenter des lexèmes contenant des espaces blancs ou des signes
       de ponctuation, entourez-les avec des guillemets simples :

       </p><pre class="programlisting">
SELECT $$the lexeme '    ' contains spaces$$::tsvector;
                 tsvector
-------------------------------------------
 '    ' 'contains' 'lexeme' 'spaces' 'the'
       </pre><p>

       (Nous utilisons les valeurs littérales entre guillemets simples dans cet
       exemple et dans le prochain pour éviter une confusion en ayant à doubler
       les guillemets à l'intérieur des valeurs littérales.) Les guillemets
       imbriqués et les antislashs doivent être doublés :

       </p><pre class="programlisting">
SELECT $$the lexeme 'Joe''s' contains a quote$$::tsvector;
                    tsvector
------------------------------------------------
 'Joe''s' 'a' 'contains' 'lexeme' 'quote' 'the'
       </pre><p>

       En option, les <em class="firstterm">positions</em> peuvent être attachées
       aux lexèmes :

       </p><pre class="programlisting">
SELECT 'a:1 fat:2 cat:3 sat:4 on:5 a:6 mat:7 and:8 ate:9 a:10 fat:11 rat:12'::tsvector;
                                  tsvector
-------------------------------------------------------------------------------
 'a':1,6,10 'and':8 'ate':9 'cat':3 'fat':2,11 'mat':7 'on':5 'rat':12 'sat':4
       </pre><p>

       Une position indique normalement l'emplacement du mot source dans le
       document. Les informations de position sont utilisables pour avoir un
       <em class="firstterm">score de proximité</em>. Les valeurs des positions peuvent
       aller de 1 à 16383 ; les grands nombres sont limités silencieusement
       à 16383.
       Les positions dupliquées du même lexème sont rejetées.
      </p><p>
       Les lexèmes qui ont des positions peuvent aussi avoir un label d'un
       certain <em class="firstterm">poids</em>. Les labels possibles sont
       <code class="literal">A</code>, <code class="literal">B</code>, <code class="literal">C</code> ou
       <code class="literal">D</code>.
       <code class="literal">D</code> est la valeur par défaut et n'est du coup pas affiché
       en sortie :

       </p><pre class="programlisting">
SELECT 'a:1A fat:2B,4C cat:5D'::tsvector;
          tsvector
----------------------------
 'a':1A 'cat':5 'fat':2B,4C
       </pre><p>

       Les poids sont typiquement utilisés pour refléter la structure du
       document en marquant les mots du titre de façon différente des mots du
       corps. Les fonctions de score de la recherche plein texte peuvent assigner
       des priorités différentes aux marqueurs de poids différents.
      </p><p>
       Il est important de comprendre que le type <code class="type">tsvector</code>
       lui-même ne réalise aucune normalisation de mots ; il suppose que
       les mots qui lui sont fournis sont normalisés correctement pour
       l'application. Par exemple,

       </p><pre class="programlisting">
SELECT 'The Fat Rats'::tsvector;
      tsvector
--------------------
 'Fat' 'Rats' 'The'
       </pre><p>

       Pour la plupart des applications de recherche en anglais, les mots ci-dessus
       seraient considérés comme non normalisés, mais <code class="type">tsvector</code> n'y prête
       pas attention. Le texte des documents bruts doit habituellement passer via
       <code class="function">to_tsvector</code> pour normaliser les mots de façon appropriée
       pour la recherche :

       </p><pre class="programlisting">
SELECT to_tsvector('english', 'The Fat Rats');
   to_tsvector
-----------------
 'fat':2 'rat':3
       </pre><p>

       De nouveau, voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus de détails.
      </p></div><div class="sect2" id="DATATYPE-TSQUERY"><div class="titlepage"><div><div><h3 class="title">8.11.2. <code class="type">tsquery</code> <a href="#DATATYPE-TSQUERY" class="id_link">#</a></h3></div></div></div><a id="id-1.5.7.19.6.2" class="indexterm"></a><p>
       Une valeur <code class="type">tsquery</code> enregistre les lexèmes qui doivent être
       recherchés, et peut les combiner en utilisant les opérateurs booléens
       <code class="literal">&amp;</code> (AND), <code class="literal">|</code> (OR) et
       <code class="literal">!</code> (NOT), ainsi que l'opérateur de recherche de phrase
       <code class="literal">&lt;-&gt;</code> (FOLLOWED BY). Il existe aussi une variante
       de l'opérateur FOLLOWED BY,
       <code class="literal">&lt;<em class="replaceable"><code>N</code></em>&gt;</code>, où
       <em class="replaceable"><code>N</code></em> est une constante entière indiquant la
       distance maximale entre les deux lexèmes recherchés.
       <code class="literal">&lt;-&gt;</code> est équivalent à <code class="literal">&lt;1&gt;</code>.
      </p><p>
       Les parenthèses peuvent être utilisées pour forcer le regroupement des
       opérateurs. En l'absence de parenthèses, <code class="literal">!</code> (NOT)
       est prioritaire, <code class="literal">&lt;-&gt;</code> (FOLLOWED BY) suit, et
       enfin <code class="literal">&amp;</code> (AND) et <code class="literal">|</code> (OR) sont
       les moins prioritaires.
      </p><p>
       Voici quelques exemples :

       </p><pre class="programlisting">
 SELECT 'fat &amp; rat'::tsquery;
    tsquery
---------------
 'fat' &amp; 'rat'

SELECT 'fat &amp; (rat | cat)'::tsquery;
          tsquery
---------------------------
 'fat' &amp; ( 'rat' | 'cat' )

SELECT 'fat &amp; rat &amp; ! cat'::tsquery;
        tsquery
------------------------
 'fat' &amp; 'rat' &amp; !'cat'
       </pre><p>
      </p><p>
       En option, les lexèmes dans une <code class="type">tsquery</code> peuvent être labelisés
       avec une lettre de poids ou plus, ce qui les restreint à une correspondance
       avec les seuls lexèmes <code class="type">tsvector</code> pour un de ces poids :

       </p><pre class="programlisting">
SELECT 'fat:ab &amp; cat'::tsquery;
    tsquery
------------------
 'fat':AB &amp; 'cat'
       </pre><p>
      </p><p>
       Par ailleurs, les lexèmes d'une <code class="type">tsquery</code> peuvent
       être marqués avec <code class="literal">*</code> pour spécifier une correspondance
       de préfixe :
       </p><pre class="programlisting">
SELECT 'super:*'::tsquery;
  tsquery
-----------
 'super':*
       </pre><p>
       Cette requête fera ressortir tout mot dans un <code class="type">tsvector</code> qui commence
       par <span class="quote">« <span class="quote">super</span> »</span>.
      </p><p>
       Les règles de guillemets pour les lexèmes sont identiques à celles décrites
       ci-dessus pour les lexèmes de <code class="type">tsvector</code> ; et, comme avec
       <code class="type">tsvector</code>, toute normalisation requise des mots doit se faire
       avant de les placer dans le type <code class="type">tsquery</code>. La fonction
       <code class="function">to_tsquery</code> est convenable pour réaliser une telle
       normalisation :

       </p><pre class="programlisting">
SELECT to_tsquery('Fat:ab &amp; Cats');
    to_tsquery
------------------
 'fat':AB &amp; 'cat'
       </pre><p>

       Notez que <code class="function">to_tsquery</code> traitera les préfixes de la même façon que
       les autres mots, ce qui signifie que cette comparaison renvoie true :

       </p><pre class="programlisting">
SELECT to_tsvector( 'postgraduate' ) @@ to_tsquery( 'postgres:*' );
 ?column?
----------
 t
       </pre><p>
       parce que <code class="literal">postgres</code> devient
       <code class="literal">postgr</code> :
       </p><pre class="programlisting">
SELECT to_tsvector( 'postgraduate' ), to_tsquery( 'postgres:*' );
  to_tsvector  | to_tsquery
---------------+------------
 'postgradu':1 | 'postgr':*
       </pre><p>
       qui correspondra à la forme native de <code class="literal">postgraduate</code>.
      </p></div></div></div></body></html>