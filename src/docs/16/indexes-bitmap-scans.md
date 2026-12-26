<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.5. Combiner des index multiples</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-ordering.html" title="11.4. Index et ORDER BY" /><link rel="next" href="indexes-unique.html" title="11.6. Index d'unicité" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Combiner des index multiples</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-ordering.html" title="11.4. Index et ORDER BY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-unique.html" title="11.6. Index d'unicité">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.4. Index et <code class="literal">ORDER BY</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.6. Index d'unicité</td></tr></table></div><div class="sect1" id="INDEXES-BITMAP-SCANS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.5. Combiner des index multiples <a href="#INDEXES-BITMAP-SCANS" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.8.2" class="indexterm"></a><a id="id-1.5.10.8.3" class="indexterm"></a><p>
   Un parcours unique d'index ne peut utiliser que les clauses de la requête qui utilisent
   les colonnes de l'index avec les opérateurs de sa classe d'opérateurs et qui
   sont jointes avec <code class="literal">AND</code>. Par exemple, étant donné un index sur
   <code class="literal">(a, b)</code>, une condition de requête <code class="literal">WHERE a = 5
    AND b = 6</code> peut utiliser l'index, mais une requête
   <code class="literal">WHERE a = 5 OR b = 6</code> ne peut pas l'utiliser directement.
  </p><p>
   Heureusement, <span class="productname">PostgreSQL</span> peut combiner
   plusieurs index (y compris plusieurs utilisations du même index) pour gérer
   les cas qui ne peuvent pas être résolus par des parcours d'index
   simples. Le système peut former des conditions <code class="literal">AND</code>
   et <code class="literal">OR</code> sur plusieurs parcours d'index. Par exemple,
   une requête comme <code class="literal">WHERE x = 42 OR x = 47 OR x = 53 OR x = 99</code>
   peut être divisée en quatre parcours distincts d'un index sur
   <code class="literal">x</code>, chaque parcours utilisant une des clauses de la requête. Les
   résultats de ces parcours sont alors assemblés par OR pour produire le
   résultat. Autre exemple, s'il existe des index séparés sur
   <code class="literal">x</code> et <code class="literal">y</code>, une résolution possible d'une requête
   comme <code class="literal">WHERE x = 5 AND y = 6</code> consiste à utiliser chaque index avec la
   clause de la requête appropriée et d'assembler les différents résultats
   avec un AND pour identifier les lignes résultantes.
  </p><p>
   Pour combiner plusieurs index, le système parcourt chaque index nécessaire
   et prépare un <em class="firstterm">bitmap</em> en mémoire qui donne l'emplacement des
   lignes de table qui correspondent aux conditions de
   l'index. Les bitmaps sont ensuite assemblés avec des opérateurs AND ou OR
   selon les besoins de la requête. Enfin, les lignes réelles de la table
   sont visitées et renvoyées. Elles sont visitées dans l'ordre physique parce
   c'est ainsi que le bitmap est créé ; cela signifie que l'ordre
   des index originaux est perdu et que, du coup, une étape de tri séparée est
   nécessaire si la requête comprend une clause <code class="literal">ORDER BY</code>. Pour
   cette raison, et parce que chaque parcours d'index supplémentaire ajoute
   un temps additionnel, le planificateur choisit quelques fois d'utiliser un
   parcours d'index simple même si des index supplémentaires sont disponibles
   et peuvent être utilisés.
  </p><p>
   Le nombre de combinaisons d'index possibles croît parallèlement à la
   complexité des applications. Il est alors de la responsabilité du
   développeur de la base de décider des index à fournir. Il est quelques fois
   préférable de créer des index multicolonnes, mais il est parfois préférable
   de créer des index séparés et de s'appuyer sur la fonctionnalité de
   combinaison des index.
  </p><p>
   Par exemple, si la charge inclut un mélange de requêtes qui impliquent
   parfois uniquement la colonne <code class="literal">x</code>, parfois uniquement
   la colonne <code class="literal">y</code> et quelques
   fois les deux colonnes, on peut choisir deux index séparés sur
   <code class="literal">x</code> et <code class="literal">y</code> et s'appuyer sur la combinaison d'index
   pour traiter les requêtes qui utilisent les deux colonnes. On peut aussi
   créer un index multicolonne sur <code class="literal">(x, y)</code>. Cet index est
   typiquement plus efficace que la combinaison d'index pour les requêtes
   impliquant les deux colonnes, mais, comme discuté dans la <a class="xref" href="indexes-multicolumn.html" title="11.3. Index multicolonnes">Section 11.3</a>, il est pratiquement inutile pour les
   requêtes n'impliquant que <code class="literal">y</code>. Il ne peut donc pas être le
   seul index. Une combinaison de l'index multicolonne et d'un index séparé
   sur <code class="literal">y</code> est une solution raisonnable. Pour les requêtes qui
   n'impliquent que <code class="literal">x</code>, l'index multicolonne peut être
   utilisé, bien qu'il soit plus large et donc plus lent qu'un index sur <code class="literal">x</code> seul.
   La dernière alternative consiste à créer les trois index, mais cette
   solution n'est raisonnable que si la table est lue bien plus
   fréquemment qu'elle n'est mise à jour et que les trois types de requêtes sont
   communs. Si un des types de requêtes est bien moins courant que les autres,
   il est préférable de ne créer que les deux index qui
   correspondent le mieux aux types communs.
  </p></div></div></body></html>