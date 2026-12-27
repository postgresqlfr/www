---
title: "F.17. fuzzystrmatch"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">fuzzystrmatch</span><div class="supported-versions">Supported Versions: <a href="../18/fuzzystrmatch.html">18</a> / <a href="../17/fuzzystrmatch.html">17</a> / <a href="../16/fuzzystrmatch.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="file-fdw.html" title="F.16. file_fdw">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="hstore.html" title="F.18. hstore">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.16. file_fdw </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> F.18. hstore</td></tr></table></div></div>

## F\.17\. fuzzystrmatch { id="FUZZYSTRMATCH" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="fuzzystrmatch.html#id-1.11.7.27.6">F.17.1. Soundex</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#id-1.11.7.27.7">F.17.2. Levenshtein</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#id-1.11.7.27.8">F.17.3. Metaphone</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#id-1.11.7.27.9">F.17.4. Double Metaphone</a></span></dt></dl></div><a id="id-1.11.7.27.2" class="indexterm"></a><p>
  Le module <code class="filename">fuzzystrmatch</code> fournit diverses fonctions qui
  permettent de déterminer les similarités et la distance entre des chaînes.
 </p><div class="caution"><h3 class="title">Attention</h3><p>
   À présent, les <code class="function">soundex</code>, <code class="function">metaphone</code>,
   <code class="function">dmetaphone</code> et <code class="function">dmetaphone_alt</code> ne
   fonctionnent pas correctement avec les encodages multi-octets (comme
   l'UTF-8).
  </p></div><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.17\.1\. Soundex { id="id-1.11.7.27.6" }

<div class="pgContent"><p>
   Le système Soundex est une méthode qui permet d'associer des noms (ou des
   mots) dont la prononciation est proche en les convertissant dans le même
   code. Elle a été utilisée à l'origine par le « United States
   Census » en 1880, 1900 et 1910. Soundex n'est pas très utile
   pour les noms qui ne sont pas anglais.
  </p><p>
   Le module <code class="filename">fuzzystrmatch</code> fournit deux fonctions pour
   travailler avec des codes Soundex :
  </p><a id="id-1.11.7.27.6.4" class="indexterm"></a><a id="id-1.11.7.27.6.5" class="indexterm"></a><pre class="synopsis">
   soundex(text) returns text
   difference(text, text) returns int
  </pre><p>
   La fonction <code class="function">soundex</code> convertit une chaîne en son code
   Soundex. La fonction <code class="function">difference</code> convertit deux chaînes
   en leurs codes Soundex, puis rapporte le nombre de positions de code
   correspondant. Comme les codes Soundex ont quatre caractères, le résultat
   va de zéro à quatre. Zéro correspond à aucune correspondance, quatre à une
   correspondance exacte. (Du coup, la fonction est mal nommée  -- 
   <code class="function">similarity</code> aurait été un meilleur nom.)
  </p><p>
   Voici quelques exemples d'utilisation :
  </p><pre class="programlisting">
SELECT soundex('hello world!');

SELECT soundex('Anne'), soundex('Ann'), difference('Anne', 'Ann');
SELECT soundex('Anne'), soundex('Andrew'), difference('Anne', 'Andrew');
SELECT soundex('Anne'), soundex('Margaret'), difference('Anne', 'Margaret');

CREATE TABLE s (nm text);

INSERT INTO s VALUES ('john');
INSERT INTO s VALUES ('joan');
INSERT INTO s VALUES ('wobbly');
INSERT INTO s VALUES ('jack');

SELECT * FROM s WHERE soundex(nm) = soundex('john');

SELECT * FROM s WHERE difference(s.nm, 'john') &gt; 2;
  </pre></div>

### F\.17\.2\. Levenshtein { id="id-1.11.7.27.7" }

<div class="pgContent"><p>
   Cette fonction calcule la distance de Levenshtein entre deux chaînes :
  </p><a id="id-1.11.7.27.7.3" class="indexterm"></a><a id="id-1.11.7.27.7.4" class="indexterm"></a><pre class="synopsis">
   levenshtein(text source, text target, int ins_cost, int del_cost, int sub_cost) returns int
   levenshtein(text source, text target) returns int
   levenshtein_less_equal(text source, text target, int ins_cost, int del_cost, int sub_cost, int max_d) returns int
   levenshtein_less_equal(text source, text target, int max_d) returns int
  </pre><p>
   La <code class="literal">source</code> et la cible (<code class="literal">target</code>)
   sont des chaînes quelconques non NULL de 255 caractères. Les paramètres de coût
   indiquent respectivement le coût d'une insertion, suppression ou
   substitution d'un paramètre. Vous pouvez omettre les paramètres de coût,
   comme dans la deuxième version. Dans ce cas, elles ont 1 comme
   valeur par défaut.
  </p><p>
   <code class="function">levenshtein_less_equal</code> est une version accélérée de la
   fonction Levenshtein à utiliser que lorsque de petites distances sont
   intéressantes. Si la distance réelle est inférieure ou égale à
   <code class="literal">max_d</code>, alors <code class="function">levenshtein_less_equal</code>
   renvoie la bonne distance ; sinon elle renvoie une valeur supérieure à
   <code class="literal">max_d</code>. Si <code class="literal">max_d</code> est négatif, alors le
   comportement est identique à <code class="function">levenshtein</code>.
  </p><p>
   Exemples :
  </p><pre class="screen">
test=# SELECT levenshtein('GUMBO', 'GAMBOL');
 levenshtein
-------------
           2
(1 row)

test=# SELECT levenshtein('GUMBO', 'GAMBOL', 2,1,1);
 levenshtein
-------------
           3
(1 row)

test=# SELECT levenshtein_less_equal('extensive', 'exhaustive',2);
 levenshtein_less_equal
------------------------
                      3
(1 row)

test=# SELECT levenshtein_less_equal('extensive', 'exhaustive',4);
 levenshtein_less_equal
------------------------
                      4
(1 row)
  </pre></div>

### F\.17\.3\. Metaphone { id="id-1.11.7.27.8" }

<div class="pgContent"><p>
   Metaphone, comme Soundex, construit un code
   représentatif de la chaîne en entrée. Deux chaînes sont considérées
   similaires si elles ont le même code.
  </p><p>
   Cette fonction calcule le code metaphone d'une chaîne en entrée :
  </p><a id="id-1.11.7.27.8.4" class="indexterm"></a><pre class="synopsis">
   metaphone(text source, int max_output_length) returns text
  </pre><p>
   <code class="literal">source</code> doit être une chaîne non NULL de
   255 caractères au maximum. <code class="literal">max_output_length</code> fixe la longueur
   maximale du code metaphone résultant ; s'il est plus long, la sortie
   est tronquée à cette taille.
  </p><p>Exemple</p><pre class="screen">
test=# SELECT metaphone('GUMBO', 4);
 metaphone
-----------
 KM
(1 row)
  </pre></div>

### F\.17\.4\. Double Metaphone { id="id-1.11.7.27.9" }

<div class="pgContent"><p>
   Le système <span class="quote">« <span class="quote">Double Metaphone</span> »</span> calcule deux chaînes
   <span class="quote">« <span class="quote">qui se ressemblent</span> »</span> pour une chaîne en entrée  --  une <span class="quote">« <span class="quote">primaire</span> »</span>
   et une <span class="quote">« <span class="quote">alternative</span> »</span>. Dans la plupart des cas, elles sont
   identiques mais, tout spécialement pour les noms autres qu'anglais, elles
   peuvent être légèrement différentes, selon la prononciation. Ces fonctions
   calculent le code primaire et le code alternatif :
  </p><a id="id-1.11.7.27.9.3" class="indexterm"></a><a id="id-1.11.7.27.9.4" class="indexterm"></a><pre class="synopsis">
   dmetaphone(text source) returns text
   dmetaphone_alt(text source) returns text
  </pre><p>
   Il n'y a pas de limite de longueur sur les chaînes en entrée.
  </p><p>
   Exemple :
  </p><pre class="screen">
test=# select dmetaphone('gumbo');
 dmetaphone
------------
 KMP
(1 row)
  </pre></div>
