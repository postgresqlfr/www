<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>B.7. Dates Julien</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datetime-units-history.html" title="B.6. Histoire des unités" /><link rel="next" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Dates Julien</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datetime-units-history.html" title="B.6. Histoire des unités">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datetime-appendix.html" title="Annexe B. Support de date/heure">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">B.6. Histoire des unités </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Annexe C. Mots-clés <acronym class="acronym">SQL</acronym></td></tr></table></div><div class="sect1" id="DATETIME-JULIAN-DATES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">B.7. Dates Julien <a href="#DATETIME-JULIAN-DATES" class="id_link">#</a></h2></div></div></div><a id="id-1.11.3.10.2" class="indexterm"></a><p>
   Le système de <em class="firstterm">dates Julien</em> est une méthode pour
   numéroter les jours. Il n'a pas de relation avec le calendrier Julien,
   malgré la similarité du nom.
   Le système de date Julien a été inventé par le précepteur
   français Joseph Justus Scaliger (1540–1609) et tient probablement son nom
   du père de Scaliger, le précepteur italien Julius Caesar Scaliger
   (1484–1558).
  </p><p>
   Dans le système de date Julien, chaque jour est un nombre
   séquentiel, commençant à partir de JD 0, appelé quelque fois
   <span class="emphasis"><em>la</em></span> date Julien. JD 0 correspond au 1er janvier
   4713 avant JC dans le calendrier Julien, ou au 24 novembre 4714 avant JC
   dans le calendrier grégorien. Le comptage de la date Julien est le plus
   souvent utilisé par les astronomes pour donner un nom à leurs observations,
   et du coup une date part de midi UTC jusqu'au prochain midi UTC, plutôt que
   de minuit à minuit : JD 0 désigne les 24 heures de midi UTC le 24
   novembre 4714 avant JC au 25 novembre 4714 avant JC à minuit.
  </p><p>
   Bien que <span class="productname">PostgreSQL</span> accepte la saisie et
   l'affichage des dates en notation de date Julien (et les utilise aussi pour
   quelques calculs internes de date et heure), il n'utilise pas le compte
   des dates de midi à midi. <span class="productname">PostgreSQL</span> traite une
   date Julien comme allant de minuit heure locale à minuit heure locale,
   de la même façon que pour une date normale.
  </p><p>
   Néanmoins, cette définition fournit une méthode pour obtenir la définition
   astronomique quand vous en avez besoin : faites le calcul dans le
   fuseau horaire <code class="literal">UTC+12</code>. Par exemple,
</p><pre class="programlisting">
=&gt; SELECT extract(julian from '2021-06-23 7:00:00-04'::timestamptz at time zone 'UTC+12');
           extract
------------------------------
 2459388.95833333333333333333
(1 row)
=&gt; SELECT extract(julian from '2021-06-23 8:00:00-04'::timestamptz at time zone 'UTC+12');
               extract
--------------------------------------
 2459389.0000000000000000000000000000
(1 row)
=&gt; SELECT extract(julian from date '2021-06-23');
 extract
---------
 2459389
(1 row)
</pre><p>
  </p></div></div></body></html>