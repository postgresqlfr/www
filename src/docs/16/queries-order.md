<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>7.5. Tri des lignes (ORDER BY)</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="queries-union.html" title="7.4. Combiner des requêtes (UNION, INTERSECT, EXCEPT)" /><link rel="next" href="queries-limit.html" title="7.6. LIMIT et OFFSET" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Tri des lignes (<code class="literal">ORDER BY</code>)</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="queries-union.html" title="7.4. Combiner des requêtes (UNION,&#10;   INTERSECT, EXCEPT)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="queries.html" title="Chapitre 7. Requêtes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries-limit.html" title="7.6. LIMIT et OFFSET">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">7.4. Combiner des requêtes (<code class="literal">UNION</code>,
   <code class="literal">INTERSECT</code>, <code class="literal">EXCEPT</code>) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 7.6. <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code></td></tr></table></div><div class="sect1" id="QUERIES-ORDER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">7.5. Tri des lignes (<code class="literal">ORDER BY</code>) <a href="#QUERIES-ORDER" class="id_link">#</a></h2></div></div></div><a id="id-1.5.6.9.2" class="indexterm"></a><a id="id-1.5.6.9.3" class="indexterm"></a><p>
   Après qu'une requête a produit une table en sortie (après que la liste de
   sélection a été traitée), elle peut être optionnellement triée. Si le tri
   n'a pas été choisi, les lignes sont renvoyées dans un ordre non spécifié.
   Dans ce cas, l'ordre réel dépendra des types de plan de parcours et de
   jointure et de l'ordre sur le disque, mais vous ne devez pas vous y fier. Un
   tri particulier en sortie peut seulement être garanti si l'étape de tri est
   choisie explicitement.
  </p><p>
   La clause <code class="literal">ORDER BY</code> spécifie l'ordre de tri :
</p><pre class="synopsis">SELECT <em class="replaceable"><code>liste_selection</code></em>
    FROM <em class="replaceable"><code>expression_table</code></em>
    ORDER BY <em class="replaceable"><code>expression_tri1</code></em> [<span class="optional">ASC | DESC</span>] [<span class="optional">NULLS { FIRST | LAST }</span>]
[<span class="optional">, <em class="replaceable"><code>expression_tri2</code></em> [<span class="optional">ASC | DESC</span>] [<span class="optional">NULLS { FIRST | LAST }</span>] ...</span>]
     </pre><p>

     Les expressions de tri peuvent être toute expression qui serait valide dans
     la liste de sélection des requêtes. Voici un exemple :
     </p><pre class="programlisting">
SELECT a, b FROM table1 ORDER BY a + b, c;
     </pre><p>
     Quand plus d'une expression est indiquée, les valeurs suivantes sont
     utilisées pour trier les lignes qui sont identiques aux valeurs précédentes.
     Chaque expression pourrait être suivie d'un
     <code class="literal">ASC</code> ou <code class="literal">DESC</code> optionnel pour configurer la
     direction du tri (ascendant ou descendant). L'ordre <code class="literal">ASC</code> est la
     valeur par défaut. L'ordre ascendant place les plus petites valeurs en
     premier, où <span class="quote">« <span class="quote">plus petit</span> »</span> est défini avec l'opérateur
     <code class="literal">&lt;</code>. De façon similaire, l'ordre descendant est
     déterminé avec l'opérateur <code class="literal">&gt;</code>.
     <a href="#ftn.id-1.5.6.9.5.10" class="footnote"><sup class="footnote" id="id-1.5.6.9.5.10">[6]</sup></a>
    </p><p>
     Les options <code class="literal">NULLS FIRST</code> et <code class="literal">NULLS LAST</code>
     sont utilisées pour déterminer si les valeurs NULL apparaissent avant ou
     après les valeurs non NULL après un tri. Par défaut, les valeurs NULL sont
     triées comme si elles étaient plus grandes que toute valeur non NULL.
     Autrement dit, <code class="literal">NULLS FIRST</code> est la valeur par défaut pour
     l'ordre descendant (<code class="literal">DESC</code>) et <code class="literal">NULLS LAST</code>
     est la valeur utilisée sinon.
    </p><p>
     Notez que les options de tri sont considérées indépendamment pour chaque
     colonne triée. Par exemple, <code class="literal">ORDER BY x, y DESC</code> signifie
     en fait <code class="literal">ORDER BY x ASC, y DESC</code>, ce qui est différent de
     <code class="literal">ORDER BY x DESC, y DESC</code>.
    </p><p>
     Une <em class="replaceable"><code>expression_tri</code></em> peut aussi être, à la place,
     le nom ou le numéro d'une colonne en sortie, par exemple :
     </p><pre class="programlisting">SELECT a + b AS sum, c FROM table1 ORDER BY sum;
SELECT a, max(b) FROM table1 GROUP BY a ORDER BY 1;
     </pre><p>
     les deux triant par la première colonne en sortie. Notez qu'un nom de colonne
     en sortie doit être unique, il ne doit pas être utilisé dans une expression
      --  par exemple, ceci n'est <span class="emphasis"><em>pas</em></span> correct :
     </p><pre class="programlisting">
SELECT a + b AS sum, c FROM table1 ORDER BY sum + c;          -- mauvais
     </pre><p>
     Cette restriction est là pour réduire l'ambiguïté. Il y en a toujours si un
     élément <code class="literal">ORDER BY</code> est un simple nom qui pourrait
     correspondre soit à un nom de colonne en sortie soit à une colonne d'une
     expression de table. La colonne en sortie est utilisée dans de tels cas.
     Cela causera seulement de la confusion si vous utilisez <code class="literal">AS</code>
     pour renommer une colonne en sortie qui correspondra à un autre nom de
     colonne d'une table.
    </p><p>
     <code class="literal">ORDER BY</code> peut être appliqué au résultat d'une combinaison
     <code class="literal">UNION</code>, d'une combinaison<code class="literal">INTERSECT</code> ou
     d'une combinaison <code class="literal">EXCEPT</code>, mais, dans ce cas, il est
     seulement permis de trier par les noms ou numéros de colonnes, pas par les
     expressions.
    </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.5.6.9.5.10" class="footnote"><p><a href="#id-1.5.6.9.5.10" class="para"><sup class="para">[6] </sup></a>
       En fait, <span class="productname">PostgreSQL</span> utilise la <em class="firstterm">classe
        d'opérateur B-tree par défaut</em> pour le type de données de
       l'expression pour déterminer l'ordre de tri avec <code class="literal">ASC</code>
       et <code class="literal">DESC</code>.
       De façon conventionnelle, les types de données seront initialisés de
       façon à ce que les opérateurs <code class="literal">&lt;</code> et
       <code class="literal">&gt;</code> correspondent à cet ordre de tri, mais un
       concepteur des types de données définis par l'utilisateur pourrait choisir
       de faire quelque chose de différent.
      </p></div></div></div></div></body></html>