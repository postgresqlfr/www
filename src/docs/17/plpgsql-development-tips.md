---
title: "41.12. Astuces pour développer en PL/pgSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Astuces pour développer en <span class="application">PL/pgSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-development-tips.html">18</a> / <strong>17</strong> / <a href="../16/plpgsql-development-tips.html">16</a> / <a href="../15/plpgsql-development-tips.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-implementation.html" title="41.11. Les dessous de PL/pgSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.11. Les dessous de PL/pgSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-development-tips.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-porting.html" title="41.13. Portage d&#x27;Oracle PL/SQL">41.13. Portage d&#x27;Oracle PL/SQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 41\.12\. Astuces pour développer en <span class="application">PL/pgSQL</span> { id="PLPGSQL-DEVELOPMENT-TIPS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-development-tips.html#PLPGSQL-QUOTE-TIPS">41.12.1. Utilisation des guillemets simples (quotes)</a></span></dt><dt><span class="sect2"><a href="plpgsql-development-tips.html#PLPGSQL-EXTRA-CHECKS">41.12.2. Vérifications supplémentaires à la compilation et à l'exécution</a></span></dt></dl></div><p>
  Un bon moyen de développer en <span class="application">PL/pgSQL</span> est d'utiliser
  l'éditeur de texte de votre choix pour créer vos fonctions, et d'utiliser
  <span class="application">psql</span> dans une autre fenêtre pour charger et tester
  ces fonctions. Si vous procédez ainsi, une bonne idée est d'écrire la fonction
  en utilisant <code class="command">CREATE OR REPLACE FUNCTION</code>. De cette façon vous pouvez simplement
  recharger le fichier pour mettre à jour la définition de la fonction.
  Par exemple :
  </p></div>

```sql
CREATE OR REPLACE FUNCTION fonction_test(integer) RETURNS integer AS $$
	  ....
$$ LANGUAGE plpgsql;
  
```

<div class="pgContent"><p>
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
 </p></div>

### 41\.12\.1\. Utilisation des guillemets simples (quotes) { id="PLPGSQL-QUOTE-TIPS" }

<div class="pgContent"><p>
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
   </p></div>

```sql
CREATE OR REPLACE FUNCTION fonction_test(integer) RETURNS integer AS $PROC$
   ....
$PROC$ LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>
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
      dans l'<a class="xref" href="plpgsql-porting.html#PLPGSQL-PORTING-EX2" title="Exemple 41.10. Portage d'une fonction qui crée une autre fonction de PL/SQL vers PL/pgSQL">Exemple 41.10</a>. Par exemple :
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
     </p></dd></dl></div></div>

### 41\.12\.2\. Vérifications supplémentaires à la compilation et à l'exécution { id="PLPGSQL-EXTRA-CHECKS" }

<div class="pgContent"><p>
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

   </p></div>

```sql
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
   
```

<div class="pgContent"><p>

   L'exemple suivant montre l'effet de <code class="varname">plpgsql.extra_warnings</code>
   configuré à <code class="varname">strict_multi_assignment</code> :

   </p></div>

```sql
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
   
```

<div class="pgContent"><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-implementation.html" title="41.11. Les dessous de PL/pgSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.11. Les dessous de PL/pgSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-development-tips.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-porting.html" title="41.13. Portage d&#x27;Oracle PL/SQL">41.13. Portage d&#x27;Oracle PL/SQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/plpgsql-development-tips.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
