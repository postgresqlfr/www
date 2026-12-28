---
title: "12.6. Dictionnaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Dictionnaires</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-dictionaries.html">18</a> / <strong>17</strong> / <a href="../16/textsearch-dictionaries.html">16</a> / <a href="../15/textsearch-dictionaries.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch-parsers.html" title="12.5. Analyseurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.5. Analyseurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/textsearch-dictionaries.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-configuration.html" title="12.7. Exemple de configuration">12.7. Exemple de configuration <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.6\. Dictionnaires { id="TEXTSEARCH-DICTIONARIES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="textsearch-dictionaries.html#TEXTSEARCH-STOPWORDS">12.6.1. Termes courants</a></span></dt><dt><span class="sect2"><a href="textsearch-dictionaries.html#TEXTSEARCH-SIMPLE-DICTIONARY">12.6.2. Dictionnaire simple</a></span></dt><dt><span class="sect2"><a href="textsearch-dictionaries.html#TEXTSEARCH-SYNONYM-DICTIONARY">12.6.3. Dictionnaire des synonymes</a></span></dt><dt><span class="sect2"><a href="textsearch-dictionaries.html#TEXTSEARCH-THESAURUS">12.6.4. Dictionnaire thésaurus</a></span></dt><dt><span class="sect2"><a href="textsearch-dictionaries.html#TEXTSEARCH-ISPELL-DICTIONARY">12.6.5. Dictionnaire <span class="application">Ispell</span></a></span></dt><dt><span class="sect2"><a href="textsearch-dictionaries.html#TEXTSEARCH-SNOWBALL-DICTIONARY">12.6.6. Dictionnaire <span class="application">Snowball</span></a></span></dt></dl></div><p>
   Les dictionnaires sont utilisés pour éliminer des mots qui ne devraient pas
   être considérés dans une recherche (<em class="firstterm">termes courants</em>),
   et pour <em class="firstterm">normaliser</em> des mots pour que des formes
   dérivées de ce même mot établissent une correspondance. Un mot normalisé avec
   succès est appelé un <em class="firstterm">lexème</em>. En dehors du fait d'améliorer
   la qualité de la recherche, la normalisation et la suppression des termes
   courants réduisent la taille de la représentation d'un document en
   <code class="type">tsvector</code>, et donc améliorent les performances. La
   normalisation n'a pas toujours une signification linguistique et dépend
   habituellement de la sémantique de l'application.
  </p><p>
   Quelques exemples de normalisation :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      Linguistique  --  les dictionnaires ispell tentent de réduire les mots en
      entrée en une forme normalisée ; les dictionnaires stemmer suppriment
      la fin des mots
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Les <acronym class="acronym">URL</acronym> peuvent être réduites pour établir certaines
      correspondances :

      </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
         http://www.pgsql.ru/db/mw/index.html
        </p></li><li class="listitem" style="list-style-type: disc"><p>
         http://www.pgsql.ru/db/mw/
        </p></li><li class="listitem" style="list-style-type: disc"><p>
         http://www.pgsql.ru/db/../db/mw/index.html
        </p></li></ul></div><p>
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Les noms de couleur peuvent être remplacés par leur valeur hexadécimale,
      par exemple
      <code class="literal">red, green, blue, magenta -&gt; FF0000, 00FF00, 0000FF, FF00FF</code>
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      En cas d'indexation de nombre, nous pouvons supprimer certains chiffres à
      fraction pour réduire les nombres possibles, donc par exemple
      <span class="emphasis"><em>3.14</em></span>159265359, <span class="emphasis"><em>3.14</em></span>15926,
      <span class="emphasis"><em>3.14</em></span> seront identiques après normalisation si seuls
      deux chiffres sont conservés après le point décimal.
     </p></li></ul></div><p>

  </p><p>
   Un dictionnaire est un programme qui accepte un jeton en entrée et
   renvoie :
   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      un tableau de lexèmes si le jeton en entrée est connu dans le
      dictionnaire (notez qu'un jeton peut produire plusieurs lexèmes)
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      un unique lexème avec le drapeau <code class="literal">TSL_FILTER</code> configuré,
      pour remplacer le jeton original avec un nouveau jeton à passer aux
      dictionnaires suivants (un dictionnaire de ce type est appelé un
      <em class="firstterm">dictionnaire filtrant</em>)
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      un tableau vide si le dictionnaire connaît le jeton, mais que ce dernier
      est un terme courant
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      <code class="literal">NULL</code> si le dictionnaire n'a pas reconnu le jeton en
      entrée
     </p></li></ul></div><p>
  </p><p>
   <span class="productname">PostgreSQL</span> fournit des dictionnaires prédéfinis
   pour de nombreuses langues. Il existe aussi plusieurs modèles prédéfinis qui
   peuvent être utilisés pour créer de nouveaux dictionnaires avec des paramètres
   personnalisés. Chaque modèle prédéfini de dictionnaire est décrit ci-dessous.
   Si aucun modèle ne convient, il est possible d'en créer de nouveaux ;
   voir le répertoire <code class="filename">contrib/</code> de
   <span class="productname">PostgreSQL</span> pour des exemples.
  </p><p>
   Une configuration de recherche plein texte lie un analyseur avec un ensemble
   de dictionnaires pour traiter les jetons en sortie de l'analyseur. Pour
   chaque type de jeton que l'analyseur peut renvoyer, une liste séparée de
   dictionnaires est indiquée par la configuration. Quand un jeton de ce type
   est trouvé par l'analyseur, chaque dictionnaire de la liste est consulté
   jusqu'à ce qu'un dictionnaire le reconnaisse comme un mot connu. S'il est
   identifié comme un terme courant ou si aucun dictionnaire ne le reconnaît,
   il sera ignoré et non indexé. Normalement, le premier dictionnaire qui
   renvoie une sortie non <code class="literal">NULL</code> détermine le résultat et
   tout dictionnaire restant n'est pas consulté ; par contre, un
   dictionnaire filtrant peut remplacer le mot donné avec un autre mot qui
   est ensuite passé aux dictionnaires suivants.
  </p><p>
   La règle générale pour la configuration de la
   liste des dictionnaires est de placer en premier les dictionnaires les plus
   précis, les plus spécifiques, puis les dictionnaires généralistes, en
   finissant avec un dictionnaire le plus général possible, comme
   un stemmer <span class="application">Snowball</span> ou <code class="literal">simple</code>,
   qui reconnaît tout. Par exemple, pour une recherche en astronomie
   (configuration <code class="literal">astro_en</code>), vous pouvez lier le type de
   jeton <code class="type">asciiword</code> (mot ASCII) vers un dictionnaire des synonymes
   des termes de l'astronomie, un dictionnaire anglais généraliste et un stemmer
   <span class="application">Snowball</span> anglais :

   </p></div>

```sql
ALTER TEXT SEARCH CONFIGURATION astro_en
    ADD MAPPING FOR asciiword WITH astrosyn, english_ispell, english_stem;
   
```

<div class="pgContent"><p>
  </p><p>
   Un dictionnaire filtrant peut être placé n'importe où dans la liste.
   Cependant, le placer à la fin n'a aucun intérêt. Les dictionnaires filtrants
   sont utiles pour normaliser partiellement les mots, ce qui permet de
   simplifier la tâche aux dictionnaires suivants. Par exemple, un dictionnaire
   filtrant peut être utilisé pour supprimer les accents des lettres accentuées.
   C'est ce que fait le module <a class="xref" href="unaccent.html" title="F.46. unaccent -- un dictionnaire de recherche plein texte qui supprime les accents">unaccent</a>.
  </p></div>

### 12\.6\.1\. Termes courants { id="TEXTSEARCH-STOPWORDS" }

<div class="pgContent"><p>
    Les termes courants sont des mots très courants, apparaissant dans
    pratiquement chaque document et n'ont donc pas de valeur discriminatoire.
    Du coup, ils peuvent être ignorés dans le contexte de la recherche plein
    texte. Par exemple, tous les textes anglais contiennent des mots comme
    <code class="literal">a</code> et <code class="literal">the</code>, donc il est inutile de les
    stocker dans un index. Néanmoins, les termes courants n'affectent pas les
    positions dans <code class="type">tsvector</code>, ce qui affecte le score :

    </p><pre class="screen">
SELECT to_tsvector('english', 'in the list of stop words');
        to_tsvector
----------------------------
 'list':3 'stop':5 'word':6
    </pre><p>

    Les positions 1, 2, 4 manquantes sont dues aux termes courants. Les scores
    calculés pour les documents avec et sans termes courants sont vraiment
    différents :

    </p><pre class="screen">
SELECT ts_rank_cd (to_tsvector('english', 'in the list of stop words'), to_tsquery('list &amp; stop'));
 ts_rank_cd
------------
       0.05

SELECT ts_rank_cd (to_tsvector('english', 'list stop words'), to_tsquery('list &amp; stop'));
 ts_rank_cd
------------
        0.1
    </pre><p>

   </p><p>
    C'est au dictionnaire de savoir comment traiter les mots courants. Par
    exemple, les dictionnaires <code class="literal">Ispell</code> normalisent tout
    d'abord les mots puis cherchent les termes courants alors que les
    stemmers <code class="literal">Snowball</code> vérifient d'abord leur liste de termes
    courants. La raison de leur comportement différent est qu'ils tentent de
    réduire le bruit.
   </p></div>

### 12\.6\.2\. Dictionnaire simple { id="TEXTSEARCH-SIMPLE-DICTIONARY" }

<div class="pgContent"><p>
    Le modèle du dictionnaire <code class="literal">simple</code> opère en convertissant
    le jeton en entrée en minuscules puis en vérifiant s'il fait partie de la
    liste des mots courants qu'il a sur fichier. S'il est trouvé dans ce
    fichier, un tableau vide est renvoyé. Le jeton sera alors ignoré.
    Dans le cas contraire, la forme minuscule du mot est renvoyée en tant que
    lexème normalisé. Autrement, le dictionnaire peut être configuré pour
    rapporter les termes courants comme étant non reconnus, ce qui permet de
    les passer au prochain dictionnaire de la liste.
   </p><p>
    Voici un exemple d'une définition de dictionnaire utilisant le modèle
    <code class="literal">simple</code> :

    </p></div>

```sql
CREATE TEXT SEARCH DICTIONARY public.simple_dict (
    TEMPLATE = pg_catalog.simple,
    STOPWORDS = english
);
    
```

<div class="pgContent"><p>

    Dans ce cas, <code class="literal">english</code> est le nom de base du fichier
    contenant les termes courants. Le nom complet du fichier sera donc
    <code class="filename">$SHAREDIR/tsearch_data/english.stop</code>, où
    <code class="literal">$SHAREDIR</code> est le répertoire des données partagées de
    l'installation de <span class="productname">PostgreSQL</span> (souvent
    <code class="filename">/usr/local/share/postgresql</code>, mais utilisez
    <code class="command">pg_config --sharedir</code> pour vous en assurer). Le format
    du fichier est une simple liste de mots, un mot par ligne. Les lignes
    vides et les espaces en fin de mot sont ignorées. Les mots en majuscules
    sont basculés en minuscules, mais aucun autre traitement n'est réalisé sur
    le contenu de ce fichier.
   </p><p>
    Maintenant, nous pouvons tester notre dictionnaire :

    </p><pre class="screen">
SELECT ts_lexize('public.simple_dict', 'YeS');
 ts_lexize
-----------
 {yes}

SELECT ts_lexize('public.simple_dict', 'The');
 ts_lexize
-----------
 {}
    </pre><p>
   </p><p>
    Nous pouvons aussi choisir de renvoyer <code class="literal">NULL</code> à la place
    du mot en minuscules s'il n'est pas trouvé dans le fichier des termes
    courants. Ce comportement est sélectionné en configurant le paramètre
    <code class="literal">Accept</code> du dictionnaire à <code class="literal">false</code>.
    En continuant l'exemple :

    </p><pre class="screen">
ALTER TEXT SEARCH DICTIONARY public.simple_dict ( Accept = false );

SELECT ts_lexize('public.simple_dict', 'YeS');
 ts_lexize
-----------


SELECT ts_lexize('public.simple_dict', 'The');
 ts_lexize
-----------
 {}
    </pre><p>
   </p><p>
    Avec le paramétrage par défaut d'<code class="literal">Accept</code> (à savoir,
    <code class="literal">true</code>), il est préférable de placer un dictionnaire
    <code class="literal">simple</code> à la fin de la liste des dictionnaires.
    <code class="literal">Accept</code> = <code class="literal">false</code> est seulement utile
    quand il y a au moins un dictionnaire après celui-ci.
   </p><div class="caution"><h3 class="title">Attention</h3><p>
     La plupart des types de dictionnaires se basent sur des fichiers de
     configuration, comme les fichiers de termes courants. Ces fichiers
     <span class="emphasis"><em>doivent</em></span> être dans l'encodage UTF-8. Ils seront traduits
     vers l'encodage actuel de la base de données, s'il est différent,
     quand ils seront lus.
    </p></div><div class="caution"><h3 class="title">Attention</h3><p>
     Habituellement, une session lira un fichier de configuration du dictionnaire
     une seule fois, lors de la première utilisation. Si vous modifiez un fichier
     de configuration et que vous voulez forcer la prise en compte des
     modifications par les sessions en cours, exécutez une commande
     <code class="command">ALTER TEXT SEARCH DICTIONARY</code> sur le dictionnaire. Cela
     peut être une mise à jour <span class="quote">« <span class="quote">à vide</span> »</span>, donc sans réellement
     modifier des valeurs.
    </p></div></div>

### 12\.6\.3\. Dictionnaire des synonymes { id="TEXTSEARCH-SYNONYM-DICTIONARY" }

<div class="pgContent"><p>
    Ce modèle de dictionnaire est utilisé pour créer des dictionnaires qui
    remplacent un mot par un synonyme. Les phrases ne sont pas supportées
    (utilisez le modèle thésaurus pour cela, <a class="xref" href="textsearch-dictionaries.html#TEXTSEARCH-THESAURUS" title="12.6.4. Dictionnaire thésaurus">Section 12.6.4</a>).
    Un dictionnaire des synonymes peut être utilisé pour contourner des problèmes
    linguistiques, par exemple pour empêcher un dictionnaire stemmer anglais de
    réduire le mot <span class="quote">« <span class="quote">Paris</span> »</span> en <span class="quote">« <span class="quote">pari</span> »</span>. Il suffit d'avoir une ligne
    <code class="literal">Paris paris</code> dans le dictionnaire des synonymes et de le
    placer avant le dictionnaire <code class="literal">english_stem</code>. Par
    exemple :

    </p><pre class="screen">
SELECT * FROM ts_debug('english', 'Paris');
   alias   |   description   | token |  dictionaries  |  dictionary  | lexemes
-----------+-----------------+-------+----------------+--------------+---------
 asciiword | Word, all ASCII | Paris | {english_stem} | english_stem | {pari}

CREATE TEXT SEARCH DICTIONARY my_synonym (
    TEMPLATE = synonym,
    SYNONYMS = my_synonyms
);

ALTER TEXT SEARCH CONFIGURATION english
    ALTER MAPPING FOR asciiword WITH my_synonym, english_stem;

SELECT * FROM ts_debug('english', 'Paris');
   alias   |   description   | token |       dictionaries        | dictionary | lexemes
-----------+-----------------+-------+---------------------------+------------+---------
 asciiword | Word, all ASCII | Paris | {my_synonym,english_stem} | my_synonym | {paris}
    </pre><p>
   </p><p>
    Le seul paramètre requis par le modèle <code class="literal">synonym</code> est
    <code class="literal">SYNONYMS</code>, qui est le nom de base de son fichier de
    configuration  --  <code class="literal">my_synonyms</code> dans l'exemple ci-dessus.
    Le nom complet du fichier sera
    <code class="filename">$SHAREDIR/tsearch_data/my_synonyms.syn</code>
    (où <code class="literal">$SHAREDIR</code> correspond au répertoire des données
    partagées de l'installation de <span class="productname">PostgreSQL</span>).
    Le format du fichier est une ligne par mot à substituer, avec le mot suivi
    par son synonyme séparé par une espace blanche. Les lignes vierges et les
    espaces après les mots sont ignorées, les lettres majuscules sont mises
    en minuscules.
   </p><p>
    Le modèle <code class="literal">synonym</code> a aussi un paramètre optionnel, appelé
    <code class="literal">CaseSensitive</code>, qui vaut par défaut
    <code class="literal">false</code>.  Quand <code class="literal">CaseSensitive</code> vaut
    <code class="literal">false</code>, les mots dans le fichier des synonymes sont mis
    en minuscules, comme les jetons en entrée. Quand il vaut vrai, les mots et
    les jetons ne sont plus mis en minuscules, mais comparés tels quels..
   </p><p>
    Un astérisque (<code class="literal">*</code>) peut être placé à la fin d'un synonyme
    dans le fichier de configuration. Ceci indique que le synonyme est un
    préfixe. L'astérisque est ignoré quand l'entrée est utilisée dans
    <code class="function">to_tsvector()</code>, mais quand il est utilisé dans
    <code class="function">to_tsquery()</code>, le résultat sera un élément de la
    requête avec le marqueur de correspondance du préfixe (voir
    <a class="xref" href="textsearch-controls.html#TEXTSEARCH-PARSING-QUERIES" title="12.3.2. Analyser des requêtes">Section 12.3.2</a>). Par exemple, supposons
    que nous ayons ces entrées dans
    <code class="filename">$SHAREDIR/tsearch_data/synonym_sample.syn</code> :
    </p><pre class="programlisting">
postgres        pgsql
postgresql      pgsql
postgre pgsql
gogle   googl
indices index*
    </pre><p>
    Alors nous obtiendrons les résultats suivants :
    </p><pre class="screen">
mydb=# CREATE TEXT SEARCH DICTIONARY syn (template=synonym, synonyms='synonym_sample');
mydb=# SELECT ts_lexize('syn', 'indices');
 ts_lexize
-----------
 {index}
(1 row)

mydb=# CREATE TEXT SEARCH CONFIGURATION tst (copy=simple);
mydb=# ALTER TEXT SEARCH CONFIGURATION tst ALTER MAPPING FOR asciiword WITH syn;
mydb=# SELECT to_tsvector('tst', 'indices');
 to_tsvector
-------------
 'index':1
(1 row)

mydb=# SELECT to_tsquery('tst', 'indices');
 to_tsquery
------------
 'index':*
(1 row)

mydb=# SELECT 'indexes are very useful'::tsvector;
            tsvector
---------------------------------
 'are' 'indexes' 'useful' 'very'
(1 row)

mydb=# SELECT 'indexes are very useful'::tsvector @@ to_tsquery('tst', 'indices');
 ?column?
----------
 t
(1 row)
    </pre><p>
   </p></div>

### 12\.6\.4\. Dictionnaire thésaurus { id="TEXTSEARCH-THESAURUS" }

<div class="pgContent"><p>
    Un dictionnaire thésaurus (parfois abrégé en <acronym class="acronym">TZ</acronym>) est
    un ensemble de mots qui incluent des informations sur les relations des
    mots et des phrases, par exemple des termes plus lointains
    (<acronym class="acronym">BT</acronym>), plus proches (<acronym class="acronym">NT</acronym>), des termes
    préférés, des termes non aimés, des termes en relation, etc.
   </p><p>
    De façon simple, un dictionnaire thésaurus remplace tous les termes par des
    termes préférés et, en option, conserve les termes originaux pour l'indexage.
    L'implémentation actuelle du dictionnaire thésaurus par
    <span class="productname">PostgreSQL</span> est une extension du dictionnaire des
    synonymes avec un support additionnel des <em class="firstterm">phrases</em>. Un
    dictionnaire thésaurus nécessite un fichier de configuration au format
    suivant :

    </p><pre class="programlisting">
# ceci est un commentaire
mots(s) : mot(s) indexé(s)
d'autre(s) mot(s) : d'autre(s) mot(s) indexé(s)
...
    </pre><p>

    où le deux-points (<code class="symbol">:</code>) agit comme un délimiteur entre
    une phrase et son remplacement.
   </p><p>
    Un dictionnaire thésaurus utilise un <em class="firstterm">sous-dictionnaire</em>
    (qui est spécifié dans la configuration du dictionnaire) pour normaliser le
    texte en entrée avant la vérification des correspondances de phrases. Un
    seul sous-dictionnaire est sélectionnable. Une erreur est renvoyée si le
    sous-dictionnaire échoue dans la reconnaissance d'un mot. Dans ce cas, vous
    devez
    supprimer l'utilisation du mot ou le faire connaître au sous-dictionnaire.
    Vous pouvez placer un astérisque (<code class="symbol">*</code>) devant un mot indexé
    pour ignorer l'utilisation du sous-dictionnaire, mais tous les mots
    <span class="emphasis"><em>doivent</em></span> être connus du sous-dictionnaire.
   </p><p>
    Le dictionnaire thésaurus choisit la plus grande correspondance s'il existe
    plusieurs phrases correspondant à l'entrée.
   </p><p>
    Les mots spécifiques reconnus par le sous-dictionnaire ne peuvent pas être
    précisés ; à la place, utilisez <code class="literal">?</code> pour marquer tout
    emplacement où un terme courant peut apparaître. Par exemple, en supposant
    que <code class="literal">a</code> et <code class="literal">the</code> soient des termes courants
    d'après le sous-dictionnaire :

    </p><pre class="programlisting">
? one ? two : swsw
    </pre><p>

    correspond à <code class="literal">a one the two</code> et à <code class="literal">the one a
     two</code>. Les deux pourraient être remplacés par
    <code class="literal">swsw</code>.
   </p><p>
    Comme un dictionnaire thésaurus a la possibilité de reconnaître des phrases,
    il doit se rappeler son état et interagir avec l'analyseur. Un dictionnaire
    thésaurus utilise ces assignations pour vérifier s'il doit gérer le mot
    suivant ou arrêter l'accumulation. Le dictionnaire thésaurus doit être
    configuré avec attention. Par exemple, si le dictionnaire thésaurus s'occupe
    seulement du type de jeton <code class="literal">asciiword</code>, alors une définition
    du dictionnaire thésaurus comme <code class="literal">one 7</code> ne fonctionnera pas,
    car le type de jeton <code class="literal">uint</code> n'est pas affecté au dictionnaire
    thésaurus.
   </p><div class="caution"><h3 class="title">Attention</h3><p>
     Les thésaurus sont utilisés lors des indexages pour que toute modification
     dans les paramètres du dictionnaire thésaurus <span class="emphasis"><em>nécessite</em></span>
     un réindexage. Pour la plupart des autres types de dictionnaires, de petites
     modifications comme l'ajout ou la suppression de termes courants ne demandent
     pas un réindexage.
    </p></div></div>

#### 12\.6\.4\.1\. Configuration du thésaurus { id="TEXTSEARCH-THESAURUS-CONFIG" }

<div class="pgContent"><p>
     Pour définir un nouveau dictionnaire thésaurus, utilisez le modèle
     <code class="literal">thesaurus</code>. Par exemple :

     </p></div>

```sql
CREATE TEXT SEARCH DICTIONARY thesaurus_simple (
    TEMPLATE = thesaurus,
    DictFile = mythesaurus,
    Dictionary = pg_catalog.english_stem
);
     
```

<div class="pgContent"><p>

     Dans ce cas :
     </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
        <code class="literal">thesaurus_simple</code> est le nom du nouveau dictionnaire
       </p></li><li class="listitem" style="list-style-type: disc"><p>
        <code class="literal">mythesaurus</code> est le nom de base du fichier de
        configuration du thésaurus. (Son nom complet est
        <code class="filename">$SHAREDIR/tsearch_data/mythesaurus.ths</code>,
        où <code class="literal">$SHAREDIR</code> est remplacé par le répertoire des
        données partagées de l'installation.)
       </p></li><li class="listitem" style="list-style-type: disc"><p>
        <code class="literal">pg_catalog.english_stem</code> est le sous-dictionnaire (ici
        un stemmer Snowball anglais) à utiliser pour la normalisation du
        thésaurus. Notez que le sous-dictionnaire aura sa propre configuration
        (par exemple, les termes courants) qui n'est pas affichée ici.
       </p></li></ul></div><p>

     Maintenant, il est possible de lier le dictionnaire du thésaurus
     <code class="literal">thesaurus_simple</code> aux types de jetons désirés dans une
     configuration, par exemple :

     </p></div>

```sql
ALTER TEXT SEARCH CONFIGURATION russian
    ALTER MAPPING FOR asciiword, asciihword, hword_asciipart WITH thesaurus_simple;
     
```

<div class="pgContent"><p>
    </p></div>

#### 12\.6\.4\.2\. Exemple de thésaurus { id="TEXTSEARCH-THESAURUS-EXAMPLES" }

<div class="pgContent"><p>
     Considérez un thésaurus d'astronomie <code class="literal">thesaurus_astro</code>,
     contenant quelques combinaisons de mots d'astronomie :

     </p><pre class="programlisting">
supernovae stars : sn
crab nebulae : crab
     </pre><p>

     Ci-dessous, nous créons un dictionnaire et lions certains types de jetons
     à un thésaurus d'astronomie et à un stemmer anglais :

     </p></div>

```sql
CREATE TEXT SEARCH DICTIONARY thesaurus_astro (
    TEMPLATE = thesaurus,
    DictFile = thesaurus_astro,
    Dictionary = english_stem
);

ALTER TEXT SEARCH CONFIGURATION russian
    ALTER MAPPING FOR asciiword, asciihword, hword_asciipart WITH thesaurus_astro, english_stem;
     
```

<div class="pgContent"><p>

     Maintenant, nous pouvons voir comment cela fonctionne.
     <code class="function">ts_lexize</code> n'est pas très utile pour tester un thésaurus,
     car elle traite l'entrée en tant que simple jeton. À la place, nous pouvons
     utiliser <code class="function">plainto_tsquery</code> et
     <code class="function">to_tsvector</code> qui cassera les chaînes en entrée en
     plusieurs jetons :

     </p><pre class="screen">
SELECT plainto_tsquery('supernova star');
 plainto_tsquery
-----------------
 'sn'

SELECT to_tsvector('supernova star');
 to_tsvector
-------------
 'sn':1
     </pre><p>

     En principe, il est possible d'utiliser <code class="function">to_tsquery</code> si
     vous placez l'argument entre guillemets :

     </p><pre class="screen">
SELECT to_tsquery('''supernova star''');
 to_tsquery
------------
 'sn'
     </pre><p>

     Notez que <code class="literal">supernova star</code> établit une correspondance avec
     <code class="literal">supernovae stars</code> dans <code class="literal">thesaurus_astro</code>,
     car nous avions indiqué le stemmer <code class="literal">english_stem</code> dans la
     définition du thésaurus. Le stemmer a supprimé <code class="literal">e</code> et
     <code class="literal">s</code>.
    </p><p>
     Pour indexer la phrase originale ainsi que son substitut, incluez-le dans
     la partie droite de la définition :

     </p><pre class="screen">
supernovae stars : sn supernovae stars

SELECT plainto_tsquery('supernova star');
       plainto_tsquery
-----------------------------
 'sn' &amp; 'supernova' &amp; 'star'
     </pre><p>
    </p></div>

### 12\.6\.5\. Dictionnaire <span class="application">Ispell</span> { id="TEXTSEARCH-ISPELL-DICTIONARY" }

<div class="pgContent"><p>
    Le modèle de dictionnaire <span class="application">Ispell</span> ajoute le
    support
    des <em class="firstterm">dictionnaires morphologiques</em> qui peuvent
    normaliser plusieurs formes linguistiques différentes d'un mot en un même
    lexème. Par exemple, un dictionnaire <span class="application">Ispell</span>
    anglais peut établir une correspondance avec toutes les déclinaisons et
    conjugaisons du terme <code class="literal">bank</code>, c'est-à-dire
    <code class="literal">banking</code>, <code class="literal">banked</code>,
    <code class="literal">banks</code>,
    <code class="literal">banks'</code> et <code class="literal">bank's</code>.
   </p><p>
    La distribution standard de <span class="productname">PostgreSQL</span> n'inclut
    aucun des fichiers de configuration <span class="application">Ispell</span>. Les
    dictionnaires sont disponibles pour un grand nombre de langues à partir
    du <a class="ulink" href="https://www.cs.hmc.edu/~geoff/ispell.html" target="_top">site web Ispell</a>.
    De plus, certains formats de fichiers dictionnaires plus modernes sont
    supportés  --  <a class="ulink" href="https://en.wikipedia.org/wiki/MySpell" target="_top">MySpell</a> (OO &lt; 2.0.1)
    et <a class="ulink" href="https://hunspell.github.io/" target="_top">Hunspell</a>
    (OO &gt;= 2.0.2). Une large liste de dictionnaires est disponible sur le
    <a class="ulink" href="https://wiki.openoffice.org/wiki/Dictionaries" target="_top">Wiki d'OpenOffice
    </a>.
   </p><p>
    Pour créer un dictionnaire <span class="application">Ispell</span>, réalisez les
    étapes suivantes :
   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      télécharger les fichiers de configuration  de dictionnaires. Ces
      fichiers <span class="productname">OpenOffice</span> portent l'extension
      <code class="filename">.oxt</code>. Il est nécessaire d'extraire les fichiers
      <code class="filename">.aff</code> et <code class="filename">.dic</code>, et de changer
      ces extensions en <code class="filename">.affix</code> et
      <code class="filename">.dict</code>. Pour certains fichiers de dictionnaire, il
      faut aussi convertir les caractères en encodage UTF-8 avec les commandes
      suivantes (par exemple, pour le dictionnaire du norvégien) :
      </p><pre class="programlisting">
iconv -f ISO_8859-1 -t UTF-8 -o nn_no.affix nn_NO.aff
iconv -f ISO_8859-1 -t UTF-8 -o nn_no.dict nn_NO.dic
      </pre><p>
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      copier les fichiers dans le répertoire <code class="filename">$SHAREDIR/tsearch_data</code>
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      charger les fichiers dans PostgreSQL avec la commande suivante :
      </p><pre class="programlisting">
CREATE TEXT SEARCH DICTIONARY english_hunspell (
     TEMPLATE = ispell,
    DictFile = en_us,
    AffFile = en_us,
    Stopwords = english);
      </pre><p>
     </p></li></ul></div><p>
    Ici, <code class="literal">DictFile</code>, <code class="literal">AffFile</code> et
    <code class="literal">StopWords</code> indiquent les noms de base des fichiers
    dictionnaire, affixes et termes courants. Le fichier des termes courants
    a le même format qu'indiqué ci-dessus pour le type de dictionnaire
    <code class="literal">simple</code>. Le format des autres fichiers n'est pas indiqué
    ici, mais est disponible sur les sites web mentionnés ci-dessus.
   </p><p>
    Les dictionnaires Ispell reconnaissent habituellement un ensemble limité de
    mots, pour qu'ils puissent être suivis par un dictionnaire encore plus
    généraliste ; par exemple un dictionnaire Snowball qui reconnaît tout.
   </p><p>
    Le fichier <code class="filename">.affix</code> de <span class="application">Ispell</span>
    suit la structure suivante :
    </p><pre class="programlisting">
prefixes
flag *A:
    .           &gt;   RE      # Comme dans enter &gt; reenter
suffixes
flag T:
    E           &gt;   ST      # Comme dans late &gt; latest
    [^AEIOU]Y   &gt;   -Y,IEST # Comme dans dirty &gt; dirtiest
    [AEIOU]Y    &gt;   EST     # Comme dans gray &gt; grayest
    [^EY]       &gt;   EST     # Comme dans small &gt; smallest
    </pre><p>
   </p><p>
    Et le fichier <code class="filename">.dict</code> suit la structure suivante :
    </p><pre class="programlisting">
lapse/ADGRS
lard/DGRS
large/PRTY
lark/MRS
    </pre><p>
   </p><p>
    Le format du fichier <code class="filename">.dict</code> est :
    </p><pre class="programlisting">
basic_form/affix_class_name
    </pre><p>
   </p><p>
    Dans le fichier <code class="filename">.affix</code>, chaque règle d'affixe est décrite dans
    le format suivant :
    </p><pre class="programlisting">
condition &gt; [-stripping_letters,] adding_affix
    </pre><p>
   </p><p>
    Ici, une condition a un format similaire au format des expressions régulières.
    Elle peut comporter des groupements <code class="literal">[...]</code> et <code class="literal">[^...]</code>.
    Par exemple, <code class="literal">[AEIOU]Y</code> signifie que la dernière lettre du mot
    est <code class="literal">"y"</code> et que l'avant-dernière lettre est <code class="literal">"a"</code>,
    <code class="literal">"e"</code>, <code class="literal">"i"</code>, <code class="literal">"o"</code> ou <code class="literal">"u"</code>.
    <code class="literal">[^EY]</code> signifie que la dernière lettre n'est ni <code class="literal">"e"</code>
    ni <code class="literal">"y"</code>.
   </p><p>
    Les dictionnaires Ispell supportent la séparation des mots composés, une
    fonctionnalité intéressante. Notez que le fichier d'affixes doit indiquer
    une option spéciale qui marque les mots du dictionnaire qui peuvent
    participer à une formation composée :

    </p><pre class="programlisting">
compoundwords  controlled z
    </pre><p>

    Voici quelques exemples en norvégien :

    </p></div>

```sql
SELECT ts_lexize('norwegian_ispell', 'overbuljongterningpakkmesterassistent');
   {over,buljong,terning,pakk,mester,assistent}
SELECT ts_lexize('norwegian_ispell', 'sjokoladefabrikk');
   {sjokoladefabrikk,sjokolade,fabrikk}
    
```

<div class="pgContent"><p>
   </p><p>
    Le format <span class="application">MySpell</span> est un sous-ensemble du
    format <span class="application">Hunspell</span>. Le fichier
    <code class="filename">.affix</code> de <span class="application">Hunspell</span> suit la
    structure suivante :
    </p><pre class="programlisting">
PFX A Y 1
PFX A   0     re         .
SFX T N 4
SFX T   0     st         e
SFX T   y     iest       [^aeiou]y
SFX T   0     est        [aeiou]y
SFX T   0     est        [^ey]
    </pre><p>
   </p><p>
    La première ligne d'une classe d'affixe est l'en-tête. Les champs des
    règles d'affixes sont listés après l'en-tête.
   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      nom du paramètre (PFX ou SFX)
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      flag (nom de la classe d'affixe)
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      éliminer les caractères au début (au préfixe) ou à la fin (au suffixe)
      du mot
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      ajouter l'affixe
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      condition ayant un format similaire à celui des expressions régulières.
     </p></li></ul></div><p>
    Le fichier <code class="filename">.dict</code> ressemble au fichier <code class="filename">.dict</code> de
    <span class="application">Ispell</span> :
    </p><pre class="programlisting">
larder/M
lardy/RT
large/RSPMYT
largehearted
    </pre><p>
   </p><div class="note"><h3 class="title">Note</h3><p>
     <span class="application">MySpell</span> ne supporte pas les mots composés.
     <span class="application">Hunspell</span> a un support sophistiqué des mots
     composés. Actuellement, <span class="productname">PostgreSQL</span> implémente
     seulement les opérations basiques de Hunspell pour les mots composés.
    </p></div></div>

### 12\.6\.6\. Dictionnaire <span class="application">Snowball</span> { id="TEXTSEARCH-SNOWBALL-DICTIONARY" }

<div class="pgContent"><p>
    Le modèle de dictionnaire <span class="application">Snowball</span> est basé sur
    le projet de Martin Porter, inventeur du populaire algorithme stemming de
    Porter pour l'anglais. Snowball propose maintenant des algorithmes stemming
    pour un grand nombre de langues (voir le <a class="ulink" href="https://snowballstem.org/" target="_top">site Snowball</a> pour plus
    d'informations). Chaque algorithme sait comment réduire les variantes
    standard d'un mot vers une base, ou stem, en rapport avec la langue. Un
    dictionnaire Snowball réclame un paramètre <code class="literal">langue</code> pour
    identifier le stemmer à utiliser et, en option, un nom de fichier des
    <code class="literal">termes courants</code> donnant une liste de mots à éliminer.
    (Les listes de termes courants au standard
    <span class="productname">PostgreSQL</span>
    sont aussi fournies par le projet Snowball.) Par exemple, il existe un
    équivalent de la définition interne en

    </p></div>

```sql
CREATE TEXT SEARCH DICTIONARY english_stem (
    TEMPLATE = snowball,
    Language = english,
    StopWords = english
);
    
```

<div class="pgContent"><p>

    Le format du fichier des termes courants est identique à celui déjà expliqué.
   </p><p>
    Un dictionnaire <span class="application">Snowball</span> reconnaît tout, qu'il
    soit ou non capable de simplifier le mot, donc il doit être placé en fin de
    la liste des dictionnaires. Il est inutile de l'avoir avant tout autre
    dictionnaire, car un jeton ne passera jamais au prochain dictionnaire.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch-parsers.html" title="12.5. Analyseurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.5. Analyseurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/textsearch-dictionaries.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-configuration.html" title="12.7. Exemple de configuration">12.7. Exemple de configuration <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/textsearch-dictionaries.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
