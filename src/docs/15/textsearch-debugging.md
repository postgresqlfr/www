---
title: "12.8. Tester et déboguer la recherche plein texte"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Tester et déboguer la recherche plein texte</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-debugging.html">18</a> / <a href="../17/textsearch-debugging.html">17</a> / <a href="../16/textsearch-debugging.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch-configuration.html" title="12.7. Exemple de configuration"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.7. Exemple de configuration</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/textsearch-debugging.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-indexes.html" title="12.9. Types d&#x27;index préférés pour la recherche plein texte">12.9. Types d&#x27;index préférés pour la recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.8\. Tester et déboguer la recherche plein texte { id="TEXTSEARCH-DEBUGGING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="textsearch-debugging.html#TEXTSEARCH-CONFIGURATION-TESTING">12.8.1. Test d'une configuration</a></span></dt><dt><span class="sect2"><a href="textsearch-debugging.html#TEXTSEARCH-PARSER-TESTING">12.8.2. Test de l'analyseur</a></span></dt><dt><span class="sect2"><a href="textsearch-debugging.html#TEXTSEARCH-DICTIONARY-TESTING">12.8.3. Test des dictionnaires</a></span></dt></dl></div><p>
   Le comportement d'une configuration personnalisée de recherche plein texte
   peut facilement devenir confus. Les fonctions décrites dans cette section
   sont utiles pour tester les objets de recherche plein texte. Vous pouvez
   tester une configuration complète ou tester séparément analyseurs et
   dictionnaires.
  </p></div>

### 12\.8\.1\. Test d'une configuration { id="TEXTSEARCH-CONFIGURATION-TESTING" }

<div class="pgContent"><p>
    La fonction <code class="function">ts_debug</code> permet un test facile d'une
    configuration de recherche plein texte.
   </p><a id="id-1.5.11.11.3.3" class="indexterm"></a><pre class="synopsis">
   ts_debug([<span class="optional"> <em class="replaceable"><code>config</code></em> <code class="type">regconfig</code>, </span>] <em class="replaceable"><code>document</code></em> <code class="type">text</code>,
            OUT <em class="replaceable"><code>alias</code></em> <code class="type">text</code>,
            OUT <em class="replaceable"><code>description</code></em> <code class="type">text</code>,
            OUT <em class="replaceable"><code>token</code></em> <code class="type">text</code>,
            OUT <em class="replaceable"><code>dictionaries</code></em> <code class="type">regdictionary[]</code>,
            OUT <em class="replaceable"><code>dictionary</code></em> <code class="type">regdictionary</code>,
            OUT <em class="replaceable"><code>lexemes</code></em> <code class="type">text[]</code>)
            returns setof record
   </pre><p>
    <code class="function">ts_debug</code> affiche des informations sur chaque jeton d'un
    <em class="replaceable"><code>document</code></em> tel qu'il est produit
    par l'analyseur et traité par les dictionnaires configurés. Elle utilise la
    configuration indiquée par <em class="replaceable"><code>config</code></em>,
    ou <code class="varname">default_text_search_config</code> si cet argument est omis.
   </p><p>
    <code class="function">ts_debug</code> renvoie une ligne pour chaque jeton identifié
    dans le texte par l'analyseur. Les colonnes renvoyées sont :

    </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>alias</code></em> <code class="type">text</code>  --  nom court
       du type de jeton
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>description</code></em> <code class="type">text</code>  -- 
       description du type de jeton
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>token</code></em> <code class="type">text</code>  --  texte du jeton
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>dictionaries</code></em> <code class="type">regdictionary[]</code>  -- 
       les dictionnaires sélectionnés par la configuration pour ce type de jeton
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>dictionary</code></em> <code class="type">regdictionary</code>  -- 
       le dictionnaire qui a reconnu le jeton, ou <code class="literal">NULL</code> dans
       le cas contraire
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>lexemes</code></em> <code class="type">text[]</code>  --  le ou les
       lexèmes produits par le dictionnaire qui a reconnu le jeton, ou
       <code class="literal">NULL</code> dans le cas contraire ; un tableau vide
       (<code class="literal">{}</code>) signifie qu'il a été reconnu comme un terme
       courant
      </p></li></ul></div><p>
   </p><p>
    Voici un exemple simple :

    </p><pre class="screen">
SELECT * FROM ts_debug('english', 'a fat  cat sat on a mat - it ate a fat rats');
   alias   |   description   | token |  dictionaries  |  dictionary  | lexemes
-----------+-----------------+-------+----------------+--------------+---------
 asciiword | Word, all ASCII | a     | {english_stem} | english_stem | {}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | fat   | {english_stem} | english_stem | {fat}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | cat   | {english_stem} | english_stem | {cat}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | sat   | {english_stem} | english_stem | {sat}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | on    | {english_stem} | english_stem | {}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | a     | {english_stem} | english_stem | {}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | mat   | {english_stem} | english_stem | {mat}
 blank     | Space symbols   |       | {}             |              |
 blank     | Space symbols   | -     | {}             |              |
 asciiword | Word, all ASCII | it    | {english_stem} | english_stem | {}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | ate   | {english_stem} | english_stem | {ate}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | a     | {english_stem} | english_stem | {}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | fat   | {english_stem} | english_stem | {fat}
 blank     | Space symbols   |       | {}             |              |
 asciiword | Word, all ASCII | rats  | {english_stem} | english_stem | {rat}
    </pre><p>
   </p><p>
    Pour une démonstration plus importante, nous créons tout d'abord une
    configuration <code class="literal">public.english</code> et un dictionnaire
    ispell pour l'anglais :
   </p></div>

```sql
CREATE TEXT SEARCH CONFIGURATION public.english ( COPY = pg_catalog.english );

CREATE TEXT SEARCH DICTIONARY english_ispell (
    TEMPLATE = ispell,
    DictFile = english,
    AffFile = english,
    StopWords = english
);

ALTER TEXT SEARCH CONFIGURATION public.english
   ALTER MAPPING FOR asciiword WITH english_ispell, english_stem;
   
```

<div class="pgContent"><pre class="screen">
SELECT * FROM ts_debug('public.english', 'The Brightest supernovaes');
   alias   |   description   |    token    |         dictionaries          |   dictionary   |   lexemes
-----------+-----------------+-------------+-------------------------------+----------------+-------------
 asciiword | Word, all ASCII | The         | {english_ispell,english_stem} | english_ispell | {}
 blank     | Space symbols   |             | {}                            |                |
 asciiword | Word, all ASCII | Brightest   | {english_ispell,english_stem} | english_ispell | {bright}
 blank     | Space symbols   |             | {}                            |                |
 asciiword | Word, all ASCII | supernovaes | {english_ispell,english_stem} | english_stem   | {supernova}
   </pre><p>
    Dans cet exemple, le mot <code class="literal">Brightest</code> a été reconnu par
    l'analyseur comme un <code class="literal">mot ASCII</code> (alias
    <code class="literal">asciiword</code>). Pour ce type de jeton, la liste de dictionnaire
    est <code class="literal">english_ispell</code> et <code class="literal">english_stem</code>. Le
    mot a été reconnu par <code class="literal">english_ispell</code>, qui l'a réduit avec
    le mot <code class="literal">bright</code>. Le mot <code class="literal">supernovaes</code> est
    inconnu dans le dictionnaire <code class="literal">english_ispell</code> donc il
    est passé au dictionnaire suivant et, heureusement, est reconnu (en fait,
    <code class="literal">english_stem</code> est un dictionnaire Snowball qui reconnaît
    tout ; c'est pourquoi il est placé en dernier dans la liste des
    dictionnaires).
   </p><p>
    Le mot <code class="literal">The</code> est reconnu par le dictionnaire
    <code class="literal">english_ispell</code> comme étant un terme courant (<a class="xref" href="textsearch-dictionaries.html#TEXTSEARCH-STOPWORDS" title="12.6.1. Termes courants">Section 12.6.1</a>) et n'est donc pas indexé. Les espaces
    sont aussi ignorées, car la configuration ne fournit aucun dictionnaire
    pour eux.
   </p><p>
    Vous pouvez réduire le volume en sortie en spécifiant explicitement les
    colonnes que vous voulez voir :

    </p><pre class="screen">
SELECT alias, token, dictionary, lexemes
FROM ts_debug('public.english', 'The Brightest supernovaes');
   alias   |    token    |   dictionary   |   lexemes
-----------+-------------+----------------+-------------
 asciiword | The         | english_ispell | {}
 blank     |             |                |
 asciiword | Brightest   | english_ispell | {bright}
 blank     |             |                |
 asciiword | supernovaes | english_stem   | {supernova}
    </pre><p>
   </p></div>

### 12\.8\.2\. Test de l'analyseur { id="TEXTSEARCH-PARSER-TESTING" }

<div class="pgContent"><p>
    Les fonctions suivantes permettent un test direct d'un analyseur de recherche
    plein texte.
   </p><a id="id-1.5.11.11.4.3" class="indexterm"></a><pre class="synopsis">
   ts_parse(<em class="replaceable"><code>parser_name</code></em> <code class="type">text</code>, <em class="replaceable"><code>document</code></em> <code class="type">text</code>, OUT <em class="replaceable"><code>tokid</code></em> <code class="type">integer</code>, OUT <em class="replaceable"><code>token</code></em> <code class="type">text</code>) returns <code class="type">setof record</code>
   ts_parse(<em class="replaceable"><code>parser_oid</code></em> <code class="type">oid</code>, <em class="replaceable"><code>document</code></em> <code class="type">text</code>, OUT <em class="replaceable"><code>tokid</code></em> <code class="type">integer</code>, OUT <em class="replaceable"><code>token</code></em> <code class="type">text</code>) returns <code class="type">setof record</code>
   </pre><p>
    <code class="function">ts_parse</code> analyse le <em class="replaceable"><code>document</code></em>
    indiqué et renvoie une série d'enregistrements, un pour chaque jeton produit
    par l'analyse. Chaque enregistrement inclut un <code class="varname">tokid</code>
    montrant le type de jeton affecté et un jeton (<code class="varname">token</code>) qui
    est le texte dudit jeton. Par exemple :

    </p><pre class="screen">
SELECT * FROM ts_parse('default', '123 - a number');
 tokid | token
-------+--------
    22 | 123
    12 |
    12 | -
     1 | a
    12 |
     1 | number
    </pre><p>
   </p><a id="id-1.5.11.11.4.6" class="indexterm"></a><pre class="synopsis">
   ts_token_type(<em class="replaceable"><code>parser_name</code></em> <code class="type">text</code>, OUT <em class="replaceable"><code>tokid</code></em> <code class="type">integer</code>, OUT <em class="replaceable"><code>alias</code></em> <code class="type">text</code>, OUT <em class="replaceable"><code>description</code></em> <code class="type">text</code>) returns <code class="type">setof record</code>
   ts_token_type(<em class="replaceable"><code>parser_oid</code></em> <code class="type">oid</code>, OUT <em class="replaceable"><code>tokid</code></em> <code class="type">integer</code>, OUT <em class="replaceable"><code>alias</code></em> <code class="type">text</code>, OUT <em class="replaceable"><code>description</code></em> <code class="type">text</code>) returns <code class="type">setof record</code>
   </pre><p>
    <code class="function">ts_token_type</code> renvoie une table qui décrit chaque type
    de jeton que l'analyseur indiqué peut reconnaître. Pour chaque type de jeton,
    la table donne l'entier <code class="varname">tokid</code> que l'analyseur utilise pour
    labeliser un jeton de ce type, l'<code class="varname">alias</code> qui nomme le type
    de jeton dans les commandes de configuration et une courte
    <code class="varname">description</code>. Par exemple :

    </p><pre class="screen">
SELECT * FROM ts_token_type('default');
 tokid |      alias      |               description
-------+-----------------+------------------------------------------
     1 | asciiword       | Word, all ASCII
     2 | word            | Word, all letters
     3 | numword         | Word, letters and digits
     4 | email           | Email address
     5 | url             | URL
     6 | host            | Host
     7 | sfloat          | Scientific notation
     8 | version         | Version number
     9 | hword_numpart   | Hyphenated word part, letters and digits
    10 | hword_part      | Hyphenated word part, all letters
    11 | hword_asciipart | Hyphenated word part, all ASCII
    12 | blank           | Space symbols
    13 | tag             | XML tag
    14 | protocol        | Protocol head
    15 | numhword        | Hyphenated word, letters and digits
    16 | asciihword      | Hyphenated word, all ASCII
    17 | hword           | Hyphenated word, all letters
    18 | url_path        | URL path
    19 | file            | File or path name
    20 | float           | Decimal notation
    21 | int             | Signed integer
    22 | uint            | Unsigned integer
    23 | entity          | XML entity
    </pre><p>
   </p></div>

### 12\.8\.3\. Test des dictionnaires { id="TEXTSEARCH-DICTIONARY-TESTING" }

<div class="pgContent"><p>
    La fonction <code class="function">ts_lexize</code> facilite le test des
    dictionnaires.
   </p><a id="id-1.5.11.11.5.3" class="indexterm"></a><pre class="synopsis">
    ts_lexize(<em class="replaceable"><code>dict</code></em> <code class="type">regdictionary</code>, <em class="replaceable"><code>token</code></em> <code class="type">text</code>) returns <code class="type">text[]</code>
   </pre><p>
    <code class="function">ts_lexize</code> renvoie un tableau de lexèmes si le jeton
    (<em class="replaceable"><code>token</code></em>) en entrée est connu du dictionnaire ou
    un tableau vide si le jeton est connu du dictionnaire en tant que terme
    courant, ou enfin <code class="literal">NULL</code> si le mot n'est pas connu.
   </p><p>
    Exemples :

    </p><pre class="screen">
SELECT ts_lexize('english_stem', 'stars');
 ts_lexize
-----------
 {star}

SELECT ts_lexize('english_stem', 'a');
 ts_lexize
-----------
 {}
    </pre><p>
   </p><div class="note"><h3 class="title">Note</h3><p>
     La fonction <code class="function">ts_lexize</code> attend un seul jeton, pas du
     texte. Voici un cas où cela peut devenir source de confusion :

     </p><pre class="screen">
SELECT ts_lexize('thesaurus_astro', 'supernovae stars') is null;
 ?column?
----------
 t
     </pre><p>

     Le dictionnaire thésaurus <code class="literal">thesaurus_astro</code> connaît la
     phrase <code class="literal">supernovae stars</code>, mais
     <code class="function">ts_lexize</code> échoue, car il ne peut pas analyser le texte
     en entrée, mais le traite bien en tant
     que simple jeton. Utilisez <code class="function">plainto_tsquery</code> ou
     <code class="function">to_tsvector</code> pour tester les dictionnaires thésaurus.
     Par exemple :

     </p><pre class="screen">
SELECT plainto_tsquery('supernovae stars');
 plainto_tsquery
-----------------
 'sn'
     </pre><p>
    </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch-configuration.html" title="12.7. Exemple de configuration"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.7. Exemple de configuration</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/textsearch-debugging.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-indexes.html" title="12.9. Types d&#x27;index préférés pour la recherche plein texte">12.9. Types d&#x27;index préférés pour la recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/textsearch-debugging.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
