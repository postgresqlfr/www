<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>B.2. Gestion des horodatages ambigus ou invalides</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datetime-input-rules.html" title="B.1. Interprétation des Date/Heure saisies" /><link rel="next" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Gestion des horodatages ambigus ou invalides</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datetime-input-rules.html" title="B.1. Interprétation des Date/Heure saisies">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datetime-appendix.html" title="Annexe B. Support de date/heure">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">B.1. Interprétation des Date/Heure saisies </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> B.3. Mots-clés Date/Heure</td></tr></table></div><div class="sect1" id="DATETIME-INVALID-INPUT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">B.2. Gestion des horodatages ambigus ou invalides <a href="#DATETIME-INVALID-INPUT" class="id_link">#</a></h2></div></div></div><p>
   D'ordinaire, si une chaîne date/heure est syntaxiquement valide mais
   contient des valeurs de champs hors de l'intervalle, une erreur sera
   renvoyée. Par exemple, une entrée indiquant le 31 février sera rejetée.
  </p><p>
   Lors d'un changement d'heure, il est possible qu'une chaîne apparemment
   valide représente un horodatage inexistant ou ambigu. Ce genre de cas n'est
   pas rejeté. L'ambiguité est résolue en déterminant le décalage UTC à
   appliquer. Par exemple, supposons que le paramètre
   <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE">TimeZone</a> est configuré à
   <code class="literal">America/New_York</code> :
   </p><pre class="programlisting">
=&gt; SELECT '2018-03-11 02:30'::timestamptz;
      timestamptz
------------------------
 2018-03-11 03:30:00-04
(1 row)
   </pre><p>
   Comme ce jour était une transition vers l'avant pour ce fuseau horaire,
   l'heure 2:30AM n'existe pas ; les horloges passent directement de 2h
   à 3h EDT. <span class="productname">PostgreSQL</span> interprète l'heure donnée
   comme s'il s'agissait de l'heure standard (UTC-5), qui se décline donc en
   3:30 EDT (UTC-4).
  </p><p>
   De la même façon, prenons en considération ce comportement lors d'une
   transition en arrière :
   </p><pre class="programlisting">
=&gt; SELECT '2018-11-04 01:30'::timestamptz;
      timestamptz
------------------------
 2018-11-04 01:30:00-05
(1 row)
   </pre><p>
   À cette date, il existe deux interprétations possibles de 1:30AM ;
   soit 1:30AM EDT, soit une heure après la transition, 1:30AM EST.
   De nouveau, <span class="productname">PostgreSQL</span> interprète l'heure donnée
   comme s'il s'agissait de l'heure standard (UTC-5). Nous pouvons forcer
   l'autre interprétation en spécifiant le temps et sa règle de conversion :
   </p><pre class="programlisting">
=&gt; SELECT '2018-11-04 01:30 EDT'::timestamptz;
      timestamptz
------------------------
 2018-11-04 01:30:00-04
(1 row)
   </pre><p>
  </p><p>
   La règle précise qui se trouve appliquée dans de tels cas est qu'un
   horodatage invalide qui semble survenir pendant une transition vers
   l'avant est affecté au décalage UTC qui prévaut dans le fuseau horaire
   juste avant la transition alors qu'un horodatage ambigu qui semble
   survenir pendant une transition vers l'arrière se voit affecté le décalage
   UTC qui prévaut juste après la transition. Dans la plupart des fuseaux
   horaires, ceci est équivalent à dire que <span class="quote">« <span class="quote">l'interprétation du temps
    standard est préféré lorsqu'il y a un doute</span> »</span>.
  </p><p>
   Dans tous les cas, le décalage UTC associé à un horodatage peut être
   spécifié explicitement, en utilisant soit un décalage numérique UTC ou une
   abréviation de fuseau horaire correspondant au décalage UTC fixé. La règle
   donnée s'applique seulement si nécessaire pour convertir un décalage UTC
   pour un fuseau horaire pour lequel le décalage varie.
  </p></div></div></body></html>