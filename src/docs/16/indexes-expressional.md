<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.7. Index d'expressions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-unique.html" title="11.6. Index d'unicité" /><link rel="next" href="indexes-partial.html" title="11.8. Index partiels" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index d'expressions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-unique.html" title="11.6. Index d'unicité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-partial.html" title="11.8. Index partiels">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.6. Index d'unicité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.8. Index partiels</td></tr></table></div><div class="sect1" id="INDEXES-EXPRESSIONAL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.7. Index d'expressions <a href="#INDEXES-EXPRESSIONAL" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.10.2" class="indexterm"></a><p>
   Une colonne d'index ne correspond pas nécessairement exactement à une
   colonne de la table associée, mais peut être une fonction ou une expression
   scalaire calculée à partir d'une ou plusieurs colonnes de la table.
   Cette fonctionnalité est utile pour obtenir un accès rapide aux tables
   en utilisant les résultats de calculs.
  </p><p>
   Par exemple, une façon classique de faire des comparaisons indépendantes
   de la casse est d'utiliser la fonction <code class="function">lower</code> :
</p><pre class="programlisting">SELECT * FROM test1 WHERE lower(col1) = 'valeur';</pre><p>
   Si un index a été défini sur le résultat de <code class="literal">lower(col1)</code>,
   cette requête peut l'utiliser.
   Un tel index est créé avec la commande :
</p><pre class="programlisting">CREATE INDEX test1_lower_col1_idx ON test1 (lower(col1));</pre><p>
  </p><p>
   Si l'index est déclaré <code class="literal">UNIQUE</code>, il empêche
   la création de lignes dont les valeurs de la colonne <code class="literal">col1</code> ne
   diffèrent que par la casse, ainsi que celle de lignes dont les valeurs de la
   colonne <code class="literal">col1</code> sont identiques.
   Ainsi, les index d'expressions peuvent être utilisés pour
   appliquer des contraintes qui ne peuvent être définies avec une simple
   contrainte d'unicité.
  </p><p>
   Autre exemple. Lorsque des requêtes comme  :
</p><pre class="programlisting">SELECT * FROM personnes WHERE (prenom || ' ' || nom) = 'Jean Dupont';</pre><p>
   sont fréquentes, alors il peut être utile de créer un index comme :
</p><pre class="programlisting">CREATE INDEX personnes_noms ON personnes ((prenom || ' ' || nom));</pre><p>
  </p><p>
   La syntaxe de la commande <code class="command">CREATE INDEX</code> nécessite normalement
   de mettre des parenthèses autour de l'expression indexée, comme dans
   l'exemple précédent. Les parenthèses peuvent être omises quand l'expression
   est un simple appel de fonction, comme dans le premier exemple.
  </p><p>
   Les expressions d'index sont relativement coûteuses à calculer, car
   l'expression doit être recalculée à chaque insertion ou
   <a class="link" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">mise à jour non-HOT</a> de
   ligne. Néanmoins, les expressions d'index ne sont
   <span class="emphasis"><em>pas</em></span> recalculées lors d'une recherche par index, car elles sont
   déjà stockées dans l'index. Dans les deux exemples ci-dessus, le système
   voit la requête comme un <code class="literal">WHERE colonne_indexée =
   'constante'</code>. De ce fait, la recherche est aussi rapide que toute
   autre requête d'index. Ainsi, les index d'expressions sont utiles
   lorsque la rapidité de recherche est plus importante que la rapidité
   d'insertion et de mise à jour.
  </p></div></div></body></html>