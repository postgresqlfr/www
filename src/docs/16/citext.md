---
title: "F.10. citext -- un type chaîne de caractères insensible à la casse"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">citext  --  un type chaîne de caractères insensible à la casse</span><div class="supported-versions">Supported Versions: <a href="../18/citext.html">18</a> / <a href="../17/citext.html">17</a> / <strong>16</strong> / <a href="../15/citext.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="btree-gist.html" title="F.9. btree_gist  --  classes d&#x27;opérateurs GiST pour un comportement de type
  B-tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.9. btree_gist  --  classes d&#x27;opérateurs GiST pour un comportement de type
  B-tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/citext.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="cube.html" title="F.11. cube  --  un type de données cube multidimensionnel">F.11. cube  --  un type de données cube multidimensionnel <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.10\. citext \-\- un type chaîne de caractères insensible à la casse { id="CITEXT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="citext.html#CITEXT-RATIONALE">F.10.1. Intérêt</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-HOW-TO-USE-IT">F.10.2. Comment l'utiliser</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-STRING-COMPARISON-BEHAVIOR">F.10.3. Comportement des comparaisons de chaînes</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-LIMITATIONS">F.10.4. Limitations</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-AUTHOR">F.10.5. Auteur</a></span></dt></dl></div><a id="id-1.11.7.21.2" class="indexterm"></a><p>
  Le module <code class="filename">citext</code> fournit un type chaîne de caractères
  insensible à la casse, <code class="type">citext</code>. En réalité, il appelle en interne
  la fonction <code class="function">lower</code> lorsqu'il compare des valeurs. Dans
  les autres cas, il se comporte presque exactement comme le type
  <code class="type">text</code>.
 </p><div class="tip"><h3 class="title">Astuce</h3><p>
   Utilisez des <em class="firstterm">collations non déterministes</em> (voir
   <a class="xref" href="collation.html#COLLATION-NONDETERMINISTIC" title="24.2.2.4. Collations non déterministes">Section 24.2.2.4</a>) plutôt que ce module. Elles
   peuvent être utilisées pour les comparaisons insensibles à la casse,
   insensibles aux accents, ainsi que d'autres combinaisons, et elles
   gèrent aussi correctement un plus grand nombre de spécificités d'Unicode.
  </p></div><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut
  <code class="literal">CREATE</code> sur la base de données courante.
 </p></div>

### F\.10\.1\. Intérêt { id="CITEXT-RATIONALE" }

<div class="pgContent"><p>
   L'approche standard pour effectuer des rapprochements insensibles à
   la casse avec <span class="productname">PostgreSQL</span> était d'utiliser la fonction
   <code class="function">lower</code> pour comparer des valeurs. Par exemple :

   </p></div>

```sql
   SELECT * FROM tab WHERE lower(col) = LOWER(?);
   
```

<div class="pgContent"><p>
  </p><p>
   Ceci fonctionne plutôt bien, mais présente quelques inconvénients :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Cela rend les ordres SQL bavards, et vous devez sans arrêt vous souvenir
     d'utiliser la fonction <code class="function">lower</code> à la fois sur la
     colonne et la valeur de la requête.
    </p></li><li class="listitem"><p>
     Cela n'utilise pas les index, à moins que vous ne créiez un index
     fonctionnel avec la fonction <code class="function">lower</code>.
    </p></li><li class="listitem"><p>
     Si vous déclarez une colonne  <code class="literal">UNIQUE</code> ou <code class="literal">PRIMARY
      KEY</code>, l'index généré implicitement est sensible à la casse. Il
     est donc inutile pour des recherches insensibles à la casse, et il ne va
     pas garantir l'unicité de manière insensible à la casse.
    </p></li></ul></div><p>
   Le type de données <code class="type">citext</code> vous permet d'éviter les appels à
   <code class="function">lower</code> dans les requêtes SQL, et peut rendre une clé
   primaire insensible à la casse. <code class="type">citext</code> tient compte de la
   locale, comme <code class="type">text</code>, ce qui signifie que la comparaison entre
   caractères majuscules et minuscules dépend des règles de la locale
   paramétrée par <code class="literal">LC_CTYPE</code> de la base de données.
   Ici également, le comportement est identique à l'utilisation de la
   fonction <code class="function">lower</code> dans les requêtes. Mais comme cela est fait de
   manière transparente par le type de données, vous n'avez pas à vous souvenir
   de faire quelque chose de particulier dans vos requêtes.
  </p></div>

### F\.10\.2\. Comment l'utiliser { id="CITEXT-HOW-TO-USE-IT" }

<div class="pgContent"><p>
   Voici un exemple simple d'utilisation :

   </p></div>

```sql
   CREATE TABLE users (
       nick CITEXT PRIMARY KEY,
       pass TEXT   NOT NULL
   );

   INSERT INTO users VALUES ( 'larry',  sha256(random()::text::bytea) );
   INSERT INTO users VALUES ( 'Tom',    sha256(random()::text::bytea) );
   INSERT INTO users VALUES ( 'Damian', sha256(random()::text::bytea) );
   INSERT INTO users VALUES ( 'NEAL',   sha256(random()::text::bytea) );
   INSERT INTO users VALUES ( 'Bjørn',  sha256(random()::text::bytea) );

   SELECT * FROM users WHERE nick = 'Larry';
   
```

<div class="pgContent"><p>

   L'ordre <code class="command">SELECT</code> va renvoyer un enregistrement, bien que
   la colonne <code class="structfield">nick</code> ait été positionnée à
   <code class="literal">larry</code> et que la requête soit pour
   <code class="literal">Larry</code>.
  </p></div>

### F\.10\.3\. Comportement des comparaisons de chaînes { id="CITEXT-STRING-COMPARISON-BEHAVIOR" }

<div class="pgContent"><p>
   <code class="type">citext</code> réalise des comparaisons en convertissant chaque chaîne
   en minuscule (comme si <code class="function">lower</code> avait été appelé) puis en
   comparant normalement les résultats. Du coup, deux chaînes sont considérées
   égales si <code class="function">lower</code> donne un résultat identique pour elles.
  </p><p>
   Afin d'émuler un tri insensible à la casse de la manière la plus
   fidèle possible, il existe des versions spécifiques à <code class="type">citext</code>
   de plusieurs opérateurs et fonctions de traitement de chaînes.
   Ainsi, par exemple, les opérateurs pour les expressions rationnelles
   <code class="literal">~</code> et <code class="literal">~*</code> ont le même comportement quand
   ils sont appliqués au type <code class="type">citext</code> : ils comparent tous
   les deux de manière insensible à la casse.
   Cela est aussi vrai pour <code class="literal">!~</code> et <code class="literal">!~*</code>,
   et également pour les opérateurs
   <code class="literal">LIKE</code>, <code class="literal">~~</code>,
   <code class="literal">~~*</code>, et
   <code class="literal">!~~</code> et <code class="literal">!~~*</code>. Si vous voulez faire une
   comparaison sensible à la casse, vous pouvez convertir dans un
   <code class="type">text</code>.
  </p><p>
   De la même façon, toutes les fonctions ci-dessous font une comparaison
   insensible à la casse si leurs arguments sont de type
   <code class="type">citext</code> :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="function">regexp_match()</code>
    </p></li><li class="listitem"><p>
     <code class="function">regexp_matches()</code>
    </p></li><li class="listitem"><p>
     <code class="function">regexp_replace()</code>
    </p></li><li class="listitem"><p>
     <code class="function">regexp_split_to_array()</code>
    </p></li><li class="listitem"><p>
     <code class="function">regexp_split_to_table()</code>
    </p></li><li class="listitem"><p>
     <code class="function">replace()</code>
    </p></li><li class="listitem"><p>
     <code class="function">split_part()</code>
    </p></li><li class="listitem"><p>
     <code class="function">strpos()</code>
    </p></li><li class="listitem"><p>
     <code class="function">translate()</code>
    </p></li></ul></div><p>
   Pour les fonctions regexp, si vous voulez effectuer des comparaisons
   sensibles à la casse, vous pouvez positionner l'indicateur <span class="quote">« <span class="quote">c</span> »</span>
   pour forcer une comparaison sensible à la casse.  Sinon, si vous souhaitez
   un comportement sensible à la casse, vous devez convertir dans un type
   <code class="type">text</code> avant d'utiliser une de ces fonctions.
  </p></div>

### F\.10\.4\. Limitations { id="CITEXT-LIMITATIONS" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Le comportement de <code class="type">citext</code> sur la sensibilité à la
     casse dépend du paramètre
     <code class="literal">LC_CTYPE</code> de votre base de données. Par conséquent,
     la manière dont il compare les valeurs est fixée lorsque la base
     de données est créée.
     Il n'est pas réellement insensible à la casse dans les termes définis par
     le standard Unicode.
     En pratique, ce que cela signifie est que, tant que vous êtes satisfait
     de votre tri, vous devriez être satisfait des comparaisons de
     <code class="type">citext</code>. Mais si vous avez des données stockées dans
     différentes langues dans votre base, des utilisateurs de certains langages
     pourraient trouver que les résultats de leurs requêtes sont inattendus
     si le tri est déterminé pour un autre langage.
    </p></li><li class="listitem"><p>
     À partir de <span class="productname">PostgreSQL</span>, vous pouvez attacher
     une clause <code class="literal">COLLATE</code> aux colonnes <code class="type">citext</code>
     ou à une valeur. Actuellement, les opérateurs <code class="type">citext</code> honoreront
     une valeur <code class="literal">COLLATE</code> différente de la valeur par défaut lors
     de la comparaison de chaînes. Par contre, la mise en minuscule se fait
     toujours à partir de la configuration <code class="literal">LC_CTYPE</code> de la
     base de données (c'est-à-dire comme si <code class="literal">COLLATE "default"</code>
     avait été donné). Cela pourrait changer dans une prochaine version pour que
     les deux étapes suivent la clause <code class="literal">COLLATE</code>.
    </p></li><li class="listitem"><p>
     <code class="type">citext</code> n'est pas aussi performant que <code class="type">text</code>
     parce que les fonctions opérateurs et les fonctions de comparaison B-tree
     doivent faire des copies des données et les convertir en minuscules pour
     les comparaisons. De plus, seul <code class="type">text</code> accepte la déduplication
     dans un B-Tree. Néanmoins, <code class="type">citext</code> est légèrement plus efficace
     qu'utiliser <code class="function">lower</code> pour obtenir des comparaisons
     insensibles à la casse.
    </p></li><li class="listitem"><p>
     <code class="type">citext</code> n'aide pas réellement dans un certain contexte.
     Vos données doivent être comparées de manière sensible à la casse dans
     certains contextes, et de manière insensible à la casse dans d'autres
     contextes. La réponse habituelle à cette question est d'utiliser le type
     <code class="type">text</code> et d'utiliser manuellement la fonction
     <code class="function">lower</code> lorsque vous avez besoin d'une comparaison
     insensible à la casse ; ceci fonctionne très bien si vous avez besoin
     peu fréquemment  de comparaisons insensibles à la casse. Si vous avez
     besoin de comparaisons insensibles à la casse la plupart du temps, pensez
     à stocker les données en <code class="type">citext</code> et à convertir explicitement
     les colonnes en <code class="type">text</code> quand vous voulez une comparaison
     sensible à la casse. Dans les deux situations, vous aurez besoin de deux
     index si vous voulez que les deux types de  recherche soient rapides.
    </p></li><li class="listitem"><p>
     Le schéma contenant les opérateurs <code class="type">citext</code> doit être dans
     le <code class="varname">search_path</code> (généralement
     <code class="literal">public</code>) ; dans le cas contraire, les
     opérateurs <code class="type">text</code> sensibles à la casse seront
     appelés.
    </p></li><li class="listitem"><p>
     L'approche consistant à mettre en minuscules les chaînes pour les
     comparer ne gère pas correctement certains cas spéciaux d'Unicode,
     par exemple quand une lettre majuscule a deux équivalents en lettres
     minuscules. Unicode distingue la <em class="firstterm">correspondance de casse</em>
     du <em class="firstterm">pli de casse</em> pour cette raison.
     Utilisez les collations non déterministes au lieu de <code class="type">citext</code>
     pour gérer ça correctement.
    </p></li></ul></div></div>

### F\.10\.5\. Auteur { id="CITEXT-AUTHOR" }

<div class="pgContent"><p>
   David E. Wheeler <code class="email">&lt;<a class="email" href="mailto:david@kineticode.com">david@kineticode.com</a>&gt;</code>
  </p><p>
   Inspiré par le module original <code class="type">citext</code> par Donald Fraser.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="btree-gist.html" title="F.9. btree_gist  --  classes d&#x27;opérateurs GiST pour un comportement de type
  B-tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.9. btree_gist  --  classes d&#x27;opérateurs GiST pour un comportement de type
  B-tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/citext.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="cube.html" title="F.11. cube  --  un type de données cube multidimensionnel">F.11. cube  --  un type de données cube multidimensionnel <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/citext.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/citext.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
