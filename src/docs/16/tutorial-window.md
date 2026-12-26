<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>3.5. Fonctions de fenêtrage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-transactions.html" title="3.4. Transactions" /><link rel="next" href="tutorial-inheritance.html" title="3.6. Héritage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-advanced.html">Fonctionnalités avancées</a></span> » <span class="breadcrumb-node">Fonctions de fenêtrage</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-transactions.html" title="3.4. Transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-inheritance.html" title="3.6. Héritage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">3.4. Transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 3.6. Héritage</td></tr></table></div><div class="sect1" id="TUTORIAL-WINDOW"><div class="titlepage"><div><div><h2 class="title" style="clear: both">3.5. Fonctions de fenêtrage <a href="#TUTORIAL-WINDOW" class="id_link">#</a></h2></div></div></div><a id="id-1.4.5.6.2" class="indexterm"></a><p>
    Une <em class="firstterm">fonction de fenêtrage</em> effectue un calcul sur un
    jeu d'enregistrements liés d'une certaine façon à l'enregistrement courant.
    On peut les rapprocher des calculs réalisables par une fonction d'agrégat.
    Cependant, les fonctions de fenêtrage n'entraînent pas le regroupement des
    enregistrements traités en un seul, comme le ferait l'appel à une fonction
    d'agrégation standard.  À la place, chaque enregistrement garde son
    identité propre. En coulisse, la fonction de fenêtrage est capable
    d'accéder à d'autres enregistrements que l'enregistrement courant du
    résultat de la requête.
   </p><p>
    Voici un exemple permettant de comparer le salaire d'un employé avec le
    salaire moyen de sa division :

</p><pre class="programlisting">
SELECT nomdep, noemp, salaire, avg(salaire) OVER (PARTITION BY nomdep) FROM salaireemp;
   </pre><p>

   </p><pre class="screen">
  nomdep   | noemp | salaire |          avg
-----------+-------+---------+-----------------------
 develop   |    11 |   5200  | 5020.0000000000000000
 develop   |     7 |   4200  | 5020.0000000000000000
 develop   |     9 |   4500  | 5020.0000000000000000
 develop   |     8 |   6000  | 5020.0000000000000000
 develop   |    10 |   5200  | 5020.0000000000000000
 personnel |     5 |   3500  | 3700.0000000000000000
 personnel |     2 |   3900  | 3700.0000000000000000
 ventes    |     3 |   4800  | 4866.6666666666666667
 ventes    |     1 |   5000  | 4866.6666666666666667
 ventes    |     4 |   4800  | 4866.6666666666666667
(10 rows)
   </pre><p>

   Les trois premières colonnes viennent directement de la table
   <code class="structname">salaireemp</code>, et il y a une ligne de sortie pour
   chaque ligne de la table. La quatrième colonne représente une moyenne
   calculée sur tous les enregistrements de la table qui ont la même valeur de
   <code class="structfield">nomdep</code> que la ligne courante. (Il s'agit
   effectivement de la même fonction que la fonction d'agrégat classique
   <code class="function">avg</code>, mais la clause <code class="literal">OVER</code> entraîne
   son exécution en tant que fonction de fenêtrage et son calcul sur la
   fenêtre.)
  </p><p>
   Un appel à une fonction de fenêtrage contient toujours une clause
   <code class="literal">OVER</code> qui suit immédiatement le nom et les arguments de
   la fonction. C'est ce qui permet de la distinguer syntaxiquement d'une
   fonction simple ou d'une fonction d'agrégat. La clause
   <code class="literal">OVER</code> détermine précisément comment les lignes de la
   requête sont éclatées pour être traitées par la fonction de fenêtrage. La
   clause <code class="literal">PARTITION BY</code> contenue dans
   <code class="literal">OVER</code> divise les enregistrements en
   groupes, ou partitions, qui partagent les mêmes valeurs pour la (les)
   expression(s) contenue(s) dans la clause <code class="literal">PARTITION BY</code>.
   Pour chaque enregistrement, la fonction de fenêtrage est calculée sur les
   enregistrements qui se retrouvent dans la même partition que
   l'enregistrement courant.
  </p><p>
   Vous pouvez aussi contrôler l'ordre dans lequel les lignes sont traitées
   par les fonctions de fenêtrage en utilisant la clause <code class="literal">ORDER
    BY</code> à l'intérieur de la clause <code class="literal">OVER</code> (la
   partition traitée par le <code class="literal">ORDER BY</code> n'a de plus pas besoin
   de correspondre à l'ordre dans lequel les lignes seront affichées). Voici
   un exemple :

   </p><pre class="programlisting">
SELECT nomdep, noemp, salaire,
       rank() OVER (PARTITION BY nomdep ORDER BY salaire DESC)
FROM salaireemp;
   </pre><p>

   </p><pre class="screen">
  nomdep   | noemp | salaire| rank
-----------+-------+--------+------
 develop   |     8 |   6000 |    1
 develop   |    10 |   5200 |    2
 develop   |    11 |   5200 |    2
 develop   |     9 |   4500 |    4
 develop   |     7 |   4200 |    5
 personnel |     2 |   3900 |    1
 personnel |     5 |   3500 |    2
 ventes    |     1 |   5000 |    1
 ventes    |     4 |   4800 |    2
 ventes    |     3 |   4800 |    2
(10 rows)
   </pre><p>

   On remarque que la fonction <code class="function">rank</code> produit un rang
   numérique pour chaque valeur <code class="literal">ORDER BY</code> distincte dans la
   partition de la ligne courante, en utilisant l'ordre défini par la clause
   <code class="literal">ORDER BY</code>.  <code class="function">rank</code> n'a pas besoin de
   paramètre explicite, puisque son comportement est entièrement déterminé par
   la clause <code class="literal">OVER</code>.
  </p><p>
   Les lignes prises en compte par une fonction de fenêtrage sont celles de la
   table virtuelle produite par la clause <code class="literal">FROM</code> de la
   requête filtrée par ses clauses <code class="literal">WHERE</code>, <code class="literal">GROUP
    BY</code> et <code class="literal">HAVING</code>, s'il y en a. Par exemple, une
   ligne rejetée parce qu'elle ne satisfait pas à la condition
   <code class="literal">WHERE</code> n'est vue par aucune fonction de fenêtrage. Une
   requête peut contenir plusieurs de ces fonctions de fenêtrage qui découpent
   les données de façons différentes, par le biais de clauses
   <code class="literal">OVER</code> différentes, mais elles travaillent toutes sur le
   même jeu d'enregistrements, défini par cette table virtuelle.
  </p><p>
   <code class="literal">ORDER BY</code> peut être omis lorsque l'ordre des
   enregistrements est sans importance. Il est aussi possible d'omettre
   <code class="literal">PARTITION BY</code>, auquel cas il n'y a qu'une seule
   partition, contenant tous les enregistrements.
  </p><p>
   Il y a un autre concept important associé aux fonctions de fenêtrage :
   pour chaque enregistrement, il existe un jeu d'enregistrements dans sa
   partition appelé son <em class="firstterm">window frame</em> (cadre de fenêtre).
   Certaines fonctions de fenêtrage travaillent uniquement
   sur les enregistrements du <span class="foreignphrase"><em class="foreignphrase">window frame</em></span>,
   plutôt que sur l'ensemble de la partition. Par défaut, si on a précisé une
   clause <code class="literal">ORDER BY</code>, la <span class="foreignphrase"><em class="foreignphrase">window
    frame</em></span> contient tous les enregistrements du début de la
   partition jusqu'à l'enregistrement courant, ainsi que tous les
   enregistrements suivants qui sont égaux à l'enregistrement courant au sens
   de la clause <code class="literal">ORDER BY</code>. Quand <code class="literal">ORDER BY</code>
   est omis, la <span class="foreignphrase"><em class="foreignphrase">window frame</em></span> par défaut
   contient tous les enregistrements de la partition.
   <a href="#ftn.id-1.4.5.6.9.8" class="footnote"><sup class="footnote" id="id-1.4.5.6.9.8">[5]</sup></a>
   Voici un exemple utilisant <code class="function">sum</code> :
  </p><pre class="programlisting">
SELECT salaire, sum(salaire) OVER () FROM salaireemp;
  </pre><pre class="screen">
 salaire|  sum
--------+-------
   5200 | 47100
   5000 | 47100
   3500 | 47100
   4800 | 47100
   3900 | 47100
   4200 | 47100
   4500 | 47100
   4800 | 47100
   6000 | 47100
   5200 | 47100
(10 rows)
  </pre><p>
   Dans l'exemple ci-dessus, puisqu'il n'y a pas d'<code class="literal">ORDER BY</code>
   dans la clause <code class="literal">OVER</code>, la <span class="foreignphrase"><em class="foreignphrase">window
    frame</em></span> est égale à la partition ; en d'autres termes,
   chaque somme est calculée sur toute la table, ce qui fait qu'on a le même
   résultat pour chaque ligne du résultat. Mais si on ajoute une clause
   <code class="literal">ORDER BY</code>, on a un résultat très différent :
  </p><pre class="programlisting">
SELECT salaire, sum(salaire) OVER (ORDER BY salaire) FROM salaireemp;
  </pre><pre class="screen">
 salaire|  sum
--------+-------
   3500 |  3500
   3900 |  7400
   4200 | 11600
   4500 | 16100
   4800 | 25700
   4800 | 25700
   5000 | 30700
   5200 | 41100
   5200 | 41100
   6000 | 47100
(10 rows)
  </pre><p>
   Ici, sum est calculé à partir du premier salaire (c'est-à-dire le plus bas)
   jusqu'au salaire courant, en incluant tous les doublons du salaire courant
   (remarquez les valeurs pour les salaires identiques).
  </p><p>
   Les fonctions window ne sont autorisées que dans la liste
   <code class="literal">SELECT</code> et la clause <code class="literal">ORDER BY</code> de la
   requête. Elles sont interdites ailleurs, comme dans les clauses
   <code class="literal">GROUP BY</code>,<code class="literal">HAVING</code> et
   <code class="literal">WHERE</code>. La raison en est qu'elles sont exécutées après le
   traitement de ces clauses. Par ailleurs, les fonctions de fenêtrage
   s'exécutent après les fonctions d'agrégat classiques. Cela signifie qu'il
   est permis d'inclure une fonction d'agrégat dans les arguments d'une
   fonction de fenêtrage, mais pas l'inverse.
  </p><p>
   S'il y a besoin de filtrer ou de grouper les enregistrements après le
   calcul des fonctions de fenêtrage, une sous-requête peut être utilisée. Par
   exemple :

   </p><pre class="programlisting">
SELECT nomdep, noemp, salaire, date_embauche
FROM
  (SELECT nomdep, noemp, salaire, date_embauche,
          rank() OVER (PARTITION BY nomdep ORDER BY salaire DESC, noemp) AS pos
     FROM salaireemp
  ) AS ss
WHERE pos &lt; 3;
   </pre><p>

   La requête ci-dessus n'affiche que les enregistrements de la requête interne
   ayant un rang inférieur à 3.
  </p><p>
   Quand une requête met en jeu plusieurs fonctions de fenêtrage, il est
   possible d'écrire chacune avec une clause <code class="literal">OVER</code>
   différente, mais cela entraîne des duplications de code et augmente les
   risques d'erreurs si on souhaite le même comportement pour plusieurs
   fonctions de fenêtrage. À la place, chaque comportement de fenêtrage peut
   être associé à un nom dans une clause <code class="literal">WINDOW</code> et ensuite
   être référencé dans <code class="literal">OVER</code>. Par exemple :

   </p><pre class="programlisting">
SELECT sum(salaire) OVER w, avg(salaire) OVER w
  FROM salaireemp
  WINDOW w AS (PARTITION BY nomdep ORDER BY salaire DESC);
   </pre><p>
  </p><p>
   Plus de détails sur les fonctions de fenêtrage sont disponibles dans la
   <a class="xref" href="sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS" title="4.2.8. Appels de fonction de fenêtrage">Section 4.2.8</a>, la <a class="xref" href="functions-window.html" title="9.22. Fonctions de fenêtrage">Section 9.22</a>, la <a class="xref" href="queries-table-expressions.html#QUERIES-WINDOW" title="7.2.5. Traitement de fonctions Window">Section 7.2.5</a> et la
   page de référence <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.4.5.6.9.8" class="footnote"><p><a href="#id-1.4.5.6.9.8" class="para"><sup class="para">[5] </sup></a>
     Il existe des options pour définir la <span class="foreignphrase"><em class="foreignphrase">window
      frame</em></span> autrement, mais ce tutoriel ne les présente pas.
     Voir la <a class="xref" href="sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS" title="4.2.8. Appels de fonction de fenêtrage">Section 4.2.8</a> pour les détails.
    </p></div></div></div></div></body></html>