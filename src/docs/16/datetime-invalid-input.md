---
title: "B.2. Gestion des horodatages ambigus ou invalides"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Gestion des horodatages ambigus ou invalides</span><div class="supported-versions">Supported Versions: <a href="../18/datetime-invalid-input.html">18</a> / <a href="../17/datetime-invalid-input.html">17</a> / <strong>16</strong> / <a href="../15/datetime-invalid-input.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datetime-input-rules.html" title="B.1. Interprétation des Date/Heure saisies"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.1. Interprétation des Date/Heure saisies</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datetime-invalid-input.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure">B.3. Mots-clés Date/Heure <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## B\.2\. Gestion des horodatages ambigus ou invalides { id="DATETIME-INVALID-INPUT" }

<div class="pgContent"><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datetime-input-rules.html" title="B.1. Interprétation des Date/Heure saisies"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.1. Interprétation des Date/Heure saisies</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datetime-invalid-input.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure">B.3. Mots-clés Date/Heure <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datetime-invalid-input.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datetime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
