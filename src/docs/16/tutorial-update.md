<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2.8. Mises à jour</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-agg.html" title="2.7. Fonctions d'agrégat" /><link rel="next" href="tutorial-delete.html" title="2.9. Suppressions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Mises à jour</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-agg.html" title="2.7. Fonctions d'agrégat">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-delete.html" title="2.9. Suppressions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.7. Fonctions d'agrégat </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.9. Suppressions</td></tr></table></div><div class="sect1" id="TUTORIAL-UPDATE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2.8. Mises à jour <a href="#TUTORIAL-UPDATE" class="id_link">#</a></h2></div></div></div><a id="id-1.4.4.9.2" class="indexterm"></a><p>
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
   </p></div></div></body></html>