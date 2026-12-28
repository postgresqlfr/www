---
title: "F.20. intarray -- manipuler des tableaux d'entiers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">intarray  --  manipuler des tableaux d'entiers</span><div class="supported-versions">Supported Versions: <a href="../18/intarray.html">18</a> / <a href="../17/intarray.html">17</a> / <strong>16</strong> / <a href="../15/intarray.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="intagg.html" title="F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/intarray.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="isn.html" title="F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)">F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.20\. intarray \-\- manipuler des tableaux d'entiers { id="INTARRAY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="intarray.html#INTARRAY-FUNCS-OPS">F.20.1. Fonctions et opérateurs d'<code class="filename">intarray</code></a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-INDEX">F.20.2. Support des index</a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-EXAMPLE">F.20.3. Exemple</a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-BENCHMARK">F.20.4. Tests de performance</a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-AUTHORS">F.20.5. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.31.2" class="indexterm"></a><p>
  Le module <code class="filename">intarray</code> fournit un certain nombre de
  fonctions et d'opérateurs utiles pour manipuler des tableaux d'entiers sans
  valeurs NULL. Il y a aussi un support pour les recherches par index en
  utilisant certains des opérateurs.
 </p><p>
  Toutes ces opérations rejeteront une erreur si un tableau fourni contient
  des éléments NULL.
 </p><p>
  La plupart des opérations sont seulement intéressantes pour des tableaux à
  une dimension. Bien qu'elles acceptent des tableaux à plusieurs dimensions,
  les données sont traitées comme s'il y avait un tableau linéaire.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.20\.1\. Fonctions et opérateurs d'<code class="filename">intarray</code> { id="INTARRAY-FUNCS-OPS" }

<div class="pgContent"><p>
   Les fonctions fournies par le module <code class="filename">intarray</code>
   sont affichées dans <a class="xref" href="intarray.html#INTARRAY-FUNC-TABLE" title="Tableau F.9. Fonctions intarray">Tableau F.9</a> alors que
   les opérateurs sont indiqués dans <a class="xref" href="intarray.html#INTARRAY-OP-TABLE" title="Tableau F.10. Opérateurs d'intarray">Tableau F.10</a>.
  </p><div class="table" id="INTARRAY-FUNC-TABLE"><p class="title"><strong>Tableau F.9. Fonctions <code class="filename">intarray</code></strong></p><div class="table-contents"><table class="table" summary="Fonctions intarray" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Function
       </p>
       <p>
        Description
       </p>
       <p>
        Example(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">icount</code> ( <code class="type">integer[]</code> )
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne le nombre d'éléments dans le tableau.
       </p>
       <p>
        <code class="literal">icount('{1,2,3}'::integer[])</code>
        → <code class="returnvalue">3</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">sort</code> ( <code class="type">integer[]</code>, <em class="parameter"><code>dir</code></em> <code class="type">text</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Trie le tableau par ordre croissant ou décroissant.
        <em class="parameter"><code>dir</code></em> doit valoir <code class="literal">asc</code>
        ou <code class="literal">desc</code>.
       </p>
       <p>
        <code class="literal">sort('{1,3,2}'::integer[], 'desc')</code>
        → <code class="returnvalue">{3,2,1}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">sort</code> ( <code class="type">integer[]</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.3.1.2.1" class="indexterm"></a>
        <code class="function">sort_asc</code> ( <code class="type">integer[]</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Trie par ordre croissant.
       </p>
       <p>
        <code class="literal">sort(array[11,77,44])</code>
        → <code class="returnvalue">{11,44,77}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.4.1.1.1" class="indexterm"></a>
        <code class="function">sort_desc</code> ( <code class="type">integer[]</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Trie par ordre décroissant.
       </p>
       <p>
        <code class="literal">sort_desc(array[11,77,44])</code>
        → <code class="returnvalue">{77,44,11}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.5.1.1.1" class="indexterm"></a>
        <code class="function">uniq</code> ( <code class="type">integer[]</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Supprime les doublons adjacents.
        Souvent utilisé avec <code class="function">sort</code> pour supprimer tous
        les doublons.
       </p>
       <p>
        <code class="literal">uniq('{1,2,2,3,1,1}'::integer[])</code>
        → <code class="returnvalue">{1,2,3,1}</code>
       </p>
       <p>
        <code class="literal">uniq(sort('{1,2,3,2,1}'::integer[]))</code>
        → <code class="returnvalue">{1,2,3}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.6.1.1.1" class="indexterm"></a>
        <code class="function">idx</code> ( <code class="type">integer[]</code>, <em class="parameter"><code>item</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne l'index du premier élément correspondant à <em class="parameter"><code>item</code></em>,
        ou 0 si pas de correspondance.
       </p>
       <p>
        <code class="literal">idx(array[11,22,33,22,11], 22)</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.7.1.1.1" class="indexterm"></a>
        <code class="function">subarray</code> ( <code class="type">integer[]</code>, <em class="parameter"><code>start</code></em> <code class="type">integer</code>, <em class="parameter"><code>len</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Extrait une partie d'un tableau depuis la position <em class="parameter"><code>start</code></em>,
        avec <em class="parameter"><code>len</code></em> éléments.
       </p>
       <p>
        <code class="literal">subarray('{1,2,3,2,1}'::integer[], 2, 3)</code>
        → <code class="returnvalue">{2,3,2}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">subarray</code> ( <code class="type">integer[]</code>, <em class="parameter"><code>start</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Extrait une partie de tableau en commençant à la position <em class="parameter"><code>start</code></em>.
       </p>
       <p>
        <code class="literal">subarray('{1,2,3,2,1}'::integer[], 2)</code>
        → <code class="returnvalue">{2,3,2,1}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.31.7.3.2.2.9.1.1.1" class="indexterm"></a>
        <code class="function">intset</code> ( <code class="type">integer</code> )
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Crée un tableau d'un seul élément.
       </p>
       <p>
        <code class="literal">intset(42)</code>
        → <code class="returnvalue">{42}</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="table" id="INTARRAY-OP-TABLE"><p class="title"><strong>Tableau F.10. Opérateurs d'<code class="filename">intarray</code></strong></p><div class="table-contents"><table class="table" summary="Opérateurs d'intarray" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">&amp;&amp;</code> <code class="type">integer[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que les tableaux se recoupent (ont-ils au moins un élément en commun) ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">@&gt;</code> <code class="type">integer[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau contient le tableau de droite ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">&lt;@</code> <code class="type">integer[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau de gauche est contenu dans le tableau de droite ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type"></code> <code class="literal">#</code> <code class="type">integer[]</code>
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne le nombre d'éléments dans le tableau.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">#</code> <code class="type">integer</code>
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne l'indice du premier élément du tableau correspondant à
        l'argument de droite, ou 0 s'il n'y a pas de correspondance.
        (Identique à la fonction <code class="function">idx</code>.)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">+</code> <code class="type">integer</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Ajoute un élement en fin de tableau.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">+</code> <code class="type">integer[]</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Concatène les tableaux.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">-</code> <code class="type">integer</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Supprime les entrées correspondantes à l'argument de droite dans le tableau.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">-</code> <code class="type">integer[]</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Supprime les éléments du tableau de droite dans le tableau de gauche.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">|</code> <code class="type">integer</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Calcule l'union des arguments.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">|</code> <code class="type">integer[]</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Calcule l'union des tableaux en arguments.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">&amp;</code> <code class="type">integer[]</code>
        → <code class="returnvalue">integer[]</code>
       </p>
       <p>
        Calcule l'intersection des tableaux en arguments.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">integer[]</code> <code class="literal">@@</code> <code class="type">query_int</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau satisfait la requête ? (voir ci-dessous)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">query_int</code> <code class="literal">~~</code> <code class="type">integer[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau satisfait la requête ? (commuteur pour <code class="literal">@@</code>)
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les opérateurs <code class="literal">&amp;&amp;</code>, <code class="literal">@&gt;</code> et
   <code class="literal">&lt;@</code> sont équivalents aux opérateurs internes
   <span class="productname">PostgreSQL</span> de même nom, sauf qu'ils travaillent
   sur des tableaux d'entiers, sans valeurs NULL, alors que les opérateurs
   internes travaillent sur des tableaux de tout type. Cette restriction les
   rend plus rapides que les opérateurs internes dans de nombreux cas.
  </p><p>
   Les opérateurs <code class="literal">@@</code> et <code class="literal">~~</code> testent si
   un tableau satisfait une <em class="firstterm">requête</em>, qui est exprimée
   comme une valeur d'un type de données spécialisé <code class="type">query_int</code>. Une
   <em class="firstterm">requête</em> consiste en des valeurs de type integer qui
   sont vérifiées avec les éléments du tableau, parfois combinées en utilisant
   les opérateurs <code class="literal">&amp;</code> (AND), <code class="literal">|</code> (OR)
   et <code class="literal">!</code> (NOT). Les parenthèses peuvent être utilisées si
   nécessaire. Par exemple, la requête <code class="literal">1&amp;(2|3)</code> établit
   une correspondance avec les tableaux qui contiennent 1 et aussi soit 2 soit
   3.
  </p></div>

### F\.20\.2\. Support des index { id="INTARRAY-INDEX" }

<div class="pgContent"><p>
   <code class="filename">intarray</code> fournit un support d'index pour les opérateurs
   <code class="literal">&amp;&amp;</code>, <code class="literal">@&gt;</code>
   et <code class="literal">@@</code>, ainsi que pour l'égalité de tableaux.
  </p><p>
   Deux classes d'opérateurs pour index GiST, avec paramètres, sont fournies :
   <code class="literal">gist__int_ops</code> (utilisé par défaut) convient pour des
   tableaux d'ensembles de données de petites et moyennes tailles alors que
   <code class="literal">gist__intbig_ops</code> utilise une signature plus importante
   et est donc plus intéressant pour indexer des gros ensembles de données.
   (c'est-à-dire les colonnes contenant un grand nombre de valeurs de tableaux
   distinctes). L'implantation utilise une structure de données RD-tree avec
   une compression interne à perte.
  </p><p>
   <code class="literal">gist__int_ops</code> donne une approximation d'un ensemble
   d'entiers sous forme d'un tableau d'intervalles d'entiers. Son paramètre
   entier optionnel <code class="literal">numranges</code> détermine le nombre maximal
   d'intervalles dans une clé d'index. La valeur par défaut de
   <code class="literal">numranges</code> est 100. Les valeurs valides sont entre 1 et
   253. Utiliser des tableaux plus grands comme clés d'index GiST entraîne une
   recherche plus précise (en parcourant une fraction plus petite de l'index
   et donc moins de pages de la table), au détriment d'un index plus gros.
  </p><p>
   <code class="literal">gist__intbig_ops</code> donne une approximation d'un ensemble
   d'entiers sous forme d'une signature bitmap. Son paramètre entier optionnel
   <code class="literal">siglen</code> détermine la taille de la signature en octets. La
   taille de signature par défaut est 16 octets. Les valeurs valides pour la
   taille de signature est entre 1 et 2024 octets. Une signature plus longue
   entraîne une recherche plus précise (en parcourant une fraction plus petite
   de l'index et donc moins de pages de la table), au détriment d'un index
   plus gros.
  </p><p>
   Il y a aussi une classe d'opérateurs GIN,<code class="literal">gin__int_ops</code>
   supportant les mêmes opérateurs ainsi que <code class="literal">&lt;@</code>,
   mais qui n'est pas disponible par défaut.
  </p><p>
   Le choix d'un indexage GiST ou IN dépend des caractéristiques relatives
   de performance qui sont discutées ailleurs.
  </p></div>

### F\.20\.3\. Exemple { id="INTARRAY-EXAMPLE" }

```sql
-- un message peut être dans un ou plusieurs « sections »
CREATE TABLE message (mid INT PRIMARY KEY, sections INT[], ...);

-- crée un index spécialisé avec une signature de longueur 32 octets
CREATE INDEX message_rdtree_idx ON message USING GIST (sections gist__intbig_ops (siglen=32));

-- sélectionne les messages dans la section 1 ou 2 - opérateur OVERLAP
SELECT message.mid FROM message WHERE message.sections && '{1,2}';

-- sélectionne les messages dans sections 1 et 2 - opérateur CONTAINS
SELECT message.mid FROM message WHERE message.sections @> '{1,2}';

-- idem, en utilisant l'opérateur QUERY
SELECT message.mid FROM message WHERE message.sections @@ '1&2'::query_int;
  
```

### F\.20\.4\. Tests de performance { id="INTARRAY-BENCHMARK" }

<div class="pgContent"><p>
   Le répertoire des sources (<code class="filename">contrib/intarray/bench</code>)
   contient une suite de tests de performance, qui peut être exécutée sur un
   serveur <span class="productname">PostgreSQL</span> déjà installé. (Cela
   nécessite aussi l'installation de <code class="filename">DBD::Pg</code>.). Pour
   l'exécuter :
  </p><pre class="programlisting">
   cd .../contrib/intarray/bench
   createdb TEST
   psql -c "CREATE EXTENSION intarray" TEST
   ./create_test.pl | psql TEST
   ./bench.pl
  </pre><p>
   Le script <code class="filename">bench.pl</code> contient un grand nombre d'options.
   Elles sont affichées quand il est exécuté sans arguments.
  </p></div>

### F\.20\.5\. Auteurs { id="INTARRAY-AUTHORS" }

<div class="pgContent"><p>
   Ce travail a été réalisé par Teodor Sigaev (<code class="email">&lt;<a class="email" href="mailto:teodor@sigaev.ru">teodor@sigaev.ru</a>&gt;</code>)
   et Oleg Bartunov (<code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>). Voir le
   <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist" target="_top">site de
    GiST</a> pour des informations supplémentaires. Andrey Oktyabrski a fait
   un gros travail en ajoutant de nouvelles fonctions et opérateurs.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="intagg.html" title="F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/intarray.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="isn.html" title="F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)">F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/intarray.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/intarray.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
