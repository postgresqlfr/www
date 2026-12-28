---
title: "8.11. Types de recherche plein texte"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types de recherche plein texte</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-textsearch.html">18</a> / <strong>17</strong> / <a href="../16/datatype-textsearch.html">16</a> / <a href="../15/datatype-textsearch.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-bit.html" title="8.10. Type chaîne de bits"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.10. Type chaîne de bits</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/datatype-textsearch.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-uuid.html" title="8.12. Type UUID">8.12. Type UUID <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.11\. Types de recherche plein texte { id="DATATYPE-TEXTSEARCH" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-textsearch.html#DATATYPE-TSVECTOR">8.11.1. <code class="type">tsvector</code></a></span></dt><dt><span class="sect2"><a href="datatype-textsearch.html#DATATYPE-TSQUERY">8.11.2. <code class="type">tsquery</code></a></span></dt></dl></div><a id="id-1.5.7.19.2" class="indexterm"></a><a id="id-1.5.7.19.3" class="indexterm"></a><p>
    <span class="productname">PostgreSQL</span> fournit deux types de données conçus
    pour supporter la recherche plein texte qui est l'activité de recherche
    via une collection de <em class="firstterm">documents</em> en langage naturel
    pour situer ceux qui correspondent le mieux à une
    <em class="firstterm">requête</em>. Le type <code class="type">tsvector</code> représente un
    document dans une forme optimisée pour la recherche plein texte alors que le
    type <code class="type">tsquery</code> représente de façon similaire une requête.
    <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> fournit une explication détaillée de cette
    capacité et <a class="xref" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">Section 9.13</a> résume les fonctions
    et opérateurs en relation.
   </p></div>

### 8\.11\.1\. <code class="type">tsvector</code> { id="DATATYPE-TSVECTOR" }

<div class="pgContent"><a id="id-1.5.7.19.5.2" class="indexterm"></a><p>
     Une valeur <code class="type">tsvector</code> est une liste triée de
     <em class="firstterm">lexemes</em> distincts, qui sont des mots qui ont été
     <em class="firstterm">normalisés</em> pour fusionner différentes variantes du
     même mot apparaissant (voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus de détails).
     Trier et éliminer les duplicats se font automatiquement lors des entrées,
     comme indiqué dans cet exemple :

</p></div>

```sql
SELECT 'a fat cat sat on a mat and ate a fat rat'::tsvector;
                      tsvector
----------------------------------------------------
 'a' 'and' 'ate' 'cat' 'fat' 'mat' 'on' 'rat' 'sat'
       
```

<div class="pgContent"><p>

       Pour représenter des lexèmes contenant des espaces blancs ou des signes
       de ponctuation, entourez-les avec des guillemets simples :

       </p></div>

```sql
SELECT $$the lexeme '    ' contains spaces$$::tsvector;
                 tsvector
-------------------------------------------
 '    ' 'contains' 'lexeme' 'spaces' 'the'
       
```

<div class="pgContent"><p>

       (Nous utilisons les valeurs littérales entre guillemets simples dans cet
       exemple et dans le prochain pour éviter une confusion en ayant à doubler
       les guillemets à l'intérieur des valeurs littérales.) Les guillemets
       imbriqués et les antislashs doivent être doublés :

       </p></div>

```sql
SELECT $$the lexeme 'Joe''s' contains a quote$$::tsvector;
                    tsvector
------------------------------------------------
 'Joe''s' 'a' 'contains' 'lexeme' 'quote' 'the'
       
```

<div class="pgContent"><p>

       En option, les <em class="firstterm">positions</em> peuvent être attachées
       aux lexèmes :

       </p></div>

```sql
SELECT 'a:1 fat:2 cat:3 sat:4 on:5 a:6 mat:7 and:8 ate:9 a:10 fat:11 rat:12'::tsvector;
                                  tsvector
-------------------------------------------------------------------------------
 'a':1,6,10 'and':8 'ate':9 'cat':3 'fat':2,11 'mat':7 'on':5 'rat':12 'sat':4
       
```

<div class="pgContent"><p>

       Une position indique normalement l'emplacement du mot source dans le
       document. Les informations de position sont utilisables pour avoir un
       <em class="firstterm">score de proximité</em>. Les valeurs des positions peuvent
       aller de 1 à 16383 ; les grands nombres sont limités silencieusement
       à 16383.
       Les positions dupliquées du même lexème sont rejetées.
      </p><p>
       Les lexèmes qui ont des positions peuvent aussi avoir un label d'un
       certain <em class="firstterm">poids</em>. Les labels possibles sont
       <code class="literal">A</code>, <code class="literal">B</code>, <code class="literal">C</code> ou
       <code class="literal">D</code>.
       <code class="literal">D</code> est la valeur par défaut et n'est du coup pas affiché
       en sortie :

       </p></div>

```sql
SELECT 'a:1A fat:2B,4C cat:5D'::tsvector;
          tsvector
----------------------------
 'a':1A 'cat':5 'fat':2B,4C
       
```

<div class="pgContent"><p>

       Les poids sont typiquement utilisés pour refléter la structure du
       document en marquant les mots du titre de façon différente des mots du
       corps. Les fonctions de score de la recherche plein texte peuvent assigner
       des priorités différentes aux marqueurs de poids différents.
      </p><p>
       Il est important de comprendre que le type <code class="type">tsvector</code>
       lui-même ne réalise aucune normalisation de mots ; il suppose que
       les mots qui lui sont fournis sont normalisés correctement pour
       l'application. Par exemple,

       </p></div>

```sql
SELECT 'The Fat Rats'::tsvector;
      tsvector
--------------------
 'Fat' 'Rats' 'The'
       
```

<div class="pgContent"><p>

       Pour la plupart des applications de recherche en anglais, les mots ci-dessus
       seraient considérés comme non normalisés, mais <code class="type">tsvector</code> n'y prête
       pas attention. Le texte des documents bruts doit habituellement passer via
       <code class="function">to_tsvector</code> pour normaliser les mots de façon appropriée
       pour la recherche :

       </p></div>

```sql
SELECT to_tsvector('english', 'The Fat Rats');
   to_tsvector
-----------------
 'fat':2 'rat':3
       
```

<div class="pgContent"><p>

       De nouveau, voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus de détails.
      </p></div>

### 8\.11\.2\. <code class="type">tsquery</code> { id="DATATYPE-TSQUERY" }

<div class="pgContent"><a id="id-1.5.7.19.6.2" class="indexterm"></a><p>
       Une valeur <code class="type">tsquery</code> enregistre les lexèmes qui doivent être
       recherchés, et peut les combiner en utilisant les opérateurs booléens
       <code class="literal">&amp;</code> (AND), <code class="literal">|</code> (OR) et
       <code class="literal">!</code> (NOT), ainsi que l'opérateur de recherche de phrase
       <code class="literal">&lt;-&gt;</code> (FOLLOWED BY). Il existe aussi une variante
       de l'opérateur FOLLOWED BY,
       <code class="literal">&lt;<em class="replaceable"><code>N</code></em>&gt;</code>, où
       <em class="replaceable"><code>N</code></em> est une constante entière indiquant la
       distance maximale entre les deux lexèmes recherchés.
       <code class="literal">&lt;-&gt;</code> est équivalent à <code class="literal">&lt;1&gt;</code>.
      </p><p>
       Les parenthèses peuvent être utilisées pour forcer le regroupement des
       opérateurs. En l'absence de parenthèses, <code class="literal">!</code> (NOT)
       est prioritaire, <code class="literal">&lt;-&gt;</code> (FOLLOWED BY) suit, et
       enfin <code class="literal">&amp;</code> (AND) et <code class="literal">|</code> (OR) sont
       les moins prioritaires.
      </p><p>
       Voici quelques exemples :

       </p></div>

```sql
 SELECT 'fat & rat'::tsquery;
    tsquery
---------------
 'fat' & 'rat'

SELECT 'fat & (rat | cat)'::tsquery;
          tsquery
---------------------------
 'fat' & ( 'rat' | 'cat' )

SELECT 'fat & rat & ! cat'::tsquery;
        tsquery
------------------------
 'fat' & 'rat' & !'cat'
       
```

<div class="pgContent"><p>
      </p><p>
       En option, les lexèmes dans une <code class="type">tsquery</code> peuvent être labelisés
       avec une lettre de poids ou plus, ce qui les restreint à une correspondance
       avec les seuls lexèmes <code class="type">tsvector</code> pour un de ces poids :

       </p></div>

```sql
SELECT 'fat:ab & cat'::tsquery;
    tsquery
------------------
 'fat':AB & 'cat'
       
```

<div class="pgContent"><p>
      </p><p>
       Par ailleurs, les lexèmes d'une <code class="type">tsquery</code> peuvent
       être marqués avec <code class="literal">*</code> pour spécifier une correspondance
       de préfixe :
       </p></div>

```sql
SELECT 'super:*'::tsquery;
  tsquery
-----------
 'super':*
       
```

<div class="pgContent"><p>
       Cette requête fera ressortir tout mot dans un <code class="type">tsvector</code> qui commence
       par <span class="quote">« <span class="quote">super</span> »</span>.
      </p><p>
       Les règles de guillemets pour les lexèmes sont identiques à celles décrites
       ci-dessus pour les lexèmes de <code class="type">tsvector</code> ; et, comme avec
       <code class="type">tsvector</code>, toute normalisation requise des mots doit se faire
       avant de les placer dans le type <code class="type">tsquery</code>. La fonction
       <code class="function">to_tsquery</code> est convenable pour réaliser une telle
       normalisation :

       </p></div>

```sql
SELECT to_tsquery('Fat:ab & Cats');
    to_tsquery
------------------
 'fat':AB & 'cat'
       
```

<div class="pgContent"><p>

       Notez que <code class="function">to_tsquery</code> traitera les préfixes de la même façon que
       les autres mots, ce qui signifie que cette comparaison renvoie true :

       </p></div>

```sql
SELECT to_tsvector( 'postgraduate' ) @@ to_tsquery( 'postgres:*' );
 ?column?
----------
 t
       
```

<div class="pgContent"><p>
       parce que <code class="literal">postgres</code> devient
       <code class="literal">postgr</code> :
       </p></div>

```sql
SELECT to_tsvector( 'postgraduate' ), to_tsquery( 'postgres:*' );
  to_tsvector  | to_tsquery
---------------+------------
 'postgradu':1 | 'postgr':*
       
```

<div class="pgContent"><p>
       qui correspondra à la forme native de <code class="literal">postgraduate</code>.
      </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-bit.html" title="8.10. Type chaîne de bits"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.10. Type chaîne de bits</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/datatype-textsearch.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-uuid.html" title="8.12. Type UUID">8.12. Type UUID <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/datatype-textsearch.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
