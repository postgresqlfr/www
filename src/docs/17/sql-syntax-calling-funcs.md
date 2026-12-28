---
title: "4.3. Fonctions appelantes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="sql-syntax.html">Syntaxe SQL</a></span> » <span class="breadcrumb-node">Fonctions appelantes</span><div class="supported-versions">Supported Versions: <a href="../18/sql-syntax-calling-funcs.html">18</a> / <strong>17</strong> / <a href="../16/sql-syntax-calling-funcs.html">16</a> / <a href="../15/sql-syntax-calling-funcs.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-expressions.html" title="4.2. Expressions de valeurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 4.2. Expressions de valeurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-syntax-calling-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5. Définition des données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 4\.3\. Fonctions appelantes { id="SQL-SYNTAX-CALLING-FUNCS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="sql-syntax-calling-funcs.html#SQL-SYNTAX-CALLING-FUNCS-POSITIONAL">4.3.1. En utilisant la notation par position</a></span></dt><dt><span class="sect2"><a href="sql-syntax-calling-funcs.html#SQL-SYNTAX-CALLING-FUNCS-NAMED">4.3.2. En utilisant la notation par nom</a></span></dt><dt><span class="sect2"><a href="sql-syntax-calling-funcs.html#SQL-SYNTAX-CALLING-FUNCS-MIXED">4.3.3. En utilisant la notation mixée</a></span></dt></dl></div><a id="id-1.5.3.7.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> permet aux fonctions qui ont des
   paramètres nommés d'être appelées en utilisant soit la notation par
   <em class="firstterm">position</em> soit la notation par
   <em class="firstterm">nom</em>. La notation par nom est particulièrement utile
   pour les fonctions qui ont un grand nombre de paramètres, car elle rend
   l'association entre paramètre et argument plus explicite et fiable. Dans
   la notation par position, un appel de fonction précise les valeurs en
   argument dans le même ordre que ce qui a été défini à la création de la
   fonction. Dans la notation nommée, les arguments sont précisés par leur
   nom et peuvent du coup être intégrés dans n'importe quel ordre.
   Pour chaque notation, considérez aussi l'effet des types d'argument de la
   fonction, documenté dans <a class="xref" href="typeconv-func.html" title="10.3. Fonctions">Section 10.3</a>.
  </p><p>
   Quel que soit la notation, les paramètres qui ont des valeurs par défaut
   dans leur déclaration n'ont pas besoin d'être précisés dans l'appel. Ceci
   est particulièrement utile dans la notation nommée, car toute combinaison
   de paramètre peut être omise, alors que dans la notation par position, les
   paramètres peuvent seulement être omis de la droite vers la gauche.
  </p><p>
   <span class="productname">PostgreSQL</span> supporte aussi la notation
   <em class="firstterm">mixée</em>. Elle combine la notation par position avec
   la notation par nom. Dans ce cas, les paramètres de position sont écrits
   en premier, les paramètres nommés apparaissent après.
  </p><p>
   Les exemples suivants illustrent l'utilisation des trois notations, en
   utilisant la définition de fonction suivante :
   </p></div>

```sql
CREATE FUNCTION assemble_min_ou_maj(a text, b text, majuscule boolean DEFAULT false)
RETURNS text
AS
$$
 SELECT CASE
        WHEN $3 THEN UPPER($1 || ' ' || $2)
        ELSE LOWER($1 || ' ' || $2)
        END;
$$
LANGUAGE SQL IMMUTABLE STRICT;
   
```

<div class="pgContent"><p>
   La fonction <code class="function">assemble_min_ou_maj</code> a deux paramètres
   obligatoires, <code class="literal">a</code> et <code class="literal">b</code>. Il existe en
   plus un paramètre optionnel, <code class="literal">majuscule</code>, qui vaut par
   défaut <code class="literal">false</code>. Les arguments <code class="literal">a</code> et
   <code class="literal">b</code> seront concaténés et forcés soit en majuscule soit en
   minuscule suivant la valeur du paramètre <code class="literal">majuscule</code>. Les
   détails restants ne sont pas importants ici (voir le <a class="xref" href="extend.html" title="Chapitre 36. Étendre SQL">Chapitre 36</a>
   pour plus d'informations).
  </p></div>

### 4\.3\.1\. En utilisant la notation par position { id="SQL-SYNTAX-CALLING-FUNCS-POSITIONAL" }

<div class="pgContent"><a id="id-1.5.3.7.7.2" class="indexterm"></a><p>
    La notation par position est le mécanisme traditionnel pour passer des
    arguments aux fonctions avec <span class="productname">PostgreSQL</span>. En
    voici un exemple :
    </p><pre class="screen">
SELECT assemble_min_ou_maj('Hello', 'World', true);
 assemble_min_ou_maj
---------------------
 HELLO WORLD
(1 row)
    </pre><p>
    Tous les arguments sont indiqués dans l'ordre. Le résultat est en
    majuscule, car l'argument <code class="literal">majuscule</code> est indiqué à
    <code class="literal">true</code>. Voici un autre exemple :
    </p><pre class="screen">
SELECT assemble_min_ou_maj('Hello', 'World');
 assemble_min_ou_maj
-----------------------
 hello world
(1 row)
    </pre><p>
    Ici, le paramètre <code class="literal">majuscule</code> est omis, donc il récupère
    la valeur par défaut, soit <code class="literal">false</code>, ce qui a pour
    résultat une sortie en minuscule. Dans la notation par position, les
    arguments peuvent être omis de la droite à la gauche à partir du moment
    où ils ont des valeurs par défaut.
   </p></div>

### 4\.3\.2\. En utilisant la notation par nom { id="SQL-SYNTAX-CALLING-FUNCS-NAMED" }

<div class="pgContent"><a id="id-1.5.3.7.8.2" class="indexterm"></a><p>
    Dans la notation par nom, chaque nom d'argument est précisé en utilisant
    <code class="literal">=&gt;</code> pour le séparer de l'expression de la valeur de
    l'argument. Par exemple :
    </p><pre class="screen">
SELECT assemble_min_ou_maj(a =&gt; 'Hello', b =&gt; 'World');
 assemble_min_ou_maj
---------------------
 hello world
(1 row)
    </pre><p>
    Encore une fois, l'argument <code class="literal">majuscule</code> a été omis, donc
    il dispose de sa valeur par défaut, <code class="literal">false</code>,
    implicitement. Un avantage à utiliser la notation par nom est que les
    arguments peuvent être saisis dans n'importe quel ordre. Par
    exemple :
    </p><pre class="screen">
SELECT assemble_min_ou_maj(a =&gt; 'Hello', b =&gt; 'World', uppercase =&gt; true);
 assemble_min_ou_maj
---------------------
 HELLO WORLD
(1 row)

SELECT assemble_min_ou_maj(a =&gt; 'Hello', uppercase =&gt; true, b =&gt; 'World');
 assemble_min_ou_maj
---------------------
 HELLO WORLD
(1 row)
    </pre><p>
   </p><p>
    Une syntaxe plus ancienne basée sur « := » est supportée pour des
    raisons de compatibilité ascendante :
    </p><pre class="screen">
SELECT assemble_min_ou_maj(a := 'Hello', uppercase := true, b := 'World');
 assemble_min_ou_maj
---------------------
 HELLO WORLD
(1 row)
    </pre><p>
   </p></div>

### 4\.3\.3\. En utilisant la notation mixée { id="SQL-SYNTAX-CALLING-FUNCS-MIXED" }

<div class="pgContent"><a id="id-1.5.3.7.9.2" class="indexterm"></a><p>
    La notation mixée combine les notations par position et par nom. Néanmoins,
    comme cela a déjà été expliqué, les arguments par nom ne peuvent pas
    précéder les arguments par position. Par exemple :
    </p><pre class="screen">
SELECT assemble_min_ou_maj('Hello', 'World', majuscule =&gt; true);
 assemble_min_ou_maj
-----------------------
 HELLO WORLD
(1 row)
    </pre><p>
    Dans la requête ci-dessus, les arguments <code class="literal">a</code> et
    <code class="literal">b</code> sont précisés par leur position alors que
    <code class="literal">majuscule</code> est indiqué par son nom. Dans cet exemple,
    cela n'apporte pas grand-chose, sauf pour une documentation de la fonction.
    Avec une fonction plus complexe, comprenant de nombreux paramètres avec des
    valeurs par défaut, les notations par nom et mixées améliorent l'écriture
    des appels de fonction et permettent de réduire les risques d'erreurs.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les notations par appel nommé ou mixe ne peuvent pas être utilisées lors de
     l'appel d'une fonction d'agrégat (mais elles fonctionnent quand une
     fonction d'agrégat est utilisée en tant que fonction de fenêtrage).
    </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-expressions.html" title="4.2. Expressions de valeurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 4.2. Expressions de valeurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-syntax-calling-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5. Définition des données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-syntax-calling-funcs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/syntax.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
