---
title: "12.5. Analyseurs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Analyseurs</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-parsers.html">18</a> / <strong>17</strong> / <a href="../16/textsearch-parsers.html">16</a> / <a href="../15/textsearch-parsers.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch-features.html" title="12.4. Fonctionnalités supplémentaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.4. Fonctionnalités supplémentaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/textsearch-parsers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-dictionaries.html" title="12.6. Dictionnaires">12.6. Dictionnaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.5\. Analyseurs { id="TEXTSEARCH-PARSERS" }

<div class="pgContent"><p>
   Les analyseurs de recherche plein texte sont responsables du découpage d'un
   document brut en <em class="firstterm">jetons</em> et d'identifier le type des
   jetons. L'ensemble des types possibles est défini par l'analyseur lui-même.
   Notez qu'un analyseur ne modifie pas le texte  --  il identifie les
   limites plausibles des mots. Comme son domaine est limité, il est moins
   important de pouvoir construire des analyseurs personnalisés pour une
   application. Actuellement, <span class="productname">PostgreSQL</span> fournit
   un seul analyseur interne qui s'est révélé utile pour un ensemble varié
   d'applications.
  </p><p>
   L'analyseur interne est nommé <code class="literal">pg_catalog.default</code>.
   Il reconnaît 23 types de jeton, dont la liste est disponible dans
   <a class="xref" href="textsearch-parsers.html#TEXTSEARCH-DEFAULT-PARSER" title="Tableau 12.1. Types de jeton de l'analyseur par défaut">Tableau 12.1</a>.
  </p><div class="table" id="TEXTSEARCH-DEFAULT-PARSER"><p class="title"><strong>Tableau 12.1. Types de jeton de l'analyseur par défaut</strong></p><div class="table-contents"><table class="table" summary="Types de jeton de l'analyseur par défaut" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /></colgroup><thead><tr><th>Alias</th><th>Description</th><th>Exemple</th></tr></thead><tbody><tr><td><code class="literal">asciiword</code></td><td>Mot, toute lettre ASCII</td><td><code class="literal">elephant</code></td></tr><tr><td><code class="literal">word</code></td><td>Mot, toute lettre</td><td><code class="literal">mañana</code></td></tr><tr><td><code class="literal">numword</code></td><td>Mot, lettres et chiffres</td><td><code class="literal">beta1</code></td></tr><tr><td><code class="literal">asciihword</code></td><td>Mot composé, en ASCII</td><td><code class="literal">up-to-date</code></td></tr><tr><td><code class="literal">hword</code></td><td>Mot composé, toutes les lettres</td><td><code class="literal">lógico-matemática</code></td></tr><tr><td><code class="literal">numhword</code></td><td>Mot composé, lettre et chiffre</td><td><code class="literal">postgresql-beta1</code></td></tr><tr><td><code class="literal">hword_asciipart</code></td><td>Partie d'un mot composé, en ASCII</td><td><code class="literal">postgresql</code> dans le contexte <code class="literal">postgresql-beta1</code></td></tr><tr><td><code class="literal">hword_part</code></td><td>Partie d'un mot composé, toutes les lettres</td><td><code class="literal">lógico</code> ou <code class="literal">matemática</code>
       dans le contexte <code class="literal">lógico-matemática</code></td></tr><tr><td><code class="literal">hword_numpart</code></td><td>Partie d'un mot composé, lettres et chiffres</td><td><code class="literal">beta1</code> dans le contexte
       <code class="literal">postgresql-beta1</code></td></tr><tr><td><code class="literal">email</code></td><td>Adresse email</td><td><code class="literal">foo@example.com</code></td></tr><tr><td><code class="literal">protocol</code></td><td>En-tête de protocole</td><td><code class="literal">http://</code></td></tr><tr><td><code class="literal">url</code></td><td>URL</td><td><code class="literal">example.com/stuff/index.html</code></td></tr><tr><td><code class="literal">host</code></td><td>Hôte</td><td><code class="literal">example.com</code></td></tr><tr><td><code class="literal">url_path</code></td><td>Chemin URL</td><td><code class="literal">/stuff/index.html</code>, dans le contexte d'une URL</td></tr><tr><td><code class="literal">file</code></td><td>Fichier ou chemin</td><td><code class="literal">/usr/local/foo.txt</code>, en dehors du contexte d'une URL</td></tr><tr><td><code class="literal">sfloat</code></td><td>Notation scientifique</td><td><code class="literal">-1.234e56</code></td></tr><tr><td><code class="literal">float</code></td><td>Notation décimale</td><td><code class="literal">-1.234</code></td></tr><tr><td><code class="literal">int</code></td><td>Entier signé</td><td><code class="literal">-1234</code></td></tr><tr><td><code class="literal">uint</code></td><td>Entier non signé</td><td><code class="literal">1234</code></td></tr><tr><td><code class="literal">version</code></td><td>Numéro de version</td><td><code class="literal">8.3.0</code></td></tr><tr><td><code class="literal">tag</code></td><td>Balise XML</td><td><code class="literal">&lt;a href="dictionaries.html"&gt;</code></td></tr><tr><td><code class="literal">entity</code></td><td>Entité XML</td><td><code class="literal">&amp;amp;</code></td></tr><tr><td><code class="literal">blank</code></td><td>Symboles espaces</td><td>(tout espace blanc, ou signe de ponctuation non reconnu autrement)
      </td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    La notion de l'analyseur d'une <span class="quote">« <span class="quote">lettre</span> »</span> est déterminée par la
    configuration de la locale sur la base de données, spécifiquement par
    <code class="varname">lc_ctype</code>. Les mots contenant seulement des lettres ASCII
    basiques sont reportés comme un type de jeton séparé, car il est parfois
    utile de les distinguer. Dans la plupart des langues européennes, les types
    de jeton <code class="literal">word</code> et <code class="literal">asciiword</code> doivent
    toujours être traités de la même façon.
   </p></div><p>
   <code class="literal">email</code> ne supporte pas tous les caractères email valides
   tels qu'ils sont définis par la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc5322" target="_top">RFC
   5322</a>. Spécifiquement, les seuls
   caractères non alphanumériques supportés sont le point, le tiret et le
   tiret bas.
  </p><p>
   <code class="literal">tag</code> ne supporte pas tous les noms de balise valides
   d'après la définition du
   <a class="ulink" href="https://www.w3.org/TR/xml/" target="_top">W3C Recommendation, XML</a>.
   Spécifiquement, les seuls noms de balise supportés sont ceux commençant
   avec une lettre ASCII, tiret bas, ou un deux-points et contenant seulement
   des lettres, des chiffres, des tirets, des tirets bas et des deux-points.
   <code class="literal">tag</code> inclut aussi les commentaires XML commençant avec
   <code class="literal">&lt;!--</code> et finissant avec <code class="literal">--&gt;</code>, et
   les déclarations XML (mais notez que ceci inclut tout ce qui commence avec
   <code class="literal">&lt;?x</code> et se finit avec <code class="literal">&gt;</code>).
  </p><p>
   Il est possible que l'analyseur produise des jetons qui coïncident à partir
   du même texte. Comme exemple, un mot composé peut être reporté à la fois
   comme un mot entier et pour chaque composante :

   </p><pre class="screen">
SELECT alias, description, token FROM ts_debug('foo-bar-beta1');
      alias      |               description                |     token
-----------------+------------------------------------------+---------------
 numhword        | Hyphenated word, letters and digits      | foo-bar-beta1
 hword_asciipart | Hyphenated word part, all ASCII          | foo
 blank           | Space symbols                            | -
 hword_asciipart | Hyphenated word part, all ASCII          | bar
 blank           | Space symbols                            | -
 hword_numpart   | Hyphenated word part, letters and digits | beta1
   </pre><p>

   Ce comportement est souhaitable, car il autorise le bon fonctionnement de la
   recherche sur le mot composé et sur les composants. Voici un autre exemple
   instructif :

   </p><pre class="screen">
SELECT alias, description, token FROM ts_debug('http://example.com/stuff/index.html');
  alias   |  description  |            token
----------+---------------+------------------------------
 protocol | Protocol head | http://
 url      | URL           | example.com/stuff/index.html
 host     | Host          | example.com
 url_path | URL path      | /stuff/index.html
   </pre><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch-features.html" title="12.4. Fonctionnalités supplémentaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.4. Fonctionnalités supplémentaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/textsearch-parsers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-dictionaries.html" title="12.6. Dictionnaires">12.6. Dictionnaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/textsearch-parsers.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
