<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>4.3. Fonctions appelantes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-expressions.html" title="4.2. Expressions de valeurs" /><link rel="next" href="ddl.html" title="Chapitre 5. Définition des données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="sql-syntax.html">Syntaxe SQL</a></span> » <span class="breadcrumb-node">Fonctions appelantes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-expressions.html" title="4.2. Expressions de valeurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl.html" title="Chapitre 5. Définition des données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">4.2. Expressions de valeurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 5. Définition des données</td></tr></table></div><div class="sect1" id="SQL-SYNTAX-CALLING-FUNCS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">4.3. Fonctions appelantes <a href="#SQL-SYNTAX-CALLING-FUNCS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="sql-syntax-calling-funcs.html#SQL-SYNTAX-CALLING-FUNCS-POSITIONAL">4.3.1. En utilisant la notation par position</a></span></dt><dt><span class="sect2"><a href="sql-syntax-calling-funcs.html#SQL-SYNTAX-CALLING-FUNCS-NAMED">4.3.2. En utilisant la notation par nom</a></span></dt><dt><span class="sect2"><a href="sql-syntax-calling-funcs.html#SQL-SYNTAX-CALLING-FUNCS-MIXED">4.3.3. En utilisant la notation mixée</a></span></dt></dl></div><a id="id-1.5.3.7.2" class="indexterm"></a><p>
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
   </p><pre class="programlisting">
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
   </pre><p>
   La fonction <code class="function">assemble_min_ou_maj</code> a deux paramètres
   obligatoires, <code class="literal">a</code> et <code class="literal">b</code>. Il existe en
   plus un paramètre optionnel, <code class="literal">majuscule</code>, qui vaut par
   défaut <code class="literal">false</code>. Les arguments <code class="literal">a</code> et
   <code class="literal">b</code> seront concaténés et forcés soit en majuscule soit en
   minuscule suivant la valeur du paramètre <code class="literal">majuscule</code>. Les
   détails restants ne sont pas importants ici (voir le <a class="xref" href="extend.html" title="Chapitre 38. Étendre SQL">Chapitre 38</a>
   pour plus d'informations).
  </p><div class="sect2" id="SQL-SYNTAX-CALLING-FUNCS-POSITIONAL"><div class="titlepage"><div><div><h3 class="title">4.3.1. En utilisant la notation par position <a href="#SQL-SYNTAX-CALLING-FUNCS-POSITIONAL" class="id_link">#</a></h3></div></div></div><a id="id-1.5.3.7.7.2" class="indexterm"></a><p>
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
   </p></div><div class="sect2" id="SQL-SYNTAX-CALLING-FUNCS-NAMED"><div class="titlepage"><div><div><h3 class="title">4.3.2. En utilisant la notation par nom <a href="#SQL-SYNTAX-CALLING-FUNCS-NAMED" class="id_link">#</a></h3></div></div></div><a id="id-1.5.3.7.8.2" class="indexterm"></a><p>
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
   </p></div><div class="sect2" id="SQL-SYNTAX-CALLING-FUNCS-MIXED"><div class="titlepage"><div><div><h3 class="title">4.3.3. En utilisant la notation mixée <a href="#SQL-SYNTAX-CALLING-FUNCS-MIXED" class="id_link">#</a></h3></div></div></div><a id="id-1.5.3.7.9.2" class="indexterm"></a><p>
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
    </p></div></div></div></div></body></html>