---
title: "B.6. Histoire des unités"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Histoire des unités</span><div class="supported-versions">Supported Versions: <a href="../18/datetime-units-history.html">18</a> / <a href="../17/datetime-units-history.html">17</a> / <a href="../16/datetime-units-history.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.5. Spécification POSIX des fuseaux horaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/datetime-units-history.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-julian-dates.html" title="B.7. Dates Julien">B.7. Dates Julien <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## B\.6\. Histoire des unités { id="DATETIME-UNITS-HISTORY" }

<div class="pgContent"><a id="id-1.11.3.9.2" class="indexterm"></a><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.5. Spécification POSIX des fuseaux horaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/datetime-units-history.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-julian-dates.html" title="B.7. Dates Julien">B.7. Dates Julien <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/datetime-units-history.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datetime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
