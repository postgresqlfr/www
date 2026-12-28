---
title: "F.17. fuzzystrmatch -- déterminer les similarités et les distances sur des chaînes de caractères"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères</span><div class="supported-versions">Supported Versions: <a href="../18/fuzzystrmatch.html">18</a> / <a href="../17/fuzzystrmatch.html">17</a> / <strong>16</strong> / <a href="../15/fuzzystrmatch.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="file-fdw.html" title="F.16. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.16. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/fuzzystrmatch.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="hstore.html" title="F.18. hstore  --  type de données clé/valeur hstore">F.18. hstore  --  type de données clé/valeur hstore <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.17\. fuzzystrmatch \-\- déterminer les similarités et les distances sur des chaînes de caractères { id="FUZZYSTRMATCH" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-SOUNDEX">F.17.1. Soundex</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-DAITCH-MOKOTOFF">F.17.2. Daitch-Mokotoff Soundex</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-LEVENSHTEIN">F.17.3. Levenshtein</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-METAPHONE">F.17.4. Metaphone</a></span></dt><dt><span class="sect2"><a href="fuzzystrmatch.html#FUZZYSTRMATCH-DOUBLE-METAPHONE">F.17.5. Double Metaphone</a></span></dt></dl></div><a id="id-1.11.7.28.2" class="indexterm"></a><p>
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
 </p></div>

### F\.17\.1\. Soundex { id="FUZZYSTRMATCH-SOUNDEX" }

<div class="pgContent"><p>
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
  </p></div>

```sql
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

SELECT * FROM s WHERE difference(s.nm, 'john') > 2;
  
```

### F\.17\.2\. Daitch\-Mokotoff Soundex { id="FUZZYSTRMATCH-DAITCH-MOKOTOFF" }

<div class="pgContent"><p>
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
  </p></div>

```sql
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
```

<div class="pgContent"><p>
   Pour une correspondance entre des noms simples, les tableaux de texte renvoyés
   peuvent être comparés directement en utilisant l'opérateur
   <code class="literal">&amp;&amp;</code> : toute surcharge peut être considérée comme
   une correspondance. Un index GIN pourrait être utilisé pour plus
   de performances, voir  <a class="xref" href="gin.html" title="Chapitre 70. Index GIN">Chapitre 70</a> et cet exemple :
  </p></div>

```sql
CREATE TABLE s (nm text);
CREATE INDEX ix_s_dm ON s USING gin (daitch_mokotoff(nm)) WITH (fastupdate = off);

INSERT INTO s (nm) VALUES
  ('Schwartzenegger'),
  ('John'),
  ('James'),
  ('Steinman'),
  ('Steinmetz');

SELECT * FROM s WHERE daitch_mokotoff(nm) && daitch_mokotoff('Swartzenegger');
SELECT * FROM s WHERE daitch_mokotoff(nm) && daitch_mokotoff('Jane');
SELECT * FROM s WHERE daitch_mokotoff(nm) && daitch_mokotoff('Jens');
```

<div class="pgContent"><p>
   Pour l'indexation et la correspondance de tout nombre de noms quelque soit
   l'ordre, les fonctionnalités de la recherche plein texte peuvent être
   utilisées. Voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> et cet exemple :
  </p></div>

```sql
CREATE FUNCTION soundex_tsvector(v_name text) RETURNS tsvector
BEGIN ATOMIC
  SELECT to_tsvector('simple',
                     string_agg(array_to_string(daitch_mokotoff(n), ' '), ' '))
  FROM regexp_split_to_table(v_name, '\s+') AS n;
END;

CREATE FUNCTION soundex_tsquery(v_name text) RETURNS tsquery
BEGIN ATOMIC
  SELECT string_agg('(' || array_to_string(daitch_mokotoff(n), '|') || ')', '&')::tsquery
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
```

<div class="pgContent"><p>
   S'il est souhaité d'éviter de recalculer les codes soundex pendant une
   revérification d'index, un index sur une colonne séparée peut être utilisé
   à la place d'un index sur une expression. Une colonne stockée automatiquement
   générée peut être utilisée pour cela ; voir
   <a class="xref" href="ddl-generated-columns.html" title="5.3. Colonnes générées">Section 5.3</a>.
  </p></div>

### F\.17\.3\. Levenshtein { id="FUZZYSTRMATCH-LEVENSHTEIN" }

<div class="pgContent"><p>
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
  </pre></div>

### F\.17\.4\. Metaphone { id="FUZZYSTRMATCH-METAPHONE" }

<div class="pgContent"><p>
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
  </pre></div>

### F\.17\.5\. Double Metaphone { id="FUZZYSTRMATCH-DOUBLE-METAPHONE" }

<div class="pgContent"><p>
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
  </pre><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="file-fdw.html" title="F.16. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.16. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/fuzzystrmatch.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="hstore.html" title="F.18. hstore  --  type de données clé/valeur hstore">F.18. hstore  --  type de données clé/valeur hstore <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/fuzzystrmatch.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/fuzzystrmatch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
