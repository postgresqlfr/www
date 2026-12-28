---
title: "12.1. Introduction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Introduction</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-intro.html">18</a> / <a href="../17/textsearch-intro.html">17</a> / <a href="../16/textsearch-intro.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 12. Recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/textsearch-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-tables.html" title="12.2. Tables et index">12.2. Tables et index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.1\. Introduction { id="TEXTSEARCH-INTRO" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="textsearch-intro.html#TEXTSEARCH-DOCUMENT">12.1.1. Qu'est-ce qu'un document ?</a></span></dt><dt><span class="sect2"><a href="textsearch-intro.html#TEXTSEARCH-MATCHING">12.1.2. Correspondance de base d'un texte</a></span></dt><dt><span class="sect2"><a href="textsearch-intro.html#TEXTSEARCH-INTRO-CONFIGURATIONS">12.1.3. Configurations</a></span></dt></dl></div><p>
   La recherche plein texte (ou plus simplement la <em class="firstterm">recherche de
    texte</em>) permet de sélectionner des
   <em class="firstterm">documents</em> en langage naturel qui satisfont une
   <em class="firstterm">requête</em> et, en option, de les trier par intérêt
   suivant cette requête. Le type le plus fréquent de recherche concerne la
   récupération de tous les documents contenant les <em class="firstterm">termes de
    recherche</em> indiqués et de les renvoyer dans un ordre dépendant
   de leur <em class="firstterm">similarité</em> par rapport à la requête. Les
   notions de
   <code class="varname">requête</code> et de <code class="varname">similarité</code> peuvent
   beaucoup varier et dépendent de l'application réelle. La recherche
   la plus simple considère une <code class="varname">requête</code> comme un
   ensemble de mots et la <code class="varname">similarité</code> comme la fréquence
   des mots de la requête dans le document.
  </p><p>
   Les opérateurs de recherche plein texte existent depuis longtemps dans
   les bases de données. <span class="productname">PostgreSQL</span> dispose des
   opérateurs <code class="literal">~</code>, <code class="literal">~*</code>,
   <code class="literal">LIKE</code> et <code class="literal">ILIKE</code> pour les types de
   données texte, mais il lui manque un grand nombre de propriétés essentielles
   requises par les systèmes d'information modernes :
  </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
     Aucun support linguistique, même pour l'anglais. Les expressions
     rationnelles ne sont pas suffisantes, car elles ne peuvent pas gérer
     facilement les mots dérivés, par exemple <code class="literal">satisfait</code> et
     <code class="literal">satisfaire</code>. Vous pouvez laisser passer des documents
     qui contiennent <code class="literal">satisfait</code> bien que vous souhaitiez
     quand même les trouver avec une recherche sur
     <code class="literal">satisfaire</code>.
     Il est possible d'utiliser <code class="literal">OR</code> pour rechercher plusieurs
     formes dérivées, mais cela devient complexe et augmente le risque d'erreur
     (certains mots peuvent avoir des centaines de variantes).
    </p></li><li class="listitem" style="list-style-type: disc"><p>
     Ils ne fournissent aucun classement (score) des résultats de la recherche,
     ce qui les rend inefficaces quand des centaines de documents correspondants
     sont trouvés.
    </p></li><li class="listitem" style="list-style-type: disc"><p>
     Ils ont tendance à être lents, car les index sont peu supportés, donc ils
     doivent traiter tous les documents à chaque recherche.
    </p></li></ul></div><p>
   L'indexage pour la recherche plein texte permet au document d'être
   <span class="emphasis"><em>prétraité</em></span> et qu'un index de ce prétraitement soit
   sauvegardé pour une recherche ultérieure plus rapide. Le prétraitement
   inclut :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: none; "><li class="listitem" style="list-style-type: none"><p>
     <span class="emphasis"><em>Analyse des documents en <em class="firstterm">jetons</em></em></span>.
     Il est utile d'identifier les différentes classes de jetons, c'est-à-dire
     nombres, mots, mots complexes, adresses email, pour qu'ils puissent être
     traités différemment. En principe, les classes de jetons dépendent de
     l'application, mais, dans la plupart des cas, utiliser un ensemble prédéfini
     de classes est adéquat.
     <span class="productname">PostgreSQL</span> utilise un
     <em class="firstterm">analyseur</em> pour réaliser cette étape. Un analyseur
     standard est fourni, mais des analyseurs personnalisés peuvent être écrits
     pour des besoins spécifiques.
    </p></li><li class="listitem" style="list-style-type: none"><p>
     <span class="emphasis"><em>Conversion des jetons en <em class="firstterm">lexèmes</em></em></span>.
     Un lexème est une chaîne, identique à un jeton, mais elle a été
     <em class="firstterm">normalisée</em> pour que différentes formes du même mot
     soient découvertes. Par exemple, la normalisation inclut pratiquement toujours
     le remplacement des majuscules par des minuscules, ainsi que la suppression
     des suffixes (comme <code class="literal">s</code> ou <code class="literal">es</code> en anglais).
     Ceci permet aux recherches de trouver les variantes du même mot, sans avoir
     besoin de saisir toutes les variantes possibles. De plus, cette étape
     élimine typiquement les <em class="firstterm">termes courants</em>, qui sont
     des mots si courants qu'il est inutile de les rechercher. Donc, les
     jetons sont des fragments bruts du document alors que les lexèmes sont des
     mots supposés utiles pour l'indexage et la recherche.
     <span class="productname">PostgreSQL</span> utilise des
     <em class="firstterm">dictionnaires</em> pour réaliser cette étape.
     Différents dictionnaires standards sont fournis et des dictionnaires
     personnalisés peuvent être créés pour des besoins spécifiques.
    </p></li><li class="listitem" style="list-style-type: none"><p>
     <span class="emphasis"><em>Stockage des documents prétraités pour optimiser la recherche
     </em></span>. Chaque document peut être représenté comme un
     tableau trié de lexèmes normalisés. Avec ces lexèmes, il est souvent
     souhaitable de stocker des informations de position à utiliser pour
     obtenir un <em class="firstterm">score de proximité</em>, pour qu'un document
     qui contient une région plus <span class="quote">« <span class="quote">dense</span> »</span> des mots de la requête
     se voit affecter un score plus important qu'un document qui en a moins.
    </p></li></ul></div><p>
   Les dictionnaires autorisent un contrôle fin de la normalisation des jetons.
   Avec des dictionnaires appropriés, vous pouvez :
  </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
     Définir les termes courants qui ne doivent pas être indexés.
    </p></li><li class="listitem" style="list-style-type: disc"><p>
     Établir une liste des synonymes pour un simple mot en utilisant
     <span class="application">Ispell</span>.
    </p></li><li class="listitem" style="list-style-type: disc"><p>
     Établir une correspondance entre des phrases et un simple mot en utilisant
     un thésaurus.
    </p></li><li class="listitem" style="list-style-type: disc"><p>
     Établir une correspondance entre différentes variations d'un mot et une
     forme canonique en utilisant un dictionnaire <span class="application">Ispell</span>.
    </p></li><li class="listitem" style="list-style-type: disc"><p>
     Établir une correspondance entre différentes variations d'un mot et une
     forme canonique en utilisant les règles du <span class="quote">« <span class="quote">stemmer</span> »</span>
     <span class="application">Snowball</span>.
    </p></li></ul></div><p>
   Un type de données <code class="type">tsvector</code> est fourni pour stocker les documents
   prétraités, avec un type <code class="type">tsquery</code> pour représenter les requêtes
   traitées (<a class="xref" href="datatype-textsearch.html" title="8.11. Types de recherche plein texte">Section 8.11</a>). Il existe beaucoup de
   fonctions et d'opérateurs disponibles pour ces types de données
   (<a class="xref" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">Section 9.13</a>), le plus important étant l'opérateur
   de correspondance <code class="literal">@@</code>, dont nous parlons dans la
   <a class="xref" href="textsearch-intro.html#TEXTSEARCH-MATCHING" title="12.1.2. Correspondance de base d'un texte">Section 12.1.2</a>. Les recherches plein texte peuvent
   être accélérées en utilisant des index (<a class="xref" href="textsearch-indexes.html" title="12.9. Types d'index préférés pour la recherche plein texte">Section 12.9</a>).
  </p></div>

### 12\.1\.1\. Qu'est\-ce qu'un document ? { id="TEXTSEARCH-DOCUMENT" }

<div class="pgContent"><a id="id-1.5.11.4.10.2" class="indexterm"></a><p>
    Un <em class="firstterm">document</em> est l'unité de recherche dans un système
    de recherche plein texte, par exemple un article de magazine ou un
    message email. Le moteur de recherche plein texte doit être capable
    d'analyser des documents et de stocker les associations de lexèmes (mots-clés)
    avec les documents parents. Ensuite, ces associations seront utilisées
    pour rechercher les documents contenant des mots de la requête.
   </p><p>
    Pour les recherches dans <span class="productname">PostgreSQL</span>, un
    document est habituellement un champ texte à l'intérieur d'une ligne d'une
    table de la base ou une combinaison (concaténation) de champs, parfois
    stockés dans différentes tables ou obtenus dynamiquement. En d'autres
    termes, un document peut être construit à partir de différentes parties
    pour l'indexage et il peut ne pas être stocké quelque part. Par
    exemple :

    </p></div>

```sql
SELECT titre || ' ' ||  auteur || ' ' ||  resume || ' ' || corps AS document
FROM messages
WHERE mid = 12;

SELECT m.titre || ' ' || m.auteur || ' ' || m.resume || ' ' || d.corps AS document
FROM messages m, docs d
WHERE m.mid = did AND mid = 12;
    
```

<div class="pgContent"><p>
   </p><div class="note"><h3 class="title">Note</h3><p>
     En fait, dans ces exemples de requêtes, <code class="function">coalesce</code>
     devrait être utilisée pour empêcher un résultat <code class="literal">NULL</code> pour
     le document entier à cause d'une seule colonne <code class="literal">NULL</code>.
    </p></div><p>
    Une autre possibilité est de stocker les documents dans de simples fichiers
    texte du système de fichiers. Dans ce cas, la base est utilisée pour
    stocker l'index de recherche plein texte et pour exécuter les recherches, et
    un identifiant unique est utilisé pour retrouver le document sur le
    système de fichiers. Néanmoins, retrouver les fichiers en dehors de la base
    demande les droits d'un superutilisateur ou le support de fonctions spéciales,
    donc c'est habituellement moins facile que de conserver les données dans
    <span class="productname">PostgreSQL</span>. De plus, tout conserver dans la base
    permet un accès simple aux métadonnées du document pour aider l'indexage
    et l'affichage.
   </p><p>
    Dans le but de la recherche plein texte, chaque document doit être réduit
    au format de prétraitement, <code class="type">tsvector</code>. La recherche et le
    calcul du score sont réalisés entièrement à partir de la représentation
    <code class="type">tsvector</code>
    d'un document  --  le texte original n'a besoin d'être retrouvé que
    lorsque le document a été sélectionné pour être montré à l'utilisateur.
    Nous utilisons souvent <code class="type">tsvector</code> pour le document, mais, bien
    sûr, il ne s'agit que d'une représentation compacte du document complet.
   </p></div>

### 12\.1\.2\. Correspondance de base d'un texte { id="TEXTSEARCH-MATCHING" }

<div class="pgContent"><p>
    La recherche plein texte dans <span class="productname">PostgreSQL</span> est
    basée sur l'opérateur de correspondance <code class="literal">@@</code>, qui renvoie
    <code class="literal">true</code> si un <code class="type">tsvector</code> (document) correspond
    à un <code class="type">tsquery</code> (requête). Peu importe le type de données indiqué
    en premier :

    </p></div>

```sql
SELECT 'a fat cat sat on a mat and ate a fat rat'::tsvector @@ 'cat & rat'::tsquery;
 ?column?
----------
 t

SELECT 'fat & cow'::tsquery @@ 'a fat cat sat on a mat and ate a fat rat'::tsvector;
 ?column?
----------
 f
    
```

<div class="pgContent"><p>
   </p><p>
    Comme le suggère l'exemple ci-dessus, un <code class="type">tsquery</code> n'est pas un
    simple texte brut, pas plus qu'un <code class="type">tsvector</code> ne l'est. Un
    <code class="type">tsquery</code> contient des termes de recherche qui doivent déjà être
    des lexèmes normalisés, et peut combiner plusieurs termes en utilisant les
    opérateurs AND, OR, NOT et FOLLOWED BY. (Pour les détails sur la syntaxe, voir la <a class="xref" href="datatype-textsearch.html#DATATYPE-TSQUERY" title="8.11.2. tsquery">Section 8.11.2</a>.)  Les fonctions <code class="function">to_tsquery</code>,
    <code class="function">plainto_tsquery</code> et <code class="function">phraseto_tsquery</code> sont utiles pour convertir un texte
    écrit par un utilisateur dans un <code class="type">tsquery</code> correct, principalement
    en normalisant les mots apparaissant dans le texte. De façon similaire,
    <code class="function">to_tsvector</code> est utilisée pour analyser et normaliser un
    document. Donc, en pratique, une correspondance de recherche ressemblerait
    plutôt à ceci :

    </p></div>

```sql
SELECT to_tsvector('fat cats ate fat rats') @@ to_tsquery('fat & rat');
 ?column?
----------
 t
    
```

<div class="pgContent"><p>

    Observez que cette correspondance ne réussit pas si elle est écrite
    ainsi :

    </p></div>

```sql
SELECT 'fat cats ate fat rats'::tsvector @@ to_tsquery('fat & rat');
 ?column?
----------
 f
    
```

<div class="pgContent"><p>

    car ici, aucune normalisation du mot <code class="literal">rats</code> n'interviendra.
    Les éléments d'un <code class="type">tsvector</code> sont des lexèmes, qui sont
    supposés déjà normalisés, donc <code class="literal">rats</code> ne correspond pas à
    <code class="literal">rat</code>.
   </p><p>
    L'opérateur <code class="literal">@@</code> supporte aussi une entrée de type
    <code class="type">text</code>, permettant l'oubli de conversions explicites de text vers
    <code class="type">tsvector</code> ou <code class="type">tsquery</code> dans les cas simples. Les
    variantes disponibles sont :

    </p><pre class="programlisting">
tsvector @@ tsquery
tsquery  @@ tsvector
text @@ tsquery
text @@ text
    </pre><p>
   </p><p>
    Nous avons déjà vu les deux premières. La forme
    <code class="type">text</code> <code class="literal">@@</code> <code class="type">tsquery</code> est
    équivalente à <code class="literal">to_tsvector(x) @@ y</code>.
    La forme <code class="type">text</code> <code class="literal">@@</code> <code class="type">text</code>
    est équivalente à <code class="literal">to_tsvector(x) @@ plainto_tsquery(y)</code>.
   </p><p>
    Dans un <code class="type">tsquery</code>, l'opérateur <code class="literal">&amp;</code> (AND)
    spécifie que ses deux arguments doivent être présents dans le document pour
    qu'il y ait correspondance. De même, l'opérateur <code class="literal">|</code> (OR)
    spécifie qu'au moins un de ses arguments doit être présent dans le
    document, alors que l'opérateur <code class="literal">!</code> (NOT) spécifie que son
    argument ne doit <span class="emphasis"><em>pas</em></span> être présent pour qu'il y ait une
    correspondance. Par exemple, la requête <code class="literal">fat &amp; ! rat</code>
    correspond aux documents contenant <code class="literal">fat</code>, mais pas
    <code class="literal">rat</code>.
   </p><p>
    Chercher des phrases est possible à l'aide de l'opérateur
    <code class="literal">&lt;-&gt;</code> (FOLLOWED BY) <code class="type">tsquery</code>, qui
    établit la correspondance seulement si tous ses arguments sont adjacents et
    dans l'ordre indiqué. Par exemple :

    </p></div>

```sql
SELECT to_tsvector('fatal error') @@ to_tsquery('fatal <-> error');
 ?column?
----------
 t

SELECT to_tsvector('error is not fatal') @@ to_tsquery('fatal <-> error');
 ?column?
----------
 f
    
```

<div class="pgContent"><p>

    Il existe une version plus générale de l'opérateur FOLLOWED BY qui s'écrit
    <code class="literal">&lt;<em class="replaceable"><code>N</code></em>&gt;</code>, où
    <em class="replaceable"><code>N</code></em> est un entier représentant la différence entre
    les positions des lexèmes correspondants. L'opérateur
    <code class="literal">&lt;1&gt;</code> est identique à <code class="literal">&lt;-&gt;</code>,
    tandis que l'opérateur <code class="literal">&lt;2&gt;</code> n'établit la
    correspondance que si exactement un lexème différent apparaît entre les
    deux lexèmes en argument, et ainsi de suite. La fonction
    <code class="literal">phraseto_tsquery</code> exploite cet opérateur pour construire
    un <code class="literal">tsquery</code> permettant de reconnaître une phrase quand
    certains des mots sont des termes courants. Par exemple :

    </p></div>

```sql
SELECT phraseto_tsquery('cats ate rats');
       phraseto_tsquery
-------------------------------
 'cat' <-> 'ate' <-> 'rat'

SELECT phraseto_tsquery('the cats ate the rats');
       phraseto_tsquery
-------------------------------
 'cat' <-> 'ate' <2> 'rat'
    
```

<div class="pgContent"><p>
   </p><p>
    Un cas particulier potentiellement utile est <code class="literal">&lt;0&gt;</code>
    qui peut être utilisé pour vérifier que deux motifs correspondent à un même
    mot.
   </p><p>
    On peut utiliser des parenthèses pour contrôler l'imbrication des
    opérateurs <code class="type">tsquery</code>. En l'absence de parenthèses, l'opérateur
    <code class="literal">|</code> a une priorité moindre que <code class="literal">&amp;</code>,
    puis <code class="literal">&lt;-&gt;</code>, et finalement <code class="literal">!</code>.
   </p><p>
    Il est important de noter que les opérateurs AND/OR/NOT ont une
    signification légèrement différente quand ils sont les arguments d'un
    opérateur FOLLOWED BY que quand ils ne le sont pas. La raison en est que,
    dans un FOLLOWED BY, la position exacte de la correspondance a une
    importance. Par exemple, habituellement, <code class="literal">!x</code> ne fait une
    correspondance qu'avec les documents qui ne contiennent pas
    <code class="literal">x</code> quelque part. Mais <code class="literal">!x &lt;-&gt; y</code>
    correspond à <code class="literal">y</code> s'il n'est pas immédiatement après un
    <code class="literal">x</code> ; une occurrence de <code class="literal">x</code> quelque
    part dans le document n'empêche pas une correspondance. Un autre exemple
    est que <code class="literal">x &amp; y</code> nécessite seulement que
    <code class="literal">x</code> et <code class="literal">y</code> apparaissent quelque part dans
    le document, mais <code class="literal">(x &amp; y) &lt;-&gt; z</code> nécessite que
    <code class="literal">x</code> et <code class="literal">y</code> réalisent une correspondance
    immédiatement avant un <code class="literal">z</code>. De ce fait, cette requête se
    comporte différemment de <code class="literal">x &lt;-&gt; z &amp; y &lt;-&gt;
     z</code>, qui correspondra à un document contenant deux séquences
    séparées <code class="literal">x z</code> et <code class="literal">y z</code>. (Cette requête
    spécifique est inutile quand elle est écrite ainsi, car <code class="literal">x</code>
    et <code class="literal">y</code> ne peuvent pas être exactement à la même
    place ; mais avec des situations plus complexes comme les motifs de
    correspondance avec préfixe, une requête de cette forme pourrait être
    utile.)
   </p></div>

### 12\.1\.3\. Configurations { id="TEXTSEARCH-INTRO-CONFIGURATIONS" }

<div class="pgContent"><p>
    Les exemples ci-dessus ne sont que des exemples simples de recherche plein
    texte. Comme mentionné précédemment, la recherche plein texte permet de
    faire beaucoup plus : ignorer  l'indexation de certains mots (termes
    courants), traiter les synonymes et utiliser une analyse sophistiquée,
    c'est-à-dire une analyse basée sur plus qu'un espace blanc. Ces
    fonctionnalités sont contrôlées par les <em class="firstterm">configurations de
     recherche plein texte</em>. <span class="productname">PostgreSQL</span>
    arrive avec des configurations prédéfinies pour de nombreux langages et
    vous pouvez facilement créer vos propres configurations (la commande
    <code class="command">\dF</code> de <span class="application">psql</span> affiche toutes
    les configurations disponibles).
   </p><p>
    Lors de l'installation, une configuration appropriée est sélectionnée et
    <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TEXT-SEARCH-CONFIG">default_text_search_config</a> est configuré dans
    <code class="filename">postgresql.conf</code> pour qu'elle soit utilisée par défaut.
    Si vous utilisez la même configuration de recherche plein texte pour le
    cluster entier, vous pouvez utiliser la valeur de
    <code class="filename">postgresql.conf</code>. Pour utiliser différentes configurations
    dans le cluster, mais avec la même configuration pour une base, utilisez
    <code class="command">ALTER DATABASE ... SET</code>. Sinon, vous pouvez configurer
    <code class="varname">default_text_search_config</code> dans chaque session.
   </p><p>
    Chaque fonction de recherche plein texte qui dépend d'une configuration à
    un argument <code class="type">regconfig</code> en option, pour que la configuration
    utilisée puisse être précisée explicitement.
    <code class="varname">default_text_search_config</code> est seulement utilisé quand
    cet argument est omis.
   </p><p>
    Pour rendre plus facile la construction de configurations de recherche
    plein texte, une configuration est construite à partir d'objets de la
    base de données. La recherche plein texte de
    <span class="productname">PostgreSQL</span> fournit quatre types d'objets
    relatifs à la configuration :
   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      Les <em class="firstterm">analyseurs de recherche plein texte</em> cassent les
      documents en jetons et classifient chaque jeton (par exemple, un mot ou
      un nombre).
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Les <em class="firstterm">dictionnaires de recherche plein texte</em>
      convertissent les jetons en une forme normalisée et rejettent les termes
      courants.
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Les <em class="firstterm">modèles de recherche plein texte</em> fournissent
      les fonctions nécessaires aux dictionnaires. (Un dictionnaire spécifie
      uniquement un modèle et un ensemble de paramètres pour ce modèle.)
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Les <em class="firstterm">configurations de recherche plein texte</em>
      sélectionnent un analyseur et un ensemble de dictionnaires à utiliser
      pour normaliser les jetons produits par l'analyseur.
     </p></li></ul></div><p>
    Les analyseurs de recherche plein texte et les modèles sont construits à
    partir de fonctions bas niveau écrites en C ; du coup, le
    développement de nouveaux analyseurs ou modèles nécessite des connaissances
    en langage C, et les droits superutilisateur pour les installer dans une
    base de données. (Il y a des exemples d'analyseurs et de modèles en addon
    dans la partie <code class="filename">contrib/</code> de la distribution
    <span class="productname">PostgreSQL</span>.) Comme les dictionnaires et les
    configurations utilisent des paramètres et se connectent aux analyseurs et
    modèles, aucun droit spécial n'est nécessaire pour créer un nouveau
    dictionnaire ou une nouvelle configuration. Les exemples personnalisés de création de
    dictionnaires et de configurations seront présentés plus tard
    dans ce chapitre.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 12. Recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/textsearch-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-tables.html" title="12.2. Tables et index">12.2. Tables et index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/textsearch-intro.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
