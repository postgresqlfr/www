---
title: "F.19. intagg -- agrégateur et énumérateur d'entiers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">intagg  --  agrégateur et énumérateur d'entiers</span><div class="supported-versions">Supported Versions: <a href="../18/intagg.html">18</a> / <a href="../17/intagg.html">17</a> / <strong>16</strong> / <a href="../15/intagg.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="hstore.html" title="F.18. hstore  --  type de données clé/valeur hstore">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="intarray.html" title="F.20. intarray  --  manipuler des tableaux d'entiers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.18. hstore  --  type de données clé/valeur hstore </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.20. intarray  --  manipuler des tableaux d'entiers</td></tr></table></div></div>

## F\.19\. intagg \-\- agrégateur et énumérateur d'entiers { id="INTAGG" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="intagg.html#INTAGG-FUNCTIONS">F.19.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="intagg.html#INTAGG-SAMPLES">F.19.2. Exemples d'utilisation</a></span></dt></dl></div><a id="id-1.11.7.30.2" class="indexterm"></a><p>
  Le module <code class="filename">intagg</code> fournit un
  agrégateur d'entiers et un énumérateur. <code class="filename">intagg</code> est
  maintenant obsolète car il existe des fonctions natives qui fournissent
  les mêmes fonctionnalités et au-delà. Néanmoins, le module est toujours disponible
  pour la compatibilité et utilise ces fonctions natives.
 </p></div>

### F\.19\.1\. Fonctions { id="INTAGG-FUNCTIONS" }

<div class="pgContent"><a id="id-1.11.7.30.4.2" class="indexterm"></a><a id="id-1.11.7.30.4.3" class="indexterm"></a><p>
   L'agrégateur est une fonction d'agrégat
   <code class="function">int_array_aggregate(integer)</code> qui produit un tableau
   d'entiers contenant exactement les entiers fournis en argument.
   Cette fonction appelle <code class="function">array_agg</code>, qui fait la
   même chose pour n'importe quel type de tableau.
  </p><a id="id-1.11.7.30.4.5" class="indexterm"></a><p>
   L'énumérateur est une fonction
   <code class="function">int_array_enum(integer[])</code> qui renvoie
   <code class="type">setof integer</code>. C'est essentiellement une opération inverse de
   l'agrégateur : elle développe un tableau d'entiers en un ensemble de
   lignes. Cette fonction utilise <code class="function">unnest</code>, qui fait la
   même chose pour n'importe quel type de tableau.
  </p></div>

### F\.19\.2\. Exemples d'utilisation { id="INTAGG-SAMPLES" }

<div class="pgContent"><p>
   Un grand nombre de bases de données utilisent la notion de table <span class="quote">« <span class="quote">une vers
    plusieurs</span> »</span> (<span class="foreignphrase"><em class="foreignphrase">one to many</em></span>). Ce type de table
   se trouve habituellement entre deux tables indexées, par exemple :
  </p><pre class="programlisting">
CREATE TABLE left (id INT PRIMARY KEY, ...);
CREATE TABLE right (id INT PRIMARY KEY, ...);
CREATE TABLE one_to_many(left INT REFERENCES left, right INT REFERENCES right);
  </pre><p>
   Il est typiquement utilisé de cette façon :
  </p><pre class="programlisting">
  SELECT right.* from right JOIN one_to_many ON (right.id = one_to_many.right)
    WHERE one_to_many.left = <em class="replaceable"><code>item</code></em>;
  </pre><p>
   Cela renverra tous les éléments de la table de droite pour un enregistrement
   donné de la table de gauche. C'est une construction très courante en SQL.
  </p><p>
   Cette méthode devient complexe lorsqu'il existe de nombreuses entrées dans la
   table <code class="structname">one_to_many</code>. Souvent, une jointure
   de ce type résulte en un parcours d'index et une récupération de chaque
   enregistrement de la table de droite pour une entrée de la table de gauche.
   Sur un système très dynamique, il n'y a pas grand-chose à faire. Au contraire,
   lorsqu'une partie des données est statique, une table de résumé peut être
   créée par agrégation.
  </p><pre class="programlisting">
CREATE TABLE summary AS
  SELECT left, int_array_aggregate(right) AS right
  FROM one_to_many
  GROUP BY left;
  </pre><p>
   Ceci crée une table avec une ligne par élément gauche et un tableau d'éléments
   droits. Sans un moyen d'utiliser ce tableau, c'est à peu près
   inutilisable, d'où l'énumérateur.
  </p><p>
   Exemple :
  </p><pre class="programlisting">
SELECT left, int_array_enum(right) FROM summary WHERE left = <em class="replaceable"><code>item</code></em>;
  </pre><p>
   La requête ci-dessus, qui utilise <code class="function">int_array_enum</code>, produit les mêmes résultats
   que celle-ci :
  </p><pre class="programlisting">
SELECT left, right FROM one_to_many WHERE left = <em class="replaceable"><code>item</code></em>;
  </pre><p>
   Ici la requête sur la table de résumé
   ne récupère qu'une ligne de la table alors que la requête directe à
   <code class="structname">one_to_many</code> doit faire un parcours d'index et
   récupérer une ligne par enregistrement.
  </p><p>
   Sur une instance, un <code class="command">EXPLAIN</code> a montré qu'une requête avec
   un coût de 8488 a été réduite à un coût de 329. La requête
   originale était une jointure impliquant la table
   <code class="structname">one_to_many</code>, remplacée par :
  </p><pre class="programlisting">
SELECT right, count(right) FROM
  ( SELECT left, int_array_enum(right) AS right
    FROM summary JOIN (SELECT left FROM left_table WHERE left = <em class="replaceable"><code>item</code></em>) AS lefts
         ON (summary.left = lefts.left)
  ) AS list
  GROUP BY right
  ORDER BY count DESC;
  </pre></div>
