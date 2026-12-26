<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2.9. Suppressions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-update.html" title="2.8. Mises à jour" /><link rel="next" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Suppressions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-update.html" title="2.8. Mises à jour">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.8. Mises à jour </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 3. Fonctionnalités avancées</td></tr></table></div><div class="sect1" id="TUTORIAL-DELETE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2.9. Suppressions <a href="#TUTORIAL-DELETE" class="id_link">#</a></h2></div></div></div><a id="id-1.4.4.10.2" class="indexterm"></a><p>
    Les lignes peuvent être supprimées de la table avec la commande
    <code class="command">DELETE</code>. Supposez que vous ne soyez plus intéressé par le
    temps de Hayward. Vous pouvez faire ce qui suit pour supprimer ses lignes
    de la table :
</p><pre class="programlisting">DELETE FROM temps WHERE ville = 'Hayward';</pre><p>

    Toutes les entrées de temps pour Hayward sont supprimées.

</p><pre class="programlisting">SELECT * FROM temps;</pre><p>

</p><pre class="screen">     ville     | t_basse | t_haute | prcp |    date
---------------+---------+---------+------+------------
 San Francisco |      46 |      50 | 0.25 | 1994-11-27
 San Francisco |      41 |      55 |    0 | 1994-11-29
(2 rows)</pre><p>
   </p><p>
    Faire très attention aux instructions de la forme
</p><pre class="synopsis">DELETE FROM <em class="replaceable"><code>nom_table</code></em>;
      </pre><p>

      Sans une qualification, <code class="command">DELETE</code> supprimera
      <span class="emphasis"><em>toutes</em></span> les lignes de la table donnée, la laissant
      vide. Le système le fera sans demander de confirmation !
     </p></div></div></body></html>