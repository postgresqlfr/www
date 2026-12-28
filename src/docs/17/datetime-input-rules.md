---
title: "B.1. Interprétation des Date/Heure saisies"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Interprétation des Date/Heure saisies</span><div class="supported-versions">Supported Versions: <a href="../18/datetime-input-rules.html">18</a> / <strong>17</strong> / <a href="../16/datetime-input-rules.html">16</a> / <a href="../15/datetime-input-rules.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Annexe B. Support de date/heure</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/datetime-input-rules.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-invalid-input.html" title="B.2. Gestion des horodatages ambigus ou invalides">B.2. Gestion des horodatages ambigus ou invalides <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## B\.1\. Interprétation des Date/Heure saisies { id="DATETIME-INPUT-RULES" }

<div class="pgContent"><p>
   Les chaînes en entrée de type date/heure sont décodées en utilisant le
   processus suivant.
  </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
     Diviser la chaîne saisie en lexèmes et catégoriser les lexèmes en
     chaînes, heures, fuseaux horaires et nombres.
    </p><ol type="a" class="substeps"><li class="step"><p>
       Si le lexème numérique contient un double-point (<code class="literal">:</code>),
       c'est une chaîne de type heure. On inclut tous les chiffres et
       double-points qui suivent.
      </p></li><li class="step"><p>
       Si le lexème numérique contient un tiret (<code class="literal">-</code>), une
       barre oblique (<code class="literal">/</code>) ou au moins deux points
       (<code class="literal">.</code>), c'est une chaîne de type date qui contient peut-être
       un mois sous forme textuelle. Si un lexème de date a déjà été reconnu, il
       est alors interprété comme un nom de fuseau horaire
       (par exemple <code class="literal">America/New_York</code>).
      </p></li><li class="step"><p>
       Si le lexème n'est que numérique alors il s'agit soit d'un champ simple
       soit d'une date concaténée ISO 8601 (<code class="literal">19990113</code> pour
       le 13 janvier 1999, par exemple) ou d'une heure concaténée ISO 8601
       (<code class="literal">141516</code> pour 14:15:16, par exemple).
      </p></li><li class="step"><p>
       Si le lexème débute par le signe plus (<code class="literal">+</code>) ou le
       signe  moins (<code class="literal">-</code>), alors il s'agit soit d'un fuseau horaire numérique,
       soit d'un champ spécial.
      </p></li></ol></li><li class="step"><p>
     Si le lexème est une chaîne texte alphabétique, le comparer avec les
     différentes chaînes possibles :
    </p><ol type="a" class="substeps"><li class="step"><p>
       Vérifier si le jeton correspond à une abréviation connue d'un fuseau
       horaire. Ces abréviations sont fournies par le fichier de configuration
       décrit dans <a class="xref" href="datetime-config-files.html" title="B.4. Fichiers de configuration date/heure">Section B.4</a>.
      </p></li><li class="step"><p>
       S'il n'est pas trouvé, rechercher dans la table interne
       pour vérifier si le lexème est une chaîne spéciale
       (<code class="literal">today</code>, par exemple),
       un jour (<code class="literal">Thursday</code>, par exemple),
       un mois (<code class="literal">January</code>, par exemple),
       ou du bruit (<code class="literal">at</code>, <code class="literal">on</code>, par exemple).
      </p></li><li class="step"><p>
       Si le lexème n'est toujours pas trouvé, une erreur est levée.
      </p></li></ol></li><li class="step"><p>
     Lorsque le lexème est un nombre ou un champ de nombre :
    </p><ol type="a" class="substeps"><li class="step"><p>
       S'il y a huit ou six chiffres,
       et qu'aucun autre champ date n'a été lu, alors il est interprété comme
       une <span class="quote">« <span class="quote">date concaténée</span> »</span> (<code class="literal">19990118</code> ou
       <code class="literal">990118</code>, par exemple).
       L'interprétation est <code class="literal">AAAAMMJJ</code> ou <code class="literal">AAMMJJ</code>.
      </p></li><li class="step"><p>
       Si le lexème est composé de trois chiffres
       et qu'une année est déjà lue, alors il est interprété comme un jour de l'année.
      </p></li><li class="step"><p>
       Si quatre ou six chiffres et une année sont déjà lus, alors il est
       interprété comme une heure (<code class="literal">HHMM</code> ou <code class="literal">HHMMSS</code>).
      </p></li><li class="step"><p>
       Si le lexème est composé de trois chiffres ou plus et qu'aucun champ
       date n'a été trouvé, il est interprété
       comme une année (cela impose l'ordre aa-mm-jj des champs dates restants).
      </p></li><li class="step"><p>
       Dans tous les autres cas, le champ date est supposé suivre l'ordre
       imposé par le paramètre
       <code class="varname">datestyle</code> : mm-jj-aa, jj-mm-aa, ou aa-mm-jj.
       Si un champ jour ou mois est en dehors des limites, une erreur est
       levée.
      </p></li></ol></li><li class="step"><p>
     Si BC est indiqué, le signe de l'année est inversé et un est ajouté pour
     le stockage interne.  (Il n'y a pas d'année zéro dans le calendrier Grégorien,
     alors numériquement 1 BC devient l'année zéro.)
    </p></li><li class="step"><p>
     Si BC n'est pas indiqué et que le champ année est composé de deux chiffres, alors
     l'année est ajustée à quatre chiffres. Si le champ vaut moins que 70,
     alors on ajoute 2000, sinon 1900.

     </p><div class="tip"><h3 class="title">Astuce</h3><p>
       Les années du calendrier Grégorien AD 1–99 peuvent être saisies avec 4
       chiffres, deux zéros en tête (<code class="literal">0099</code> pour
       AD 99, par exemple).
      </p></div><p>
    </p></li></ol></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Annexe B. Support de date/heure</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/datetime-input-rules.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-invalid-input.html" title="B.2. Gestion des horodatages ambigus ou invalides">B.2. Gestion des horodatages ambigus ou invalides <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/datetime-input-rules.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datetime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
