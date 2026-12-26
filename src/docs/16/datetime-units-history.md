<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>B.6. Histoire des unités</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires" /><link rel="next" href="datetime-julian-dates.html" title="B.7. Dates Julien" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Histoire des unités</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datetime-appendix.html" title="Annexe B. Support de date/heure">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datetime-julian-dates.html" title="B.7. Dates Julien">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">B.5. Spécification <acronym class="acronym">POSIX</acronym> des fuseaux horaires </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> B.7. Dates Julien</td></tr></table></div><div class="sect1" id="DATETIME-UNITS-HISTORY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">B.6. Histoire des unités <a href="#DATETIME-UNITS-HISTORY" class="id_link">#</a></h2></div></div></div><a id="id-1.11.3.9.2" class="indexterm"></a><p>
   Le standard SQL précise que à l'intérieur de la définition d'un
   <span class="quote">« <span class="quote">litéral datetime</span> »</span>, les <span class="quote">« <span class="quote">valeurs datetime</span> »</span>
   sont contraintes par les règles naturelles des dates et heures suivant
   le calendrier Grégorien.
   <span class="productname">PostgreSQL</span> suit le standard SQL en comptant les
   dates exclusivement dans le calendrier Grégorien, même pour les années
   datant d'avant l'apparition de ce calendrier. La règle est connue sous le
   nom (anglais) de <em class="firstterm">proleptic Gregorian calendar</em>.
  </p><p>
   Le calendrier Julien a été introduit par Julius Caesar en -45. Il était
   couramment utilisé dans le monde occidental jusqu'en l'an 1582, date à
   laquelle des pays ont commencé à se convertir au
   calendrier Grégorien.  Dans le calendrier Julien, l'année tropicale est
   arrondie à 365 jours 1/4, soit 365,25 jours. Cela conduit à une erreur
   de l'ordre d'un jour tous les 128 ans.
  </p><p>
   L'erreur grandissante du calendrier poussa le Pape
   Grégoire XIII a réformé le calendrier en accord avec les
   instructions du Concile de Trent.
   Dans le calendrier Grégorien, l'année tropicale est arrondie à
   365 + 97/400 jours, soit 365,2425 jours. Il faut donc à peu près 3300
   ans pour que l'année tropicale subissent un décalage d'un an dans le
   calendrier Grégorien.
  </p><p>
   L'arrondi 365+97/400 est obtenu à l'aide de 97 années bissextiles
   tous les 400 ans. Les règles suivantes sont utilisées :

   </p><table border="0" summary="Simple list" class="simplelist"><tr><td>
     toute année divisible par 4 est bissextile ;
    </td></tr><tr><td>
     cependant, toute année divisible par 100 n'est pas bissextile ;
    </td></tr><tr><td>
     cependant, toute années divisible par 400 est bissextile.
    </td></tr></table><p>

   1700, 1800, 1900, 2100 et 2200 ne sont donc pas des années bissextiles.
   1600, 2000 et 2400 si.

   Par opposition, dans l'ancien calendrier Julien, toutes les années
   divisibles par 4 sont bissextiles.
  </p><p>
   En février 1582, le pape décrèta que 10 jours devaient être
   supprimés du mois d'octobre 1582, le 15 octobre devant ainsi arriver après
   le 4 octobre.
   Cela a été appliqué en Italie, Pologne, Portugal et Espagne. Les autres pays
   catholiques ont suivi peu après, mais les pays protestants ont été plus
   rétifs et les contrées orthodoxes grèques n'ont pas effectué le changement
   avant le début du 20ème siècle.

   La réforme a été appliquée par la Grande Bretagne et ses colonies (y compris
   les actuels Etats-Unis) en 1752.
   Donc le 2 septembre 1752 a été suivi du 14 septembre 1752.

   C'est pour cela que la commande <code class="command">cal</code> produit
   la sortie suivante :

   </p><pre class="screen">$ <strong class="userinput"><code>cal 9 1752</code></strong>
   septembre 1752
di lu ma me je ve sa
       1  2 14 15 16
17 18 19 20 21 22 23
24 25 26 27 28 29 30</pre><p>
  </p><p>
   Bien sûr, ce calendrier est seulement valide pour la Grande-Bretagne et
   ses colonies. Comme il serait difficile d'essayer de tracer les calendriers
   réels utilisés dans les différents endroits géographiques à différentes
   époques, <span class="productname">PostgreSQL</span> n'essaie pas de le faire, et
   suit les règles du calendrier Grégorien pour toutes les dates, même si cette
   méthode n'est pas vraie historiquement.
    </p><p>
   Divers calendriers ont été développés dans différentes parties du monde,
   la plupart précède le système Grégorien.

   Par exemple,
   les débuts du calendrier chinois peuvent être évalués aux alentours du 14ème
   siècle avant J.-C. La légende veut que l'empereur Huangdi inventa le
   calendrier en 2637 avant J.-C.

   La République de Chine utilise le calendrier Grégorien pour les besoins
   civils. Le calendrier chinois est utilisé pour déterminer les festivals.
  </p></div></div></body></html>