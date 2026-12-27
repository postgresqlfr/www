---
title: "F.18. intagg -- agrégateur et énumérateur d'entiers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">intagg  --  agrégateur et énumérateur d'entiers</span><div class="supported-versions">Supported Versions: <a href="../18/intagg.html">18</a> / <strong>17</strong> / <a href="../16/intagg.html">16</a> / <a href="../15/intagg.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="hstore.html" title="F.17. hstore  --  type de données clé/valeur hstore">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="intarray.html" title="F.19. intarray  --  manipuler des tableaux d'entiers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.17. hstore  --  type de données clé/valeur hstore </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> F.19. intarray  --  manipuler des tableaux d'entiers</td></tr></table></div></div>

## F\.18\. intagg \-\- agrégateur et énumérateur d'entiers { id="INTAGG" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="intagg.html#INTAGG-FUNCTIONS">F.18.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="intagg.html#INTAGG-SAMPLES">F.18.2. Exemples d'utilisation</a></span></dt></dl></div><a id="id-1.11.7.29.2" class="indexterm"></a><p>
  Le module <code class="filename">intagg</code> fournit un
  agrégateur d'entiers et un énumérateur. <code class="filename">intagg</code> est
  maintenant obsolète car il existe des fonctions natives qui fournissent
  les mêmes fonctionnalités et au-delà. Néanmoins, le module est toujours disponible
  pour la compatibilité et utilise ces fonctions natives.
 </p></div>

### F\.18\.1\. Fonctions { id="INTAGG-FUNCTIONS" }

<div class="pgContent"><a id="id-1.11.7.29.4.2" class="indexterm"></a><a id="id-1.11.7.29.4.3" class="indexterm"></a><p>
   L'agrégateur est une fonction d'agrégat
   <code class="function">int_array_aggregate(integer)</code> qui produit un tableau
   d'entiers contenant exactement les entiers fournis en argument.
   Cette fonction appelle <code class="function">array_agg</code>, qui fait la
   même chose pour n'importe quel type de tableau.
  </p><a id="id-1.11.7.29.4.5" class="indexterm"></a><p>
   L'énumérateur est une fonction
   <code class="function">int_array_enum(integer[])</code> qui renvoie
   <code class="type">setof integer</code>. C'est essentiellement une opération inverse de
   l'agrégateur : elle développe un tableau d'entiers en un ensemble de
   lignes. Cette fonction utilise <code class="function">unnest</code>, qui fait la
   même chose pour n'importe quel type de tableau.
  </p></div>

### F\.18\.2\. Exemples d'utilisation { id="INTAGG-SAMPLES" }

<div class="pgContent"><p>
   Un grand nombre de bases de données utilisent la notion de table
   <span class="quote">« <span class="quote">plusieurs-à-plusieurs</span> »</span> (<span class="foreignphrase"><em class="foreignphrase">many to
   many</em></span>). Ce type de table
   se trouve habituellement entre deux tables indexées, par exemple :
  </p><pre class="programlisting">
CREATE TABLE left_table  (id INT PRIMARY KEY, ...);
CREATE TABLE right_table (id INT PRIMARY KEY, ...);
CREATE TABLE many_to_many(id_left  INT REFERENCES left_table,
                          id_right INT REFERENCES right_table);
  </pre><p>
   C'est habituellement utilisé de cette façon :
  </p><pre class="programlisting">
SELECT right_table.*
FROM right_table JOIN many_to_many ON (right_table.id = many_to_many.id_right)
WHERE many_to_many.id_left = <em class="replaceable"><code>item</code></em>;
  </pre><p>
   Cela renverra tous les éléments de la table de droite pour un enregistrement
   donné de la table de gauche. C'est une construction très courante en SQL.
  </p><p>
   Cette méthode devient complexe lorsqu'il existe de nombreuses entrées dans la
   table <code class="structname">many_to_many</code>. Souvent, une jointure
   de ce type résulte en un parcours d'index et une récupération de chaque
   enregistrement de la table de droite pour une entrée de la table de gauche.
   Sur un système très dynamique, il n'y a pas grand-chose à faire. Au contraire,
   lorsqu'une partie des données est statique, une table de résumé peut être
   créée par agrégation.
  </p><pre class="programlisting">
CREATE TABLE summary AS
  SELECT id_left, int_array_aggregate(id_right) AS rights
  FROM many_to_many
  GROUP BY id_left;
  </pre><p>
   Ceci crée une table avec une ligne par élément gauche et un tableau d'éléments
   droits. Sans un moyen d'utiliser ce tableau, c'est à peu près
   inutilisable, d'où l'énumérateur.
  </p><p>
   Exemple :
  </p><pre class="programlisting">
SELECT id_left, int_array_enum(rights) FROM summary WHERE id_left = <em class="replaceable"><code>item</code></em>;
  </pre><p>
   La requête ci-dessus, qui utilise <code class="function">int_array_enum</code>, produit les mêmes résultats
   que celle-ci :
  </p><pre class="programlisting">
SELECT id_left, id_right FROM many_to_many WHERE id_left = <em class="replaceable"><code>item</code></em>;
  </pre><p>
   Ici la requête sur la table de résumé
   ne récupère qu'une ligne de la table alors que la requête directe à
   <code class="structname">many_to_many</code> doit faire un parcours d'index et
   récupérer une ligne par enregistrement.
  </p><p>
   Sur une instance, un <code class="command">EXPLAIN</code> a montré qu'une requête avec
   un coût de 8488 a été réduite à un coût de 329. La requête
   originale était une jointure impliquant la table
   <code class="structname">many_to_many</code>, remplacée par :
  </p><pre class="programlisting">
SELECT id_right, count(id_right) FROM
  ( SELECT id_left, int_array_enum(rights) AS id_right
    FROM summary
    JOIN (SELECT id FROM left_table
          WHERE id = <em class="replaceable"><code>item</code></em>) AS lefts
    ON (summary.id_left = lefts.id)
   ) AS list
  GROUP BY id_right
  ORDER BY count DESC;
  </pre></div>
