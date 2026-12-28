---
title: "B.5. Spécification POSIX des fuseaux horaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Spécification <acronym class="acronym">POSIX</acronym> des fuseaux horaires</span><div class="supported-versions">Supported Versions: <a href="../18/datetime-posix-timezone-specs.html">18</a> / <a href="../17/datetime-posix-timezone-specs.html">17</a> / <strong>16</strong> / <a href="../15/datetime-posix-timezone-specs.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datetime-config-files.html" title="B.4. Fichiers de configuration date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.4. Fichiers de configuration date/heure</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datetime-posix-timezone-specs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-units-history.html" title="B.6. Histoire des unités">B.6. Histoire des unités <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## B\.5\. Spécification <acronym class="acronym">POSIX</acronym> des fuseaux horaires { id="DATETIME-POSIX-TIMEZONE-SPECS" }

<div class="pgContent"><a id="id-1.11.3.8.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> accepte les fuseaux horaires écrits suivant
   les règles du standard <acronym class="acronym">POSIX</acronym> pour la variable
   d'environnement <code class="varname">TZ</code>. Les spécifications de fuseau horaire
   <acronym class="acronym">POSIX</acronym> sont inadéquates pour gérer la complexité des
   fuseaux horaires du monde, mais il existe parfois des raisons pour les
   utiliser.
  </p><p>
   Une spécification POSIX de fuseau horaire a la forme suivante :
   </p><pre class="synopsis">
<em class="replaceable"><code>STD</code></em> <em class="replaceable"><code>decalage</code></em> [<span class="optional"> <em class="replaceable"><code>DST</code></em> [<span class="optional"> <em class="replaceable"><code>decalage_dst</code></em> </span>] [<span class="optional"> , <em class="replaceable"><code>regle</code></em> </span>] </span>]
   </pre><p>
   (Pour des raisons de lisibilité, nous affichons des espaces entre les
   champs mais les espaces ne doivent pas être utilisés.) Les champs
   correspondent à :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <em class="replaceable"><code>STD</code></em> est l'abréviation de fuseau horaire à
      utiliser.
     </p></li><li class="listitem"><p>
      <em class="replaceable"><code>decalage</code></em> est le décalage de l'heure standard
      par rapport à UTC.
     </p></li><li class="listitem"><p>
      <em class="replaceable"><code>DST</code></em> est l'abréviation de fuseau horaire à
      utiliser pour les changements d'heure. Si ce champ et les suivants sont
      soumis, le fuseau d'horaire utilise un décalage UTC fixé sans règle de
      changement d'heure.
     </p></li><li class="listitem"><p>
      <em class="replaceable"><code>dstoffset</code></em> est le décalage du changement
      d'heure à partir d'UTC. Ce champ est typiquement omis parce qu'il vaut
      par défaut une heure de moins que <em class="replaceable"><code>decalage</code></em>
      par rapport à l'heure standard, ce qui est généralement la bonne valeur.
     </p></li><li class="listitem"><p>
      <em class="replaceable"><code>rule</code></em> définit la règle pour quand le
      changement d'heure est en effet, comme décrit ci-dessous.
     </p></li></ul></div><p>
  </p><p>
   Dans cette syntaxe, une abréviation de fuseau horaire peut être une chaîne
   de lettres, tel que <code class="literal">EST</code>, ou une chaîne arbitraire
   entourée par des crochets, tel que <code class="literal">&lt;UTC-05&gt;</code>. Notez
   que les abréviations de fuseau horaire sont seulement utilisées pour
   l'affichage, et même seulement pour certains formats de sortie. Les
   abréviations de fuseaux horaires reconnus dans une entrée d'un champ de
   type timestamp sont expliquées dans <a class="xref" href="datetime-config-files.html" title="B.4. Fichiers de configuration date/heure">Section B.4</a>.
  </p><p>
   Les champs de décalage spécifient les heures et, en option, les minutes et
   secondes, de différence par rapport à UTC. Ils ont comme format
   <em class="replaceable"><code>hh</code></em>[<span class="optional"><code class="literal">:</code><em class="replaceable"><code>mm</code></em>[<span class="optional"><code class="literal">:</code><em class="replaceable"><code>ss</code></em></span>]</span>]
   avec un option un signe au début (<code class="literal">+</code> ou
   <code class="literal">-</code>). Le signe positif est utilisé pour les fuseaux
   horaires à l'<span class="emphasis"><em>ouest</em></span> de Greenwich. (Notez que c'est
   l'inverse de la convention prise par l'ISO-8601 utilisée ailleurs dans
   <span class="productname">PostgreSQL</span>.) <em class="replaceable"><code>hh</code></em> peut avoir un
   ou deux chiffres ; <em class="replaceable"><code>mm</code></em> et
   <em class="replaceable"><code>ss</code></em> (s'ils sont utilisées) doivent en avoir deux.
  </p><p>
   La <em class="replaceable"><code>règle</code></em> de transition de changement d'heure
   doit avoir le format
   </p><pre class="synopsis">
<em class="replaceable"><code>dstdate</code></em> [<span class="optional"> <code class="literal">/</code> <em class="replaceable"><code>dsttime</code></em> </span>] <code class="literal">,</code> <em class="replaceable"><code>stddate</code></em> [<span class="optional"> <code class="literal">/</code> <em class="replaceable"><code>stdtime</code></em> </span>]
   </pre><p>

   (Comme précédemment, les espaces ne doivent pas être inclus en pratique.)
   Les champs <em class="replaceable"><code>dstdate</code></em> et
   <em class="replaceable"><code>dsttime</code></em> définissent quand le changement d'heure
   commence alors que <em class="replaceable"><code>stddate</code></em> et
   <em class="replaceable"><code>stdtime</code></em> définissent quand l'heure standard
   commence. (Dans certains cas, notamment dans les régions au sud de
   l'équateur, le premier peut être plus tard dans l'année que le deuxième.)
   Les champs date doivent avoir un des formats suivants :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>n</code></em></span></dt><dd><p>
       Un entier dénote un jour de l'année, en comptant à partir de zéro et
       jusqu'à 364 ou 365 (ce dernier pour les années bissextiles).
      </p></dd><dt><span class="term"><code class="literal">J</code><em class="replaceable"><code>n</code></em></span></dt><dd><p>
       Dans ce format, <em class="replaceable"><code>n</code></em> va de 1 à 365,
       et le 29 février n'est pas compté même dans le cas d'une année
       bissextile. (Donc, une transition survenant le 29 février ne peut
       pas être décrite de cette façon. Néanmoins, les jours après février
       ont le même numéro qu'il s'agisse d'une année bissextile ou pas,
       donc cette forme est généralement plus utile que la forme entière
       standard pour les transitions sur des dates fixées.)
      </p></dd><dt><span class="term"><code class="literal">M</code><em class="replaceable"><code>m</code></em><code class="literal">.</code><em class="replaceable"><code>n</code></em><code class="literal">.</code><em class="replaceable"><code>d</code></em></span></dt><dd><p>
       Ce format spécifie une transition qui se produit toujours au cours du
       même mois et le même jour de la semaine. <em class="replaceable"><code>m</code></em>
       identifie le mois, de 1 à 12. <em class="replaceable"><code>n</code></em> précise la
       <em class="replaceable"><code>n</code></em>ième occurrence du jour de la semaine
       identifié par <em class="replaceable"><code>d</code></em>. <em class="replaceable"><code>n</code></em>
       est un nombre entre 1 et 4, ou 5 signifiant la dernière occurrence de ce
       jour de la semaine dans le mois (qui peut être le 4ème ou 5ème).
       <em class="replaceable"><code>d</code></em> est un nombre entre 0 et 6, avec 0 indiquant
       dimanche.
       Par exemple, <code class="literal">M3.2.0</code> signifie <span class="quote">« <span class="quote">le deuxième
       dimanche de mars</span> »</span>.
      </p></dd></dl></div><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le format <code class="literal">M</code> est suffisant pour décrire les lois de
    transition de changement d'heure les plus communes. Mais notez qu'aucune
    de ces variantes ne peut gérer les changements d'heure, donc en pratique,
    les données historiques stockées pour les fuseaux horaires nommés (dans la
    base de données IANA des fuseaux horaires) est nécessaire pour interpréter
    correctement les anciennes dates et heures.
   </p></div><p>
   Les champs heure dans une règle de transition ont le même format que les
   champs de décalage décrits précédemment, sauf qu'elles ne peuvent pas
   contenir de signes. Ils définissent l'heure locale actuelle à laquelle le
   changement survient. En cas d'omission, la valeur par défaut est
   <code class="literal">02:00:00</code>.
  </p><p>
   Si une abréviation de changement d'heure est donné par que le champ
   <em class="replaceable"><code>rule</code></em> de la transition est omis, le comportement
   de remplacement est d'utiliser la règle <code class="literal">M3.2.0,M11.1.0</code>,
   qui correspond à la pratique des États-Unis de 2020 (c'est-à-dire practice
   as of 2020 (that is, avancer au deuxième dimanche de Mars, retour au
   premier dimanche de novembre, les deux transitions se produisant à 2 heures
   du matin, heure courante). Notez que cette règle ne donne pas les bonnes
   dates de transition pour les États-Unis pour les années antérieures à 2007.
  </p><p>
   Comme exemple, <code class="literal">CET-1CEST,M3.5.0,M10.5.0/3</code> décrit la
   pratique de changement d'heure actuel (en 2020) à Paris. Cette
   spécification indique que l'heure standard a l'abréviation
   <code class="literal">CET</code> et est une heure avant (est) UTC ; le
   changement d'heure a pour abréviation <code class="literal">CEST</code> et est
   implicitement deux heures avant TC ; le DST commence le dernier
   dimanche de mars à 2 heures du matin, fuseau CET, et termine le dernier
   dimanche d'octobre à 3 heures du matin, fuseau CEST.
  </p><p>
   Les quatre noms de fuseau horaire <code class="literal">EST5EDT</code>,
   <code class="literal">CST6CDT</code>, <code class="literal">MST7MDT</code> et
   <code class="literal">PST8PDT</code> ressemblent beaucoup à des spécifications POSIX
   de fuseaux. Néanmoins, ils sont en fait traités comme des fuseaux horaires
   nommés parce que, pour des raisons historiques, il existe des fichiers avec
   ces noms dans la base de données IANA des fuseaux horaires. L'implication
   réelle de ceci est que ces noms de fuseaux horaires produiront des
   transactions valides historiques pour les changements d'heure, même quand
   une spécification POSIX pure ne le ferait pas.
  </p><p>
   Il est nécessaire de faire attention au fait qu'il est facile de mal
   orthographier une spécification POSIX de fuseau horaire car il n'y a pas de
   vérification sur le côté raisonnable des abréviations. Par exemple,
   <code class="literal">SET TIMEZONE TO FOOBAR0</code> fonctionnera, laissant le
   système utiliser réellement une abréviation spéciale pour UTC.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datetime-config-files.html" title="B.4. Fichiers de configuration date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> B.4. Fichiers de configuration date/heure</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datetime-appendix.html" title="Annexe B. Support de date/heure"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datetime-posix-timezone-specs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datetime-units-history.html" title="B.6. Histoire des unités">B.6. Histoire des unités <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datetime-posix-timezone-specs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datetime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
