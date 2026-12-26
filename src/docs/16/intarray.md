<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.20. intarray -- manipuler des tableaux d'entiers</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="intagg.html" title="F.19. intagg -- agrégateur et énumérateur d'entiers" /><link rel="next" href="isn.html" title="F.21. isn -- types de données pour les nombres du standard international (ISBN, EAN, UPC, etc.)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">intarray  --  manipuler des tableaux d'entiers</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="intagg.html" title="F.19. intagg  --  agrégateur et énumérateur d'entiers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="isn.html" title="F.21. isn  --  types de données pour les nombres du standard international&#10;  (ISBN, EAN, UPC, etc.)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.19. intagg  --  agrégateur et énumérateur d'entiers </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.)</td></tr></table></div><div class="sect1" id="INTARRAY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.20. intarray  --  manipuler des tableaux d'entiers <a href="#INTARRAY" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="intarray.html#INTARRAY-FUNCS-OPS">F.20.1. Fonctions et opérateurs d'<code class="filename">intarray</code></a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-INDEX">F.20.2. Support des index</a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-EXAMPLE">F.20.3. Exemple</a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-BENCHMARK">F.20.4. Tests de performance</a></span></dt><dt><span class="sect2"><a href="intarray.html#INTARRAY-AUTHORS">F.20.5. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.31.2" class="indexterm"></a><p>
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
 </p><div class="sect2" id="INTARRAY-FUNCS-OPS"><div class="titlepage"><div><div><h3 class="title">F.20.1. Fonctions et opérateurs d'<code class="filename">intarray</code> <a href="#INTARRAY-FUNCS-OPS" class="id_link">#</a></h3></div></div></div><p>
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
  </p></div><div class="sect2" id="INTARRAY-INDEX"><div class="titlepage"><div><div><h3 class="title">F.20.2. Support des index <a href="#INTARRAY-INDEX" class="id_link">#</a></h3></div></div></div><p>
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
  </p></div><div class="sect2" id="INTARRAY-EXAMPLE"><div class="titlepage"><div><div><h3 class="title">F.20.3. Exemple <a href="#INTARRAY-EXAMPLE" class="id_link">#</a></h3></div></div></div><pre class="programlisting">
-- un message peut être dans un ou plusieurs <span class="quote">« <span class="quote">sections</span> »</span>
CREATE TABLE message (mid INT PRIMARY KEY, sections INT[], ...);

-- crée un index spécialisé avec une signature de longueur 32 octets
CREATE INDEX message_rdtree_idx ON message USING GIST (sections gist__intbig_ops (siglen=32));

-- sélectionne les messages dans la section 1 ou 2 - opérateur OVERLAP
SELECT message.mid FROM message WHERE message.sections &amp;&amp; '{1,2}';

-- sélectionne les messages dans sections 1 et 2 - opérateur CONTAINS
SELECT message.mid FROM message WHERE message.sections @&gt; '{1,2}';

-- idem, en utilisant l'opérateur QUERY
SELECT message.mid FROM message WHERE message.sections @@ '1&amp;2'::query_int;
  </pre></div><div class="sect2" id="INTARRAY-BENCHMARK"><div class="titlepage"><div><div><h3 class="title">F.20.4. Tests de performance <a href="#INTARRAY-BENCHMARK" class="id_link">#</a></h3></div></div></div><p>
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
  </p></div><div class="sect2" id="INTARRAY-AUTHORS"><div class="titlepage"><div><div><h3 class="title">F.20.5. Auteurs <a href="#INTARRAY-AUTHORS" class="id_link">#</a></h3></div></div></div><p>
   Ce travail a été réalisé par Teodor Sigaev (<code class="email">&lt;<a class="email" href="mailto:teodor@sigaev.ru">teodor@sigaev.ru</a>&gt;</code>)
   et Oleg Bartunov (<code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>). Voir le
   <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist" target="_top">site de
    GiST</a> pour des informations supplémentaires. Andrey Oktyabrski a fait
   un gros travail en ajoutant de nouvelles fonctions et opérateurs.
  </p></div></div></div></body></html>