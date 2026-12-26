<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>7.7. Listes VALUES</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="queries-limit.html" title="7.6. LIMIT et OFFSET" /><link rel="next" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Listes <code class="literal">VALUES</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="queries-limit.html" title="7.6. LIMIT et OFFSET">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="queries.html" title="Chapitre 7. Requêtes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries-with.html" title="7.8. Requêtes WITH (Common Table&#10;      Expressions)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">7.6. <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 7.8. Requêtes <code class="literal">WITH</code> (<span class="foreignphrase"><em class="foreignphrase">Common Table
      Expressions</em></span>)</td></tr></table></div><div class="sect1" id="QUERIES-VALUES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">7.7. Listes <code class="literal">VALUES</code> <a href="#QUERIES-VALUES" class="id_link">#</a></h2></div></div></div><a id="id-1.5.6.11.2" class="indexterm"></a><p>
   <code class="literal">VALUES</code> fournit une façon de générer une table de
   <span class="quote">« <span class="quote">constantes</span> »</span> qui peut être utilisée dans une requête sans
   avoir à réellement créer et peupler une table sur disque. La syntaxe est
</p><pre class="synopsis">
VALUES ( <em class="replaceable"><code>expression</code></em> [, ...] ) [, ...]
     </pre><p>
     Chaque liste d'expressions entre parenthèses génère une ligne dans la table.
     Les listes doivent toutes avoir le même nombre d'éléments (c'est-à-dire une
     liste de colonnes dans la table), et les entrées correspondantes dans chaque
     liste doivent avoir des types compatibles. Le type réel affecté à chaque colonne
     du résultat est déterminé en utilisant les mêmes règles que pour
     <code class="literal">UNION</code> (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>).
    </p><p>
     Voici un exemple :

     </p><pre class="programlisting">VALUES (1, 'un'), (2, 'deux'), (3, 'trois');
     </pre><p>

     renverra une table de deux colonnes et trois lignes. C'est équivalent à :

     </p><pre class="programlisting">SELECT 1 AS column1, 'un' AS column2
UNION ALL
SELECT 2, 'deux'
UNION ALL
SELECT 3, 'trois';
     </pre><p>

     Par défaut, <span class="productname">PostgreSQL</span> affecte les noms
     <code class="literal">column1</code>, <code class="literal">column2</code>, etc. aux colonnes
     d'une table <code class="literal">VALUES</code>. Les noms des colonnes ne sont pas
     spécifiés par le standard SQL et les différents SGBD le font de façon
     différente. Donc, il est généralement mieux de surcharger les noms par
     défaut avec une liste d'alias, comme ceci :
     </p><pre class="programlisting">
=&gt; SELECT * FROM (VALUES (1, 'one'), (2, 'two'), (3, 'three')) AS t (num,letter);
 num | letter
-----+--------
   1 | one
   2 | two
   3 | three
(3 rows)
     </pre><p>
    </p><p>
     Syntaxiquement, <code class="literal">VALUES</code> suivi par une liste d'expressions
     est traité de la même façon que
     </p><pre class="synopsis">SELECT <em class="replaceable"><code>liste_select</code></em> FROM <em class="replaceable"><code>expression_table</code></em>
     </pre><p>
     et peut apparaître partout où un <code class="literal">SELECT</code> le peut. Par
     exemple, vous pouvez l'utiliser comme élément d'un <code class="literal">UNION</code>
     ou y attacher une <em class="replaceable"><code>spécification de tri</code></em>
     (<code class="literal">ORDER BY</code>, <code class="literal">LIMIT</code> et/ou <code class="literal">OFFSET</code>).
     <code class="literal">VALUES</code> est habituellement utilisée comme source de données
     dans une commande <code class="command">INSERT</code> command, mais aussi dans une
     sous-requête.
    </p><p>
     Pour plus d'informations, voir <a class="xref" href="sql-values.html" title="VALUES"><span class="refentrytitle">VALUES</span></a>.
    </p></div></div></body></html>