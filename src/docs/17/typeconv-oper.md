---
title: "10.2. Opérateurs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Opérateurs</span><div class="supported-versions">Supported Versions: <a href="../18/typeconv-oper.html">18</a> / <strong>17</strong> / <a href="../16/typeconv-oper.html">16</a> / <a href="../15/typeconv-oper.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="typeconv-overview.html" title="10.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 10.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/typeconv-oper.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-func.html" title="10.3. Fonctions">10.3. Fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 10\.2\. Opérateurs { id="TYPECONV-OPER" }

<div class="pgContent"><a id="id-1.5.9.7.2" class="indexterm"></a><p>
   L'opérateur spécifique qui est référencé par une expression d'opérateur
   est déterminé par la procédure ci-dessous. Notez que cette procédure est
   indirectement affectée par l'ordre d'insertion des opérateurs, car cela va
   déterminer les sous-expressions prises en entrée des opérateurs. Voir la
   <a class="xref" href="sql-syntax-lexical.html#SQL-PRECEDENCE" title="4.1.6. Précédence d'opérateurs">Section 4.1.6</a> pour plus d'informations.
  </p><div class="procedure" id="id-1.5.9.7.4"><p class="title"><strong>Résolution de types pour les opérateurs</strong></p><ol class="procedure" type="1"><li class="step" id="OP-RESOL-SELECT"><p>
Sélectionner les opérateurs à examiner depuis le catalogue système
<code class="classname">pg_operator</code>.  Si un nom non qualifié
d'opérateur est utilisé (le cas habituel), les opérateurs examinés
sont ceux avec un nom et un nombre d'arguments corrects et qui sont
visibles dans le chemin de recherche courant (voir la
<a class="xref" href="ddl-schemas.html#DDL-SCHEMAS-PATH" title="5.10.3. Chemin de parcours des schémas">Section 5.10.3</a>).  Si un nom qualifié d'opérateur
a été donné, seuls les opérateurs dans le schéma spécifié sont
examinés.
</p><ol type="a" class="substeps"><li class="step"><p>
Si un chemin de recherche trouve de nombreux opérateurs avec des types
d'arguments identiques, seul sera examiné celui apparaissant le plus tôt dans
le chemin. Mais les opérateurs avec des types d'arguments différents sont
examinés sur une base d'égalité indépendamment de leur position dans le chemin
de recherche.
</p></li></ol></li><li class="step" id="OP-RESOL-EXACT-MATCH"><p>
Vérifier que l'opérateur accepte le type exact des arguments en
entrée.  Si un opérateur existe (il peut y en avoir uniquement un qui
corresponde exactement dans l'ensemble des opérateurs considérés),
utiliser cet opérateur. Le manque de correspondance exacte crée
un risque de sécurité lors de l'appel, via un nom qualifié
  <a href="#ftn.OP-QUALIFIED-SECURITY" class="footnote"><sup class="footnote" id="OP-QUALIFIED-SECURITY">[9]</sup></a>
  (inhabituel), tout opérateur trouvé dans un schéma permettant à des
  utilisateurs sans confiance de créer des objets. Dans de telles situations,
  convertir les arguments pour forcer une correspondance exacte.
 </p><ol type="a" class="substeps"><li class="step" id="OP-RESOL-EXACT-UNKNOWN"><p>
    Si un argument lors d'une invocation d'opérateur binaire est de type
    <code class="type">unknown</code> (NdT : inconnu), alors considérer pour ce contrôle
    que c'est le même type que l'autre argument.  Les invocations impliquant deux
    entrées de type <code class="type">unknown</code>, ou un opérateur préfixe avec en entrée
    une donnée de type <code class="type">unknown</code> ne trouveront jamais une correspondance
    à ce niveau.
   </p></li><li class="step" id="OP-RESOL-EXACT-DOMAIN"><p>
    Si un argument d'un opérateur binaire est de type <code class="type">unknown</code> et que
    l'autre est un domaine, vérifier ensuite s'il existe un opérateur qui accepte
    le type de base du domaine des deux côtés ; si c'est le cas, l'utiliser.
   </p></li></ol></li><li class="step" id="OP-RESOL-BEST-MATCH"><p>
  Rechercher la meilleure correspondance.
 </p><ol type="a" class="substeps"><li class="step"><p>
    Se débarrasser des opérateurs candidats pour lesquels les types en
    entrée ne correspondent pas et qui ne peuvent pas être convertis (en
    utilisant une conversion implicite) dans le type correspondant.
    Le type <code class="type">unknown</code> est supposé être convertible vers tout.
    Si un candidat reste, l'utiliser, sinon aller à la
    prochaine étape.
   </p></li><li class="step"><p>
    Si l'argument en entrée est d'un type de domaine, le traiter comme étant
    le type de base du domaine pour les étapes suivantes. Ceci nous assure
    que les domaines se comportent comme leur type de base pour la résolution
    d'opérateurs ambigus.
   </p></li><li class="step"><p>
    Parcourir tous les candidats et garder ceux avec la correspondance la
    plus exacte par rapport aux types en entrée.
    Garder tous les candidats si aucun n'a de correspondance exacte. Si
    un seul candidat reste, l'utiliser ; sinon, aller à la prochaine
    étape.
   </p></li><li class="step"><p>
    Parcourir tous les candidats et garder ceux qui acceptent les types
    préférés (de la catégorie des types de données en entrée) aux positions
    où la conversion de types aurait été requise.
    Garder tous les candidats si aucun n'accepte les types préférés. Si
    seulement un candidat reste, l'utiliser ; sinon aller à la prochaine
    étape.
   </p></li><li class="step"><p>
    Si des arguments en entrée sont <code class="type">unknown</code>, vérifier la
    catégorie des types acceptés à la position de ces arguments par les
    candidats restants. À chaque position, sélectionner la catégorie
    <code class="type">chaîne de caractères</code> si un des candidats accepte cette
    catégorie (cette préférence vers les chaînes de caractères est
    appropriée, car le terme type-inconnu ressemble à une chaîne de
    caractères).  Dans le cas contraire, si tous les candidats restants
    acceptent la même catégorie de types, sélectionner cette catégorie.
    Dans le cas contraire, échouer, car le choix correct ne peut pas être
    déduit sans plus d'indices.  Se débarrasser maintenant des candidats qui
    n'acceptent pas la catégorie sélectionnée. De plus, si des candidats
    acceptent un type préféré de cette catégorie, se débarrasser des
    candidats qui acceptent, pour cet argument, les types qui ne sont pas
    préférés.
    Conserver tous les candidats si aucun ne survit à ces tests. Si un
    candidat survit, utilisez-le ; sinon continuer avec l'étape suivante.
   </p></li><li class="step" id="OP-RESOL-LAST-UNKNOWN"><p>
    S'il y a des arguments à la fois <code class="type">unknown</code> et connus, et que tous
    les arguments de type connu ont le même type, supposer que les arguments
    <code class="type">unknown</code> sont de ce même type, et vérifier les candidats
    qui acceptent ce type aux positions des arguments de type <code class="type">unknown</code>.
    Si un seul candidat réussit ce test, l'utiliser. Sinon, échec.
   </p></li></ol></li></ol></div><p>
Quelques exemples suivent.
</p><div class="example" id="id-1.5.9.7.6"><p class="title"><strong>Exemple 10.1. Résolution du type d'opérateur racine carrée</strong></p><div class="example-contents"><p>
 Il n'existe qu'un seul opérateur racine carrée (préfixe <code class="literal">|/</code>)
 défini dans le catalogue standard. Il prend un argument de type <code class="type">double
  precision</code>. Le scanner affecte au début le type <code class="type">integer</code> à
 l'argument dans cette expression :
 </p><pre class="screen">
SELECT |/ 40 AS "square root of 40";
 square root of 40
-------------------
 6.324555320336759
 </pre><p>

 L'analyseur fait donc une conversion de types sur l'opérande et
 la requête est équivalente à

 </p><pre class="screen">SELECT |/ CAST(40 AS double precision) AS "square root of 40"</pre><p>
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.7.7"><p class="title"><strong>Exemple 10.2. Résolution de types pour les opérateurs de concaténation de chaînes</strong></p><div class="example-contents"><p>
La syntaxe d'une chaîne de caractères est utilisée pour travailler avec
les types chaînes, mais aussi avec les types d'extensions complexes.
Les chaînes de caractères avec un type non spécifié sont comparées avec
les opérateurs candidats probables.
</p><p>
Un exemple avec un argument non spécifié :
</p><pre class="screen">SELECT text 'abc' || 'def' AS "text and unknown";

 text and unknown
------------------
 abcdef
(1 row)</pre><p>
</p><p>
Dans ce cas, l'analyseur cherche à voir s'il existe un opérateur
prenant <code class="type">text</code> pour ses deux arguments.  Comme il y en a,
il suppose que le second argument devra être interprété comme un type
<code class="type">text</code>.
</p><p>
Voici une concaténation sur des valeurs de type non spécifié :
</p><pre class="screen">SELECT 'abc' || 'def' AS "unspecified";

 unspecified
-------------
 abcdef
(1 row)</pre><p>
</p><p>
Dans ce cas, il n'y a aucune allusion initiale sur le type à utiliser
puisqu'aucun type n'est spécifié dans la requête.  Donc, l'analyseur
regarde tous les opérateurs candidats et trouve qu'il existe des
candidats acceptant en entrée la catégorie chaîne de caractères
(string) et la catégorie morceaux de chaînes (bit-string).  Puisque la
catégorie chaînes de caractères est préférée quand elle est disponible,
cette catégorie est sélectionnée. Le type préféré pour la catégorie
chaînes étant <code class="type">text</code>, ce type est utilisé comme le type
spécifique pour résoudre les types inconnus.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.7.8"><p class="title"><strong>Exemple 10.3. Résolution de types pour les opérateurs de valeur absolue et de négation</strong></p><div class="example-contents"><p>
Le catalogue d'opérateurs de <span class="productname">PostgreSQL</span> a
plusieurs entrées pour l'opérateur de préfixe <code class="literal">@</code>. Ces entrées
implémentent toutes des opérations de valeur absolue pour des types variés de
données numériques.  Une de ces entrées est pour le type
<code class="type">float8</code> (réel) qui est le type préféré dans la catégorie
des numériques.  Par conséquent, <span class="productname">PostgreSQL</span>
utilisera cette entrée quand il sera en face d'un argument de type
<code class="type">unknown</code> :
</p><pre class="screen">SELECT @ '-4.5' AS "abs";
 abs
-----
 4.5
(1 row)</pre><p>
Le système a compris implicitement que le littéral de type
<code class="type">unknown</code> est de type <code class="type">float8</code> (réel) avant d'appliquer l'opérateur choisi. Nous
pouvons vérifier que <code class="type">float8</code>, et pas un autre type, a été
utilisé :
</p><pre class="screen">SELECT @ '-4.5e500' AS "abs";

ERROR:  "-4.5e500" is out of range for type double precision</pre><p>
</p><p>
D'un autre côté, l'opérateur préfixe <code class="literal">~</code> (négation bit par bit) est
défini seulement pour les types entiers et non pas pour
<code class="type">float8</code> (réel).  Ainsi, si nous essayons un cas similaire
avec <code class="literal">~</code>, nous obtenons :
</p><pre class="screen">SELECT ~ '20' AS "negation";

ERROR:  operator is not unique: ~ "unknown"
HINT:  Could not choose a best candidate operator. You might need to add explicit
type casts.</pre><p>
Ceci se produit parce que le système ne peut pas décider quel opérateur
doit être préféré parmi les différents opérateurs <code class="literal">~</code>
possibles.  Nous pouvons l'aider avec une conversion explicite :
</p><pre class="screen">SELECT ~ CAST('20' AS int8) AS "negation";

 negation
----------
      -21
(1 row)</pre><p>
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.7.9"><p class="title"><strong>Exemple 10.4. Résolution du type d'opérateur avec des inclusions de tableaux</strong></p><div class="example-contents"><p>
Voici un autre exemple de résolution d'un opérateur avec une entrée de type
connu et une entrée de type inconnu :
</p><pre class="screen">
SELECT array[1,2] &lt;@ '{1,2,3}' as "is subset";

 is subset
-----------
 t
(1 row)
 </pre><p>
 Le catalogue d'opérateurs pour <span class="productname">PostgreSQL</span> dispose de
 plusieurs entrées pour un opérateur <code class="literal">&lt;@</code>, mais les deux seuls
 qui peuvent accepter un tableau d'entiers en argument gauche sont ceux d'inclusion
 de tableaux (<code class="type">anyarray</code> <code class="literal">&lt;@</code> <code class="type">anyarray</code>)
 et d'inclusion d'intervalles
 (<code class="type">anyelement</code> <code class="literal">&lt;@</code> <code class="type">anyrange</code>).
 Comme aucun de ces pseudo-types polymorphiques (voir <a class="xref" href="datatype-pseudo.html" title="8.21. Pseudo-Types">Section 8.21</a>) n'est considéré comme préféré, l'analyseur ne peut
 pas résoudre l'ambiguïté sur cette base. Néanmoins, <a class="xref" href="typeconv-oper.html#OP-RESOL-LAST-UNKNOWN" title="Étape 3.f">Étape 3.f</a>
 dit de supposer que le littéral de type inconnu est du même type que
 l'autre entrée, c'est-à-dire dans cet exemple le tableau d'entiers. Maintenant,
 seul un des deux opérateurs peut correspondre, donc l'inclusion de tableaux
 est sélectionnée. (Si l'inclusion d'intervalles avait été sélectionnée, nous
 aurions obtenu une erreur, car la chaîne n'a pas le bon format pour un intervalle.)
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.7.10"><p class="title"><strong>Exemple 10.5. Opérateur personnalisé sur un domaine</strong></p><div class="example-contents"><p>
 Les utilisateurs essaient parfois de déclarer des opérateurs s'appliquant juste
 à un domaine. Ceci est possible, mais pas aussi intéressant que cela paraît, car
 les règles de résolution des opérateurs sont conçues pour sélectionner des
 opérateurs s'appliquant au type de base du domaine. Voici un exemple :
 </p><pre class="screen">
CREATE DOMAIN mon_texte AS text CHECK(...);
CREATE FUNCTION mon_texte_eq_text (mon_texte, text) RETURNS boolean AS ...;
CREATE OPERATOR = (procedure=mon_texte_eq_text, leftarg=mon_texte, rightarg=text);
CREATE TABLE ma_table (val mon_texte);

SELECT * FROM ma_table WHERE val = 'foo';
 </pre><p>
 Cette dernière requête n'utilisera pas l'opérateur personnalisé. L'analyseur
 verra tout d'abord s'il existe un opérateur <code class="type">mon_texte</code>
 <code class="literal">=</code> <code class="type">mon_texte</code>
 (<a class="xref" href="typeconv-oper.html#OP-RESOL-EXACT-UNKNOWN" title="Étape 2.a">Étape 2.a</a>) ; puis
 il considérera le type de base du domaine et verra s'il existe un opérateur
 <code class="type">text</code> <code class="literal">=</code> <code class="type">text</code>
 (<a class="xref" href="typeconv-oper.html#OP-RESOL-EXACT-DOMAIN" title="Étape 2.b">Étape 2.b</a>), ce qui est vrai ; donc il résout
 le littéral de type <code class="type">unknown</code> comme un type <code class="type">text</code> et
 utilise l'opérateur <code class="type">text</code> <code class="literal">=</code> <code class="type">text</code>.
 La seule façon d'obtenir l'utilisation de l'opérateur personnalisé est de convertir
 explicitement la valeur littérale :
 </p><pre class="screen">
SELECT * FROM ma_table WHERE val = text 'foo';
 </pre><p>
 de façon à ce que l'opérateur <code class="type">mon_texte</code> <code class="literal">=</code>
 <code class="type">text</code> soit immédiatement trouvé suivant la règle de correspondance
 exacte. Si les règles de meilleure correspondance sont atteintes, elles
 discriminent complètement les opérateurs sur les domaines. Dans le cas
 contraire, un tel opérateur créerait trop d'échecs sur des opérateurs ambigus,
 car les règles de conversion considèrent en permanence un domaine comme réductible
 à son type de base, et de ce fait, l'opérateur du domaine serait considéré comme
 utilisable dans les mêmes cas qu'un opérateur de même nom sur le type de base.
</p></div></div><br class="example-break" /><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.OP-QUALIFIED-SECURITY" class="footnote"><p><a href="#OP-QUALIFIED-SECURITY" class="para"><sup class="para">[9] </sup></a>
    Le risque ne vient pas d'un nom sans qualification de schéma, parce qu'un
    chemin de recherche contenant des schémas permettant à des utilisateurs
    sans confiance de créer des objets n'est pas un <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.10.6. Utilisation">modèle d'utilisation sécurisée des
     schémas</a>.
   </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="typeconv-overview.html" title="10.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 10.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="typeconv.html" title="Chapitre 10. Conversion de types"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/typeconv-oper.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="typeconv-func.html" title="10.3. Fonctions">10.3. Fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/typeconv-oper.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/typeconv.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
