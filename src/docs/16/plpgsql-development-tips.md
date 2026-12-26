<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>43.12. Astuces pour développer en PL/pgSQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpgsql-implementation.html" title="43.11. Les dessous de PL/pgSQL" /><link rel="next" href="plpgsql-porting.html" title="43.13. Portage d'Oracle PL/SQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Astuces pour développer en <span class="application">PL/pgSQL</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpgsql-implementation.html" title="43.11. Les dessous de PL/pgSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql-porting.html" title="43.13. Portage d'Oracle PL/SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">43.11. Les dessous de <span class="application">PL/pgSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 43.13. Portage d'<span class="productname">Oracle</span> PL/SQL</td></tr></table></div><div class="sect1" id="PLPGSQL-DEVELOPMENT-TIPS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">43.12. Astuces pour développer en <span class="application">PL/pgSQL</span> <a href="#PLPGSQL-DEVELOPMENT-TIPS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-development-tips.html#PLPGSQL-QUOTE-TIPS">43.12.1. Utilisation des guillemets simples (quotes)</a></span></dt><dt><span class="sect2"><a href="plpgsql-development-tips.html#PLPGSQL-EXTRA-CHECKS">43.12.2. Vérifications supplémentaires à la compilation et à l'exécution</a></span></dt></dl></div><p>
  Un bon moyen de développer en <span class="application">PL/pgSQL</span> est d'utiliser
  l'éditeur de texte de votre choix pour créer vos fonctions, et d'utiliser
  <span class="application">psql</span> dans une autre fenêtre pour charger et tester
  ces fonctions. Si vous procédez ainsi, une bonne idée est d'écrire la fonction
  en utilisant <code class="command">CREATE OR REPLACE FUNCTION</code>. De cette façon vous pouvez simplement
  recharger le fichier pour mettre à jour la définition de la fonction.
  Par exemple :
  </p><pre class="programlisting">CREATE OR REPLACE FUNCTION fonction_test(integer) RETURNS integer AS $$
	  ....
$$ LANGUAGE plpgsql;
  </pre><p>
 </p><p>
  Pendant que <span class="application">psql</span> s'exécute, vous pouvez charger
  ou recharger des définitions de fonction avec :
  </p><pre class="programlisting">\i nom_fichier.sql
  </pre><p>
  puis immédiatement soumettre des commandes SQL pour tester la fonction.
 </p><p>
  Un autre bon moyen de développer en <span class="application">PL/pgSQL</span> est d'utiliser
  un outil d'accès à la base de données muni d'une interface graphique qui facilite le
  développement dans un langage de procédures. Un exemple d'un tel outil est
  <span class="application">pgAdmin</span>, bien que d'autres existent. Ces outils fournissent
  souvent des fonctionnalités pratiques telles que la détection des guillemets ouverts
  et facilitent la re-création et le débogage des fonctions.
 </p><div class="sect2" id="PLPGSQL-QUOTE-TIPS"><div class="titlepage"><div><div><h3 class="title">43.12.1. Utilisation des guillemets simples (quotes) <a href="#PLPGSQL-QUOTE-TIPS" class="id_link">#</a></h3></div></div></div><p>
   Le code d'une fonction <span class="application">PL/pgSQL</span> est spécifié dans la commande
   <code class="command">CREATE FUNCTION</code> comme une chaîne de caractères.
   Si vous écrivez la chaîne littérale de la façon ordinaire en l'entourant
   de guillemets simples, alors tout guillemet simple dans le corps de la
   fonction doit être doublé ; de la même façon, les antislashs doivent
   être doublés (en supposant que la syntaxe d'échappement de chaînes est
   utilisée). Doubler les guillemets devient rapidement difficile et, dans
   la plupart des cas compliqués, le code peut devenir rapidement
   incompréhensible parce que vous pouvez facilement vous trouver avec
   une douzaine, voire plus, de guillemets adjacents. À la place, il est
   recommandé d'écrire le corps de la fonction en tant qu'une chaîne littérale
   <span class="quote">« <span class="quote">avec guillemets dollar</span> »</span> (voir la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-DOLLAR-QUOTING" title="4.1.2.4. Constantes de chaînes avec guillemet dollar">Section 4.1.2.4</a>). Dans cette approche, vous ne doublez
   jamais les marques de guillemets mais vous devez faire attention à
   choisir un délimiteur dollar différent pour chaque niveau d'imbrication
   dont vous avez besoin. Par exemple, vous pouvez écrire la commande
   <code class="command">CREATE FUNCTION</code> en tant que :
   </p><pre class="programlisting">CREATE OR REPLACE FUNCTION fonction_test(integer) RETURNS integer AS $PROC$
   ....
$PROC$ LANGUAGE plpgsql;
   </pre><p>
   À l'intérieur de ceci, vous pouvez utiliser des guillemets pour les
   chaînes littérales simples dans les commandes SQL et <code class="literal">$$</code> pour
   délimiter les fragments de commandes SQL que vous assemblez comme des
   chaînes. Si vous avez besoin de mettre entre guillemets du texte qui inclut
   <code class="literal">$$</code>, vous pouvez utiliser <code class="literal">$Q$</code>, et ainsi de suite.
  </p><p>
   Le graphe suivant montre ce que vous devez faire lors de l'écriture de
   guillemets simples sans guillemets dollar. Cela pourrait être utile lors
   de la traduction de code avec guillemets simples en quelque chose de
   plus compréhensible.
  </p><div class="variablelist"><dl class="variablelist"><dt id="PLPGSQL-QUOTE-TIPS-1-QUOT"><span class="term">1 guillemet simple</span> <a href="#PLPGSQL-QUOTE-TIPS-1-QUOT" class="id_link">#</a></dt><dd><p>
      Pour commencer et terminer le corps de la fonction, par exemple :
      </p><pre class="programlisting">CREATE FUNCTION foo() RETURNS integer AS '
	.....
' LANGUAGE plpgsql;
      </pre><p>
      Partout au sein du corps de la fonction entouré de guillemets simples,
      les guillemets simples <span class="emphasis"><em>doivent</em></span> aller par paires.
     </p></dd><dt id="PLPGSQL-QUOTE-TIPS-2-QUOT"><span class="term">2 guillemets simples</span> <a href="#PLPGSQL-QUOTE-TIPS-2-QUOT" class="id_link">#</a></dt><dd><p>
      Pour les chaînes de caractères à l'intérieur du corps de la fonction, par
      exemple :
      </p><pre class="programlisting">une_sortie := ''Blah'';
SELECT * FROM utilisateurs WHERE f_nom=''foobar'';
      </pre><p>
      Dans l'approche du guillemet dollar, vous devriez juste écrire :
      </p><pre class="programlisting">une_sortie := 'Blah';
SELECT * FROM utilisateurs WHERE f_nom='foobar';
      </pre><p>
      ce qui serait exactement ce que l'analyseur <span class="application">PL/pgSQL</span> verrait dans les
      deux cas.
     </p></dd><dt id="PLPGSQL-QUOTE-TIPS-4-QUOT"><span class="term">4 guillemets simples</span> <a href="#PLPGSQL-QUOTE-TIPS-4-QUOT" class="id_link">#</a></dt><dd><p>
      Quand vous avez besoin d'un guillemet simple dans une chaîne constante
      à l'intérieur du corps de la fonction, par exemple :
      </p><pre class="programlisting">une_sortie := une_sortie || '' AND nom LIKE ''''foobar'''' AND xyz''
      </pre><p>
      La valeur effectivement concaténée à <code class="literal">une_sortie</code>
      est :
      <code class="literal"> AND nom LIKE 'foobar' AND xyz</code>.
     </p><p>
      Dans l'approche du guillemet dollar, vous auriez écrit :
      </p><pre class="programlisting">une_sortie := une_sortie || $$ AND nom LIKE 'foobar' AND xyz$$
      </pre><p>
      Faites attention que chaque délimiteur en guillemet dollar ne soient pas
      simplement <code class="literal">$$</code>.
     </p></dd><dt id="PLPGSQL-QUOTE-TIPS-6-QUOT"><span class="term">6 guillemets simples</span> <a href="#PLPGSQL-QUOTE-TIPS-6-QUOT" class="id_link">#</a></dt><dd><p>
      Quand un simple guillemet dans une chaîne à l'intérieur du corps d'une fonction
      est adjacent à la fin de cette chaîne constante, par exemple :
      </p><pre class="programlisting">une_sortie := une_sortie || '' AND nom LIKE ''''foobar''''''
      </pre><p>
      La valeur effectivement concaténée à <code class="literal">une_sortie</code> est
      alors :
      <code class="literal"> AND nom LIKE 'foobar'</code>.
     </p><p>
      Dans l'approche guillemet dollar, ceci devient :
      </p><pre class="programlisting">une_sortie := une_sortie || $$ AND nom LIKE 'foobar'$$
      </pre><p>
     </p></dd><dt id="PLPGSQL-QUOTE-TIPS-10-QUOT"><span class="term">10 guillemets simples</span> <a href="#PLPGSQL-QUOTE-TIPS-10-QUOT" class="id_link">#</a></dt><dd><p>
      Lorsque vous voulez deux guillemets simples dans une chaîne constante (qui
      compte pour huit guillemets simples) et qu'elle est adjacente à la fin de
      cette chaîne constante (deux de plus). Vous n'aurez probablement besoin de
      ceci que si vous écrivez une fonction qui génère d'autres fonctions comme
      dans l'<a class="xref" href="plpgsql-porting.html#PLPGSQL-PORTING-EX2" title="Exemple 43.10. Portage d'une fonction qui crée une autre fonction de PL/SQL vers PL/pgSQL">Exemple 43.10</a>. Par exemple :
      </p><pre class="programlisting">une_sortie := une_sortie || '' if v_'' ||
    referrer_keys.kind || '' like ''''''''''
    || referrer_keys.key_string || ''''''''''
    then return ''''''  || referrer_keys.referrer_type
    || ''''''; end if;'';
      </pre><p>
      La valeur de <code class="literal">une_sortie</code> sera alors :
      </p><pre class="programlisting">if v_... like ''...'' then return ''...''; end if;
      </pre><p>
     </p><p>
      Dans l'approche du guillemet dollar, ceci devient :
      </p><pre class="programlisting">une_sortie := une_sortie || $$ if v_$$ || referrer_keys.kind || $$ like '$$
|| referrer_keys.key_string || $$'
then return '$$  || referrer_keys.referrer_type
|| $$'; end if;$$;
      </pre><p>
      où nous supposons que nous avons seulement besoin de placer des marques
      de guillemets simples dans <code class="literal">une_sortie</code> parce que les
      guillemets seront recalculés avant utilisation.
     </p></dd></dl></div></div><div class="sect2" id="PLPGSQL-EXTRA-CHECKS"><div class="titlepage"><div><div><h3 class="title">43.12.2. Vérifications supplémentaires à la compilation et à l'exécution <a href="#PLPGSQL-EXTRA-CHECKS" class="id_link">#</a></h3></div></div></div><p>
   Pour aider l'utilisateur à trouver les problèmes simples mais fréquents
   avant qu'ils ne posent de vrais problèmes, <span class="application">PL/PgSQL</span>
   fournit des <em class="replaceable"><code>vérifications</code></em> supplémentaires.
   Une fois activées, suivant la configuration, elles peuvent être utilisées
   pour émettre soit un <code class="literal">WARNING</code> soit un <code class="literal">ERROR</code>
   pendant la compilation d'une fonction. Une fonction qui a reçu un
   <code class="literal">WARNING</code> peut être exécutée sans produire d'autres messages,
   mais vous êtes averti de la tester dans un environnement de développement
   séparé.
  </p><p>
   Positionner <code class="varname">plpgsql.extra_warnings</code> ou
   <code class="varname">plpgsql.extra_errors</code>, selon les cas, à <code class="literal">"all"</code>
   est encouragé dans les environnements de développement et de test.
  </p><p>
   Ces vérifications supplémentaires sont activées via les variables de
   configuration <code class="varname">plpgsql.extra_warnings</code> pour les messages
   d'avertissement et <code class="varname">plpgsql.extra_errors</code> pour les erreurs.
   Les deux peuvent être configurés soit avec une liste de vérifications séparées
   par des virgules, soit pour aucune (<code class="literal">"none"</code>), soit pour
   toutes (<code class="literal">"all"</code>). La valeur par défaut est
   <code class="literal">"none"</code>. Actuellement la liste des vérifications possibles
   comprend :

   </p><div class="variablelist"><dl class="variablelist"><dt id="PLPGSQL-EXTRA-CHECKS-SHADOWED-VARIABLES"><span class="term"><code class="varname">shadowed_variables</code></span> <a href="#PLPGSQL-EXTRA-CHECKS-SHADOWED-VARIABLES" class="id_link">#</a></dt><dd><p>
       Vérifie si une déclaration cache une variable définie précédemment.
      </p></dd><dt id="PLPGSQL-EXTRA-CHECKS-STRICT-MULTI-ASSIGNMENT"><span class="term"><code class="varname">strict_multi_assignment</code></span> <a href="#PLPGSQL-EXTRA-CHECKS-STRICT-MULTI-ASSIGNMENT" class="id_link">#</a></dt><dd><p>
       Certaines commandes <span class="application">PL/pgSQL</span> permettent
       d'affecter des valeurs à plus d'une variable à la fois, comme
       <code class="command">SELECT INTO</code>. Typiquement, le nombre de variables
       cibles et le nombre de variables sources devraient correspondre,
       même si <span class="application">PL/pgSQL</span> utilise <code class="literal">NULL</code>
       pour les valeurs manquantes et que les variables en excès sont ignorées.
       Le fait d'autoriser ce test fera que <span class="application">PL/pgSQL</span>
       provoquera un avertissement (<code class="literal">WARNING</code>) ou une erreur
       (<code class="literal">ERROR</code>) si jamais les nombres de variables cibles et sources
       sont différents.
      </p></dd><dt id="PLPGSQL-EXTRA-CHECKS-TOO-MANY-ROWS"><span class="term"><code class="varname">too_many_rows</code></span> <a href="#PLPGSQL-EXTRA-CHECKS-TOO-MANY-ROWS" class="id_link">#</a></dt><dd><p>
       L'activation de ce test fait que <span class="application">PL/pgSQL</span>
       vérifie si une requête utilisée avec un clause <code class="literal">INTO</code>
       renvoie plus d'une ligne. Comme une instruction avec
       <code class="literal">INTO</code> ne prendra en compte qu'une seule
       ligne, le fait d'avoir une requête qui en retourne plusieurs
       est généralement inefficace et/ou non-déterministe et par
       conséquent est probablement une erreur.
      </p></dd></dl></div><p>

   L'exemple suivant montre l'effet de <code class="varname">plpgsql.extra_warnings</code>
   configuré à <code class="varname">shadowed_variables</code> :

   </p><pre class="programlisting">
SET plpgsql.extra_warnings TO 'shadowed_variables';

CREATE FUNCTION foo(f1 int) RETURNS int AS $$
DECLARE
f1 int;
BEGIN
RETURN f1;
END;
$$ LANGUAGE plpgsql;
WARNING:  variable "f1" shadows a previously defined variable
LINE 3: f1 int;
        ^
CREATE FUNCTION
   </pre><p>

   L'exemple suivant montre l'effet de <code class="varname">plpgsql.extra_warnings</code>
   configuré à <code class="varname">strict_multi_assignment</code> :

   </p><pre class="programlisting">
SET plpgsql.extra_warnings TO 'strict_multi_assignment';

CREATE OR REPLACE FUNCTION public.foo()
 RETURNS void
 LANGUAGE plpgsql
AS $$
DECLARE
  x int;
  y int;
BEGIN
  SELECT 1 INTO x, y;
  SELECT 1, 2 INTO x, y;
  SELECT 1, 2, 3 INTO x, y;
END;
$$;

SELECT foo();
WARNING:  number of source and target fields in assignment does not match
DETAIL:  strict_multi_assignment check of extra_warnings is active.
HINT:  Make sure the query returns the exact list of columns.
WARNING:  number of source and target fields in assignment does not match
DETAIL:  strict_multi_assignment check of extra_warnings is active.
HINT:  Make sure the query returns the exact list of columns.

 foo
-----

(1 row)
   </pre><p>
  </p></div></div></div></body></html>