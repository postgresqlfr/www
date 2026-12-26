<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.17. fuzzystrmatch -- déterminer les similarités et les distances sur des chaînes de caractères</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="file-fdw.html" title="F.16. file_fdw -- accéder aux fichiers de données sur le système de fichiers du serveur" /><link rel="next" href="hstore.html" title="F.18. hstore -- type de données clé/valeur hstore" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="file-fdw.html" title="F.16. file_fdw  --  accéder aux fichiers de données sur le système de&#10;  fichiers du serveur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="hstore.html" title="F.18. hstore  --  type de données clé/valeur hstore">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.16. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.18. hstore  --  type de données clé/valeur hstore</td></tr></table></div><div class="sect1" id="FUZZYSTRMATCH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.17. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères <a href="#FUZZYSTRMATCH" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-SOUNDEX">F.17.1. Soundex</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-DAITCH-MOKOTOFF">F.17.2. Daitch-Mokotoff Soundex</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-LEVENSHTEIN">F.17.3. Levenshtein</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-METAPHONE">F.17.4. Metaphone</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-DOUBLE-METAPHONE">F.17.5. Double Metaphone</a></span></dt></dl></div><a id="id-1.11.7.28.2" class="indexterm"></a><p>
  Le module <code class="filename">fuzzystrmatch</code> fournit diverses fonctions qui
  permettent de déterminer les similarités et la distance entre des chaînes.
 </p><div class="caution"><h3 class="title">Attention</h3><p>
   À présent, les fonctions <code class="function">soundex</code>,
   <code class="function">metaphone</code>, <code class="function">dmetaphone</code> et
   <code class="function">dmetaphone_alt</code> ne fonctionnent pas correctement avec
   les encodages multi-octets (comme l'UTF-8). Utilisez
   <code class="function">daitch_mokotoff</code> ou <code class="function">levenshtein</code>
   avec de telles données.
  </p></div><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p><div class="sect2" id="FUZZYSTRMATCH-SOUNDEX"><div class="titlepage"><div><div><h3 class="title">F.17.1. Soundex <a href="#FUZZYSTRMATCH-SOUNDEX" class="id_link">#</a></h3></div></div></div><p>
   Le système Soundex est une méthode qui permet d'associer des noms (ou des
   mots) dont la prononciation est proche en les convertissant dans le même
   code. Elle a été utilisée à l'origine par le « United States
   Census » en 1880, 1900 et 1910. Soundex n'est pas très utile
   pour les noms qui ne sont pas anglais.
  </p><p>
   Le module <code class="filename">fuzzystrmatch</code> fournit deux fonctions pour
   travailler avec des codes Soundex :
  </p><a id="id-1.11.7.28.6.4" class="indexterm"></a><a id="id-1.11.7.28.6.5" class="indexterm"></a><pre class="synopsis">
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
  </pre></div><div class="sect2" id="FUZZYSTRMATCH-DAITCH-MOKOTOFF"><div class="titlepage"><div><div><h3 class="title">F.17.2. Daitch-Mokotoff Soundex <a href="#FUZZYSTRMATCH-DAITCH-MOKOTOFF" class="id_link">#</a></h3></div></div></div><p>
   Tout comme le système original Soundex, Daitch-Mokotoff Soundex fait
   correspondre des noms se ressemblant en les convertissant vers le même
   code. Néanmoins, Daitch-Mokotoff Soundex est significativement plus utile
   pour les noms non-anglais que le système original. Les améliorations
   majeures sur le système original incluent :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      Le code est basé sur les six premières lettres significatives plutôt que
      sur quatre.
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Une lettre ou une combinaison de lettres correspond à dix codes possibles
      plutôt que sept.
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Quand deux lettres consécutives ont un seul son, elles sont codées avec
      un seul numéro.
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      Quand une lettre ou une combinaison de lettres peut avoir différents sons,
      plusieurs codes sont émis pour couvrir toutes les possibilités.
     </p></li></ul></div><p>
  </p><a id="id-1.11.7.28.7.3" class="indexterm"></a><p>
   Cette fonction génère les codes Daitch-Mokotoff soundex d'après son
   argument :
  </p><pre class="synopsis">
daitch_mokotoff(<em class="parameter"><code>source</code></em> text) returns text[]
</pre><p>
   Le résultat peut contenir un ou plusieurs codes suivant les prononciations
   plausibles, donc il est représenté sous la forme d'un tableau.
  </p><p>
   Comme un code Daitch-Mokotoff soundex consiste en seulement six chiffres,
   <em class="parameter"><code>source</code></em> devrait être de préférence un simple mot ou nom.
  </p><p>
   Voici quelques exemples :
  </p><pre class="programlisting">
SELECT daitch_mokotoff('George');
 daitch_mokotoff
-----------------
 {595000}

SELECT daitch_mokotoff('John');
 daitch_mokotoff
-----------------
 {160000,460000}

SELECT daitch_mokotoff('Bierschbach');
                      daitch_mokotoff
-----------------------------------------------------------
 {794575,794574,794750,794740,745750,745740,747500,747400}

SELECT daitch_mokotoff('Schwartzenegger');
 daitch_mokotoff
-----------------
 {479465}
</pre><p>
   Pour une correspondance entre des noms simples, les tableaux de texte renvoyés
   peuvent être comparés directement en utilisant l'opérateur
   <code class="literal">&amp;&amp;</code> : toute surcharge peut être considérée comme
   une correspondance. Un index GIN pourrait être utilisé pour plus
   de performances, voir  <a class="xref" href="gin.html" title="Chapitre 70. Index GIN">Chapitre 70</a> et cet exemple :
  </p><pre class="programlisting">
CREATE TABLE s (nm text);
CREATE INDEX ix_s_dm ON s USING gin (daitch_mokotoff(nm)) WITH (fastupdate = off);

INSERT INTO s (nm) VALUES
  ('Schwartzenegger'),
  ('John'),
  ('James'),
  ('Steinman'),
  ('Steinmetz');

SELECT * FROM s WHERE daitch_mokotoff(nm) &amp;&amp; daitch_mokotoff('Swartzenegger');
SELECT * FROM s WHERE daitch_mokotoff(nm) &amp;&amp; daitch_mokotoff('Jane');
SELECT * FROM s WHERE daitch_mokotoff(nm) &amp;&amp; daitch_mokotoff('Jens');
</pre><p>
   Pour l'indexation et la correspondance de tout nombre de noms quelque soit
   l'ordre, les fonctionnalités de la recherche plein texte peuvent être
   utilisées. Voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> et cet exemple :
  </p><pre class="programlisting">
CREATE FUNCTION soundex_tsvector(v_name text) RETURNS tsvector
BEGIN ATOMIC
  SELECT to_tsvector('simple',
                     string_agg(array_to_string(daitch_mokotoff(n), ' '), ' '))
  FROM regexp_split_to_table(v_name, '\s+') AS n;
END;

CREATE FUNCTION soundex_tsquery(v_name text) RETURNS tsquery
BEGIN ATOMIC
  SELECT string_agg('(' || array_to_string(daitch_mokotoff(n), '|') || ')', '&amp;')::tsquery
  FROM regexp_split_to_table(v_name, '\s+') AS n;
END;

CREATE TABLE s (nm text);
CREATE INDEX ix_s_txt ON s USING gin (soundex_tsvector(nm)) WITH (fastupdate = off);

INSERT INTO s (nm) VALUES
  ('John Doe'),
  ('Jane Roe'),
  ('Public John Q.'),
  ('George Best'),
  ('John Yamson');

SELECT * FROM s WHERE soundex_tsvector(nm) @@ soundex_tsquery('john');
SELECT * FROM s WHERE soundex_tsvector(nm) @@ soundex_tsquery('jane doe');
SELECT * FROM s WHERE soundex_tsvector(nm) @@ soundex_tsquery('john public');
SELECT * FROM s WHERE soundex_tsvector(nm) @@ soundex_tsquery('besst, giorgio');
SELECT * FROM s WHERE soundex_tsvector(nm) @@ soundex_tsquery('Jameson John');
</pre><p>
   S'il est souhaité d'éviter de recalculer les codes soundex pendant une
   revérification d'index, un index sur une colonne séparée peut être utilisé
   à la place d'un index sur une expression. Une colonne stockée automatiquement
   générée peut être utilisée pour cela ; voir
   <a class="xref" href="ddl-generated-columns.html" title="5.3. Colonnes générées">Section 5.3</a>.
  </p></div><div class="sect2" id="FUZZYSTRMATCH-LEVENSHTEIN"><div class="titlepage"><div><div><h3 class="title">F.17.3. Levenshtein <a href="#FUZZYSTRMATCH-LEVENSHTEIN" class="id_link">#</a></h3></div></div></div><p>
   Cette fonction calcule la distance de Levenshtein entre deux chaînes :
  </p><a id="id-1.11.7.28.8.3" class="indexterm"></a><a id="id-1.11.7.28.8.4" class="indexterm"></a><pre class="synopsis">
levenshtein(source text, target text, ins_cost int, del_cost int, sub_cost int) returns int
levenshtein(source text, target text) returns int
levenshtein_less_equal(source text, target text, ins_cost int, del_cost int, sub_cost int, max_d int) returns int
levenshtein_less_equal(source text, target text, max_d int) returns int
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
  </pre></div><div class="sect2" id="FUZZYSTRMATCH-METAPHONE"><div class="titlepage"><div><div><h3 class="title">F.17.4. Metaphone <a href="#FUZZYSTRMATCH-METAPHONE" class="id_link">#</a></h3></div></div></div><p>
   Metaphone, comme Soundex, construit un code
   représentatif de la chaîne en entrée. Deux chaînes sont considérées
   similaires si elles ont le même code.
  </p><p>
   Cette fonction calcule le code metaphone d'une chaîne en entrée :
  </p><a id="id-1.11.7.28.9.4" class="indexterm"></a><pre class="synopsis">
   metaphone(source text, max_output_length int) returns text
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
  </pre></div><div class="sect2" id="FUZZYSTRMATCH-DOUBLE-METAPHONE"><div class="titlepage"><div><div><h3 class="title">F.17.5. Double Metaphone <a href="#FUZZYSTRMATCH-DOUBLE-METAPHONE" class="id_link">#</a></h3></div></div></div><p>
   Le système <span class="quote">« <span class="quote">Double Metaphone</span> »</span> calcule deux chaînes
   <span class="quote">« <span class="quote">qui se ressemblent</span> »</span> pour une chaîne en entrée  --  une <span class="quote">« <span class="quote">primaire</span> »</span>
   et une <span class="quote">« <span class="quote">alternative</span> »</span>. Dans la plupart des cas, elles sont
   identiques mais, tout spécialement pour les noms autres qu'anglais, elles
   peuvent être légèrement différentes, selon la prononciation. Ces fonctions
   calculent le code primaire et le code alternatif :
  </p><a id="id-1.11.7.28.10.3" class="indexterm"></a><a id="id-1.11.7.28.10.4" class="indexterm"></a><pre class="synopsis">
dmetaphone(source text) returns text
dmetaphone_alt(source text) returns text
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
  </pre></div></div></div></body></html>