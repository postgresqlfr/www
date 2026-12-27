---
title: "2.8. Mises à jour"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Mises à jour</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-update.html">18</a> / <a href="../17/tutorial-update.html">17</a> / <a href="../16/tutorial-update.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-agg.html" title="2.7. Fonctions d'agrégat">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-delete.html" title="2.9. Suppressions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.7. Fonctions d'agrégat </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.9. Suppressions</td></tr></table></div></div>

## 2\.8\. Mises à jour { id="TUTORIAL-UPDATE" }

<div class="pgContent"><a id="id-1.4.4.9.2" class="indexterm"></a><p>
    Vous pouvez mettre à jour une ligne existante en utilisant la commande
    <code class="command">UPDATE</code>. Supposez que vous découvrez que les températures
    sont toutes excédentes de deux degrés après le 28 novembre. Vous pouvez
    corriger les données de la façon suivante :

</p><pre class="programlisting">UPDATE temps
    SET t_haute = t_haute - 2,  t_basse = t_basse - 2
    WHERE date &gt; '1994-11-28';</pre><p>
   </p><p>
    Regardez le nouvel état des données :
</p><pre class="programlisting">SELECT * FROM temps;

     ville      | t_basse | t_haute | prcp |    date
----------------+---------+---------+------+------------
 San Francisco  |      46 |      50 | 0.25 | 1994-11-27
 San Francisco  |      41 |      55 |    0 | 1994-11-29
 Hayward        |      35 |      52 |      | 1994-11-29
(3 rows)</pre><p>
   </p></div>
