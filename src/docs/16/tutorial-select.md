<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2.5. Interroger une table</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes" /><link rel="next" href="tutorial-join.html" title="2.6. Jointures entre les tables" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Interroger une table</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-join.html" title="2.6. Jointures entre les tables">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.4. Remplir une table avec des lignes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.6. Jointures entre les tables</td></tr></table></div><div class="sect1" id="TUTORIAL-SELECT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2.5. Interroger une table <a href="#TUTORIAL-SELECT" class="id_link">#</a></h2></div></div></div><p>
    <a id="id-1.4.4.6.2.1" class="indexterm"></a>
    <a id="id-1.4.4.6.2.2" class="indexterm"></a>

    Pour retrouver les données d'une table, elle est
    <em class="firstterm">interrogée</em>. Une instruction <acronym class="acronym">SQL</acronym>
    <code class="command">SELECT</code> est utilisée pour faire cela. L'instruction est
    divisée en liste de sélection (la partie qui liste les colonnes à
    retourner), une liste de tables (la partie qui liste les tables à partir
    desquelles les données seront retrouvées) et une qualification optionnelle
    (la partie qui spécifie les restrictions). Par exemple, pour retrouver
    toutes les lignes de la table <code class="structname">temps</code>,
    saisissez :
</p><pre class="programlisting">SELECT * FROM temps;</pre><p>
    Ici, <code class="literal">*</code> est un raccourci pour <span class="quote">« <span class="quote">toutes les
    colonnes</span> »</span>.
    <a href="#ftn.id-1.4.4.6.2.10" class="footnote"><sup class="footnote" id="id-1.4.4.6.2.10">[2]</sup></a>
    Donc, le même résultat pourrait être obtenu avec :
</p><pre class="programlisting">SELECT ville, t_basse, t_haute, prcp, date FROM temps;</pre><p>

    Le résultat devrait être ceci :

</p><pre class="screen">     ville     | t_basse | t_haute | prcp |    date
---------------+---------+---------+------+------------
 San Francisco |      46 |   50    | 0.25 | 1994-11-27
 San Francisco |      43 |   57    |    0 | 1994-11-29
 Hayward       |      37 |   54    |      | 1994-11-29
(3 rows)</pre><p>
   </p><p>
    Vous pouvez écrire des expressions, pas seulement des références à de
    simples colonnes, dans la liste de sélection. Par exemple, vous pouvez
    faire :
</p><pre class="programlisting">SELECT ville, (t_haute+t_basse)/2 AS temp_moy, date FROM temps;</pre><p>
    Cela devrait donner :
</p><pre class="screen">     ville     | temp_moy |    date
---------------+----------+------------
 San Francisco |       48 | 1994-11-27
 San Francisco |       50 | 1994-11-29
 Hayward       |       45 | 1994-11-29
(3 rows)</pre><p>
    Notez comment la clause <code class="literal">AS</code> est utilisée pour renommer
    la sortie d'une colonne (cette clause <code class="literal">AS</code> est
    optionnelle).
   </p><p>
    Une requête peut être <span class="quote">« <span class="quote">qualifiée</span> »</span> en ajoutant une clause
    <code class="literal">WHERE</code> qui spécifie les lignes souhaitées. La clause
    <code class="literal">WHERE</code> contient une expression booléenne et seules les
    lignes pour lesquelles l'expression booléenne est vraie sont renvoyées. Les
    opérateurs booléens habituels (<code class="literal">AND</code>,
    <code class="literal">OR</code> et <code class="literal">NOT</code>) sont autorisés dans la
    qualification. Par exemple, ce qui suit recherche le temps à San Francisco
    les jours pluvieux :

</p><pre class="programlisting">SELECT * FROM temps
    WHERE ville = 'San Francisco' AND prcp &gt; 0.0;</pre><p>
    Résultat :
</p><pre class="screen">     ville     | t_basse | t_haute | prcp |    date
---------------+---------+---------+------+------------
 San Francisco |      46 |      50 | 0.25 | 1994-11-27
(1 row)</pre><p>
   </p><p>
    <a id="id-1.4.4.6.5.1" class="indexterm"></a>

    Vous pouvez demander à ce que les résultats d'une requête soient renvoyés
    dans un ordre trié :

</p><pre class="programlisting">SELECT * FROM temps
ORDER BY ville;</pre><p>

</p><pre class="screen"> ville        | t_basse | t_haute | prcp |    date
--------------+---------+---------+------+------------
Hayward       |      37 |      54 |      | 1994-11-29
San Francisco |      43 |      57 |    0 | 1994-11-29
San Francisco |      46 |      50 | 0.25 | 1994-11-27</pre><p>

    Dans cet exemple, l'ordre de tri n'est pas spécifié complètement, donc vous
    pouvez obtenir les lignes San Francisco dans n'importe quel ordre. Mais,
    vous auriez toujours obtenu les résultats affichés ci-dessus si vous aviez
    fait :

</p><pre class="programlisting">SELECT * FROM temps
ORDER BY ville, t_basse;</pre><p>
</p><p>
    <a id="id-1.4.4.6.6.1" class="indexterm"></a>
    <a id="id-1.4.4.6.6.2" class="indexterm"></a>

    Vous pouvez demander que les lignes dupliquées soient supprimées du
    résultat d'une requête :

</p><pre class="programlisting">SELECT DISTINCT ville
    FROM temps;</pre><p>

</p><pre class="screen">     ville
---------------
 Hayward
 San Francisco
(2 rows)</pre><p>

    De nouveau, l'ordre des lignes résultat pourrait varier. Vous pouvez vous
    assurer des résultats cohérents en utilisant <code class="literal">DISTINCT</code>
    et <code class="literal">ORDER BY</code> ensemble :
    <a href="#ftn.id-1.4.4.6.6.7" class="footnote"><sup class="footnote" id="id-1.4.4.6.6.7">[3]</sup></a>

</p><pre class="programlisting">SELECT DISTINCT ville
FROM temps
ORDER BY ville;</pre><p>
   </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.4.4.6.2.10" class="footnote"><p><a href="#id-1.4.4.6.2.10" class="para"><sup class="para">[2] </sup></a>
      Alors que <code class="literal">SELECT *</code> est utile pour des requêtes rapides,
      c'est généralement considéré comme un mauvais style dans un code en
      production, car l'ajout d'une colonne dans la table changerait les
      résultats.
     </p></div><div id="ftn.id-1.4.4.6.6.7" class="footnote"><p><a href="#id-1.4.4.6.6.7" class="para"><sup class="para">[3] </sup></a>
      Dans certains systèmes de bases de données, ceci incluant les anciennes
      versions de <span class="productname">PostgreSQL</span>, l'implémentation de
      <code class="literal">DISTINCT</code> ordonne automatiquement les lignes. Du coup,
      <code class="literal">ORDER BY</code> n'est pas nécessaire. Mais, ceci n'est pas
      requis par le standard SQL et <span class="productname">PostgreSQL</span> ne
      vous garantit pas actuellement que <code class="literal">DISTINCT</code> ordonne
      les lignes.
     </p></div></div></div></div></body></html>