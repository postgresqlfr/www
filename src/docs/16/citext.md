<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.10. citext -- un type chaîne de caractères insensible à la casse</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="btree-gist.html" title="F.9. btree_gist -- classes d'opérateurs GiST pour un comportement de type B-tree" /><link rel="next" href="cube.html" title="F.11. cube -- un type de données cube multidimensionnel" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">citext  --  un type chaîne de caractères insensible à la casse</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="btree-gist.html" title="F.9. btree_gist  --  classes d'opérateurs GiST pour un comportement de type&#10;  B-tree">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="cube.html" title="F.11. cube  --  un type de données cube multidimensionnel">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.9. btree_gist  --  classes d'opérateurs GiST pour un comportement de type
  B-tree </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.11. cube  --  un type de données cube multidimensionnel</td></tr></table></div><div class="sect1" id="CITEXT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.10. citext  --  un type chaîne de caractères insensible à la casse <a href="#CITEXT" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="citext.html#CITEXT-RATIONALE">F.10.1. Intérêt</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-HOW-TO-USE-IT">F.10.2. Comment l'utiliser</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-STRING-COMPARISON-BEHAVIOR">F.10.3. Comportement des comparaisons de chaînes</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-LIMITATIONS">F.10.4. Limitations</a></span></dt><dt><span class="sect2"><a href="citext.html#CITEXT-AUTHOR">F.10.5. Auteur</a></span></dt></dl></div><a id="id-1.11.7.21.2" class="indexterm"></a><p>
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
 </p><div class="sect2" id="CITEXT-RATIONALE"><div class="titlepage"><div><div><h3 class="title">F.10.1. Intérêt <a href="#CITEXT-RATIONALE" class="id_link">#</a></h3></div></div></div><p>
   L'approche standard pour effectuer des rapprochements insensibles à
   la casse avec <span class="productname">PostgreSQL</span> était d'utiliser la fonction
   <code class="function">lower</code> pour comparer des valeurs. Par exemple :

   </p><pre class="programlisting">
   SELECT * FROM tab WHERE lower(col) = LOWER(?);
   </pre><p>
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
  </p></div><div class="sect2" id="CITEXT-HOW-TO-USE-IT"><div class="titlepage"><div><div><h3 class="title">F.10.2. Comment l'utiliser <a href="#CITEXT-HOW-TO-USE-IT" class="id_link">#</a></h3></div></div></div><p>
   Voici un exemple simple d'utilisation :

   </p><pre class="programlisting">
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
   </pre><p>

   L'ordre <code class="command">SELECT</code> va renvoyer un enregistrement, bien que
   la colonne <code class="structfield">nick</code> ait été positionnée à
   <code class="literal">larry</code> et que la requête soit pour
   <code class="literal">Larry</code>.
  </p></div><div class="sect2" id="CITEXT-STRING-COMPARISON-BEHAVIOR"><div class="titlepage"><div><div><h3 class="title">F.10.3. Comportement des comparaisons de chaînes <a href="#CITEXT-STRING-COMPARISON-BEHAVIOR" class="id_link">#</a></h3></div></div></div><p>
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
  </p></div><div class="sect2" id="CITEXT-LIMITATIONS"><div class="titlepage"><div><div><h3 class="title">F.10.4. Limitations <a href="#CITEXT-LIMITATIONS" class="id_link">#</a></h3></div></div></div><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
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
    </p></li></ul></div></div><div class="sect2" id="CITEXT-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.10.5. Auteur <a href="#CITEXT-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   David E. Wheeler <code class="email">&lt;<a class="email" href="mailto:david@kineticode.com">david@kineticode.com</a>&gt;</code>
  </p><p>
   Inspiré par le module original <code class="type">citext</code> par Donald Fraser.
  </p></div></div></div></body></html>