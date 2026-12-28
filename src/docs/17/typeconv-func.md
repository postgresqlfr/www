---
title: "10.3. Fonctions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Fonctions</span><div class="supported-versions">Supported Versions: <a href="../18/typeconv-func.html">18</a> / <strong>17</strong> / <a href="../16/typeconv-func.html">16</a> / <a href="../15/typeconv-func.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="typeconv-oper.html" title="10.2. Opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 10.2. Opérateurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/typeconv-func.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-query.html" title="10.4. Stockage de valeurs">10.4. Stockage de valeurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 10\.3\. Fonctions { id="TYPECONV-FUNC" }

<div class="pgContent"><a id="id-1.5.9.8.2" class="indexterm"></a><p>
La fonction spécifique référencée par un appel de fonction
est déterminée selon les étapes suivantes.
</p><div class="procedure" id="id-1.5.9.8.4"><p class="title"><strong>Résolution de types pour les fonctions</strong></p><ol class="procedure" type="1"><li class="step"><p>
  Sélectionner les fonctions à examiner depuis le catalogue système
  <code class="classname">pg_proc</code>.  Si un nom non qualifié de fonction
  est utilisé, les fonctions examinées sont celles avec un nom et un
  nombre d'arguments corrects et qui sont visibles dans le chemin de
  recherche courant (voir la <a class="xref" href="ddl-schemas.html#DDL-SCHEMAS-PATH" title="5.10.3. Chemin de parcours des schémas">Section 5.10.3</a>).  Si
  un nom qualifié de fonction a été donné, seules les fonctions dans le
  schéma spécifique sont examinées.
 </p><ol type="a" class="substeps"><li class="step"><p>
    Si un chemin de recherche trouve de nombreuses fonctions avec des types
    d'arguments identiques, seule celle apparaissant le plus tôt dans le
    chemin sera examinée.  Mais les fonctions avec des types d'arguments
    différents sont examinées sur une base d'égalité indépendamment de leur
    position dans le chemin de recherche.
   </p></li><li class="step"><p>
    Si une fonction est déclarée avec un paramètre <code class="literal">VARIADIC</code> et
    que l'appel n'utilise pas le mot-clé <code class="literal">VARIADIC</code>, alors la
    fonction est traitée comme si le paramètre tableau était remplacé par une ou
    plusieurs occurrences de son type élémentaire, autant que nécessaire pour
    correspondre à l'appel. Après cette expansion, la fonction pourrait avoir
    des types d'arguments identiques à certaines fonctions non variadic. Dans ce
    cas, la fonction apparaissant plus tôt dans le chemin de recherche est utilisée
    ou, si les deux fonctions sont dans le même schéma, celle qui n'est pas VARIADIC
    est préférée.
   </p><p>
    Le manque de correspondance exacte crée un risque de sécurité lors de l'appel,
    via un nom qualifié
    <a href="#ftn.FUNC-QUALIFIED-SECURITY" class="footnote"><sup class="footnote" id="FUNC-QUALIFIED-SECURITY">[10]</sup></a>,
    d'une fonction avec un nombre variable d'arguments trouvée dans un schéma qui
    permet à des utilisateurs sans confiance de créer des objets. Un utilisateur
    mal intentionné peut prendre contrôle et exécuter des fonctions SQL
    arbitraires comme si vous les aviez exécutées. Remplacez un appel utilisant le
    mot-clé <code class="literal">VARIADIC</code> qui contourne ce risque. Les appels
    utilisant des paramètres <code class="literal">VARIADIC "any"</code> n'ont généralement
    pas de formulation équivalente contenant le mot-clé
    <code class="literal">VARIADIC</code>. Pour réaliser ces appels en toute sécurité, le
    schéma de la fonction doit permettre de créer des objets uniquement à des
    utilisateurs de confiance.
   </p></li><li class="step"><p>
    Les fonctions qui ont des valeurs par défaut pour les paramètres sont considérées
    comme correspondant à un appel qui omet zéro ou plusieurs des paramètres ayant des
    valeurs par défaut. Si plus d'une fonction de ce type correspondent à un appel,
    celui apparaissant en premier dans le chemin des schémas est utilisé. S'il
    existe deux ou plus de ces fonctions dans le même schéma avec les mêmes types de
    paramètres pour les paramètres sans valeur par défaut (ce qui est possible s'ils
    ont des ensembles différents de paramètres par défaut), le système ne sera pas
    capable de déterminer laquelle sélectionner, ce dont il résultera une erreur
    <span class="quote">« <span class="quote">ambiguous function call</span> »</span>.
   </p><p>
    Ceci crée un risque de disponibilité lors de l'appel, via un nom
    qualifié<a href="typeconv-func.html#ftn.FUNC-QUALIFIED-SECURITY" class="footnoteref"><sup class="footnoteref">[10]</sup></a>, de toute
    fonction trouvée dans un schéma permettant à des utilisateurs sans
    confiance de créer des objets. Un utilisateur mal intentionné peut créer
    une fonction avec le nom d'une fonction existante, répliquant les
    paramètres de la fonction et ajouter des nouveaux paramètres avec des
    valeurs par défaut. Ceci empêche les nouveaux appels à la fonction
    originale. Pour supprimer ce risque, placez les fonctions dans des
    schémas permettant uniquement aux utilisateurs de confiance de créer des
    objets.
   </p></li></ol></li><li class="step"><p>
  Vérifier que la fonction accepte le type exact des arguments en entrée.
  Si une fonction existe (il peut y en avoir uniquement une qui corresponde
  exactement dans tout l'ensemble des fonctions considérées), utiliser cette
  fonction. Le manque d'une correspondance exacte crée un risque de sécurité
  lors de l'appel, via un nom qualifié<a href="typeconv-func.html#ftn.FUNC-QUALIFIED-SECURITY" class="footnoteref"><sup class="footnoteref">[10]</sup></a>, d'une fonction trouvée dans un schéma
  permettant à des utilisateurs sans confiance de créer des objets. Dans de
  telles situations, convertir les arguments pour forcer une correspondance
  exacte. (Les cas impliquant le type <code class="type">unknown</code> ne trouveront
  jamais de correspondance à cette étape).
 </p></li><li class="step"><p>
  Si aucune correspondance n'est trouvée, vérifier si l'appel à la
  fonction apparaît être une requête spéciale de conversion de types.
  Cela arrive si l'appel à la fonction a juste un argument et si le nom
  de la fonction est le même que le nom (interne) de certains types de
  données.  De plus, l'argument de la fonction doit être soit un type
  inconnu soit, un type qui a une compatibilité binaire avec le type de
  données nommé, soit un type qui peut être converti dans le type de données
  indiqué en appliquant les fonctions d'entrées/sorties du type (c'est-à-dire
  que la conversion est vers ou à partir d'un type standard de chaîne). Quand
  ces conditions sont rencontrées, l'appel de la fonction est traité sous la
  forme d'une spécification <code class="literal">CAST</code>.
  <a href="#ftn.id-1.5.9.8.4.4.1.2" class="footnote"><sup class="footnote" id="id-1.5.9.8.4.4.1.2">[11]</sup></a>

 </p></li><li class="step"><p>
  Regarder pour la meilleure correspondance.
 </p><ol type="a" class="substeps"><li class="step"><p>
    Se débarrasser des fonctions candidates pour lesquelles les types en
    entrée ne correspondent pas et qui ne peuvent pas être convertis (en
    utilisant une conversion implicite) pour correspondre.  Le type
    <code class="type">unknown</code> est supposé être convertible vers n'importe quoi.
    Si un seul candidat reste, l'utiliser ; sinon, aller à la prochaine
    étape.
   </p></li><li class="step"><p>
    Si tout argument en entrée est un type domaine, le traiter comme son type
    de base pour toutes les étapes suivantes. Ceci nous assure que les domaines
    agissent comme leurs types de base pour la résolution des fonctions ambiguës.
   </p></li><li class="step"><p>
    Parcourir tous les candidats et garder ceux avec la correspondance la
    plus exacte par rapport aux types en entrée.
    Garder tous les candidats si aucun n'a de correspondance exacte. Si
    un seul candidat reste, l'utiliser ; sinon, aller à la prochaine
    étape.
   </p></li><li class="step"><p>
    Parcourir tous les candidats et garder ceux qui acceptent les types
    préférés (de la catégorie des types de données en entrée) aux positions
    où la conversion de types aurait été requise.  Garder tous les candidats
    si aucun n'accepte les types préférés. Si un seul candidat
    reste, l'utiliser ; sinon, aller à la prochaine étape.
   </p></li><li class="step"><p>
    Si des arguments en entrée sont <code class="type">unknown</code>, vérifier les
    catégories de types acceptées à la position de ces arguments par les
    candidats restants. À chaque position, sélectionner la catégorie
    <code class="type">chaîne de caractères</code> si un des candidats accepte cette
    catégorie (cette préférence envers les chaînes de caractères est
    appropriée depuis que le terme type-inconnu ressemble à une chaîne de
    caractères). Dans le cas contraire, si tous les candidats restants
    acceptent la même catégorie de types, sélectionner cette catégorie.
    Dans le cas contraire, échouer, car le choix correct ne peut pas être
    déduit sans plus d'indices.  Se débarrasser maintenant des candidats qui
    n'acceptent pas la catégorie sélectionnée.  De plus, si des candidats
    acceptent un type préféré dans cette catégorie, se débarrasser des
    candidats qui acceptent, pour cet argument, les types qui ne sont pas
    préférés.
    Garder tous les candidats si aucun ne survit à ces tests. Si un seul
    candidat reste, l'utiliser. Sinon, continuer avec l'étape suivante.
   </p></li><li class="step"><p>
    S'il y a des arguments à la fois <code class="type">unknown</code> et connus, et que tous
    les arguments de type connu ont le même type, supposer que les arguments
    <code class="type">unknown</code> sont de ce même type, et vérifier les candidats
    qui acceptent ce type aux positions des arguments de type <code class="type">unknown</code>.
    Si un seul candidat réussit ce test, l'utiliser. Sinon, échec.
   </p></li></ol></li></ol></div><p>
Notez que les règles de <span class="quote">« <span class="quote">correspondance optimale</span> »</span> sont
identiques pour la résolution de types concernant les opérateurs et les
fonctions. Quelques exemples suivent.
</p><div class="example" id="id-1.5.9.8.6"><p class="title"><strong>Exemple 10.6. Résolution de types pour les arguments de la fonction arrondi</strong></p><div class="example-contents"><p>
 Il n'existe qu'une seule fonction <code class="function">round</code>
 avec deux arguments (le premier est de type <code class="type">numeric</code>, le
 second est de type <code class="type">integer</code>). Ainsi, la requête suivante
 convertit automatiquement le type du premier argument de
 <code class="type">integer</code> vers <code class="type">numeric</code>.

 </p><pre class="screen">SELECT round(4, 4);

 round
--------
 4.0000
(1 row)</pre><p>

La requête est en fait transformée par l'analyseur en
</p><pre class="screen">SELECT round(CAST (4 AS numeric), 4);</pre><p>
</p><p>
Puisque le type <code class="type">numeric</code> est initialement assigné aux
constantes numériques avec un point décimal, la requête suivante ne
requièrera pas une conversion de types et pourra par conséquent être
un peu plus efficace :
</p><pre class="screen">SELECT round(4.0, 4);</pre><p>
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.8.7"><p class="title"><strong>Exemple 10.7. Résolution de fonction à arguments variables</strong></p><div class="example-contents"><p>
</p><pre class="screen">
CREATE FUNCTION public.variadic_example(VARIADIC numeric[]) RETURNS int
  LANGUAGE sql AS 'SELECT 1';
CREATE FUNCTION
 </pre><p>

 Cette fonction accepte, mais ne requiert pas, le mot-clé VARIADIC. Elle tolère
 des arguments à la fois entier et numérique :

 </p><pre class="screen">
SELECT public.variadic_example(0),
       public.variadic_example(0.0),
       public.variadic_example(VARIADIC array[0.0]);
 variadic_example | variadic_example | variadic_example
------------------+------------------+------------------
                1 |                1 |                1
(1 row)
 </pre><p>

 Néanmoins, le premier et le deuxième appel préféreront des fonctions plus
 spécifiques si elles sont disponibles :

 </p><pre class="screen">
CREATE FUNCTION public.variadic_example(numeric) RETURNS int
  LANGUAGE sql AS 'SELECT 2';
CREATE FUNCTION

CREATE FUNCTION public.variadic_example(int) RETURNS int
  LANGUAGE sql AS 'SELECT 3';
CREATE FUNCTION

SELECT public.variadic_example(0),
       public.variadic_example(0.0),
       public.variadic_example(VARIADIC array[0.0]);
 variadic_example | variadic_example | variadic_example
------------------+------------------+------------------
                3 |                2 |                1
(1 row)
 </pre><p>

 Étant donné la configuration par défaut et si seule la première fonction existe,
 le premier et le deuxième appel ne sont pas sécurisés. Tout utilisateur
 peut les intercepter en créant la deuxième et la troisième fonction. En utilisant
 une correspondance exacte du type d'argument et en utilisant le mot-clé
 <code class="literal">VARIADIC</code>, le troisième appel est sécurisé.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.8.8"><p class="title"><strong>Exemple 10.8. Résolution de types pour les fonctions retournant un segment de chaîne</strong></p><div class="example-contents"><p>
 Il existe plusieurs fonctions <code class="function">substr</code>, une d'entre
 elles prend les types <code class="type">text</code> et <code class="type">integer</code>.  Si
 cette fonction est appelée avec une constante de chaînes d'un type
 inconnu, le système choisit la fonction candidate qui accepte un
 argument issu de la catégorie préférée <code class="type">string</code>
 (c'est-à-dire de type <code class="type">text</code>).

 </p><pre class="screen">SELECT substr('1234', 3);

 substr
--------
     34
(1 row)</pre><p>
</p><p>
Si la chaîne de caractères est déclarée comme étant du type
<code class="type">varchar</code> (chaîne de caractères de longueur variable), ce
qui peut être le cas si elle vient d'une table, alors l'analyseur
essaiera de la convertir en <code class="type">text</code> :
</p><pre class="screen">SELECT substr(varchar '1234', 3);

 substr
--------
     34
(1 row)</pre><p>

Ceci est transformé par l'analyseur en
</p><pre class="screen">SELECT substr(CAST (varchar '1234' AS text), 3);</pre><p>
</p><p>
</p><div class="note"><h3 class="title">Note</h3><p>
L'analyseur apprend depuis le catalogue <code class="structname">pg_cast</code> que les
types <code class="type">text</code> et <code class="type">varchar</code> ont une compatibilité
binaire, ce qui veut dire que l'un peut être passé à une fonction qui
accepte l'autre sans avoir à faire de conversion physique. Par
conséquent, aucun appel de conversion de types n'est
réellement inséré dans ce cas.
</p></div><p>
</p><p>
Et si la fonction est appelée avec un argument de type
<code class="type">integer</code>, l'analyseur essaie de le convertir en
<code class="type">text</code> :
</p><pre class="screen">
SELECT substr(1234, 3);
ERROR:  function substr(integer, integer) does not exist
HINT:  No function matches the given name and argument types. You might need
to add explicit type casts.
 </pre><p>

 Ceci ne fonctionne pas, car <code class="type">integer</code> n'a pas de conversion
 implicite vers <code class="type">text</code>. Néanmoins, une conversion explicite
 fonctionnera :
 </p><pre class="screen">
SELECT substr(CAST (1234 AS text), 3);

 substr
--------
     34
(1 row)
 </pre><p>
</p></div></div><br class="example-break" /><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.FUNC-QUALIFIED-SECURITY" class="footnote"><p><a href="#FUNC-QUALIFIED-SECURITY" class="para"><sup class="para">[10] </sup></a>
      Le risque ne vient pas d'un nom sans qualification de schéma parce qu'un
      chemin de recherche contenant des schémas permettant à des utilisateurs
      sans confiance de créer des objets n'est pas un <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.10.6. Utilisation">modèle d'utilisation sécurisée des
       schémas</a>.
     </p></div><div id="ftn.id-1.5.9.8.4.4.1.2" class="footnote"><p><a href="#id-1.5.9.8.4.4.1.2" class="para"><sup class="para">[11] </sup></a>
    La raison de cette étape est le support des spécifications de conversion
    au format fonction pour les cas où la vraie fonction de conversion
    n'existe pas. S'il existe une fonction de conversion, elle est
    habituellement nommée suivant le nom du type en sortie et donc il n'est
    pas nécessaire d'avoir un cas spécial. Pour plus d'informations, voir
    <a class="xref" href="sql-createcast.html" title="CREATE CAST"><span class="refentrytitle">CREATE CAST</span></a>.
   </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="typeconv-oper.html" title="10.2. Opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 10.2. Opérateurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/typeconv-func.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-query.html" title="10.4. Stockage de valeurs">10.4. Stockage de valeurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/typeconv-func.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/typeconv.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
