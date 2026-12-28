---
title: "CREATE CAST"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE CAST</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createcast.html">18</a> / <a href="../17/sql-createcast.html">17</a> / <strong>16</strong> / <a href="../15/sql-createcast.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createaggregate.html" title="CREATE AGGREGATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE AGGREGATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createcast.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createcollation.html" title="CREATE COLLATION">CREATE COLLATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATECAST"></a><div class="titlepage"></div><a id="id-1.9.3.58.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE CAST</span>

<div class="pgContent"><p>CREATE CAST — Définir un transtypage</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE CAST (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>)
    WITH FUNCTION <em class="replaceable"><code>nom_fonction</code></em> [ (<em class="replaceable"><code>type_argument</code></em> [, ...]) ]
    [ AS ASSIGNMENT | AS IMPLICIT ]

CREATE CAST (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>)
    WITHOUT FUNCTION
    [ AS ASSIGNMENT | AS IMPLICIT ]

CREATE CAST (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>)
    WITH INOUT
    [ AS ASSIGNMENT | AS IMPLICIT ]
  </pre></div>

## Description { id="SQL-CREATECAST-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE CAST</code> définit un transtypage. Un transtypage
   spécifie l'opération de conversion entre deux types de
   données. Par exemple :
   </p></div>

```sql
SELECT CAST(42 AS float8);
   
```

<div class="pgContent"><p>
   convertit la constante entière 42 en <code class="type">float8</code> en appelant
   une fonction précédemment définie, <code class="literal">float8(int4)</code> dans le cas
   présent (si aucun transtypage convenable n'a été défini, la conversion échoue).
  </p><p>
   Deux types peuvent être <em class="firstterm">coercibles binairement</em>,
   ce qui signifie que le transtypage peut être fait <span class="quote">« <span class="quote">gratuitement</span> »</span>
   sans invoquer aucune fonction. Ceci impose que les valeurs correspondantes
   aient la même représentation interne. Par exemple, les types <code class="type">text</code> et
   <code class="type">varchar</code> sont coercibles binairement dans les deux sens. La coercibilité
   binaire n'est pas forcément une relation symétrique. Par exemple, le transtypage
   du type <code class="type">xml</code> au type <code class="type">text</code> peut être fait gratuitement dans
   l'implémentation actuelle, mais l'opération inverse nécessite une fonction qui fasse
   au moins une validation syntaxique. (Deux types qui sont coercibles binairement dans
   les deux sens sont aussi appelés binairement compatibles.)
  </p><p>
   Vous pouvez définir un transtypage comme <em class="firstterm">transtypage I/O</em>
   en utilisant la syntaxe <code class="literal">WITH INOUT</code>. Un transtype I/O est
   effectué en appelant la fonction de sortie du type de données source, et en
   passant la chaîne résultante à la fonction d'entrée du type de données
   cible. Dans la plupart des cas, cette fonctionnalité évite d'avoir à écrire
   une fonction de transtypage séparée pour la conversion. Un transtypage I/O
   agit de la même façon qu'un transtypage standard basé sur une fonction. Seule
   l'implémentation diffère.
  </p><p>
   Un transtypage peut être appelé explicitement.
   Par exemple : <code class="literal">CAST(<em class="replaceable"><code>x</code></em> AS
    <em class="replaceable"><code>nomtype</code></em>)</code> ou
   <em class="replaceable"><code>x</code></em><code class="literal">::</code><em class="replaceable"><code>nomtype</code></em>.
  </p><p>
   Si le transtypage est marqué <code class="literal">AS ASSIGNMENT</code> (NDT : à l'affectation),
   alors son appel peut être
   implicite lors de l'affectation d'une valeur à une colonne du
   type de donnée cible. Par exemple, en supposant que
   <code class="literal">foo.f1</code> soit une colonne de type <code class="type">text</code> :
   </p></div>

```sql
INSERT INTO foo (f1) VALUES (42);
   
```

<div class="pgContent"><p>
   est autorisé si la conversion du type <code class="type">integer</code> vers le type
   <code class="type">text</code> est indiquée <code class="literal">AS ASSIGNMENT</code>. Dans le cas contraire,
   c'est interdit. Le terme de <em class="firstterm">transtypage d'affectation</em>
   est utilisé pour décrire ce type de conversion.
  </p><p>
   Si la conversion est marquée <code class="literal">AS IMPLICIT</code>, alors elle
   peut être appelée implicitement dans tout contexte, soit par une affectation
   soit en interne dans une expression (nous utilisons généralement le terme
   <em class="firstterm">conversion implicite</em> pour décrire ce type de
   conversion.)
   Par exemple, voici une requête :
   </p></div>

```sql
SELECT 2 + 4.0;
   
```

<div class="pgContent"><p>
   L'analyseur marque au début les constantes comme étant de type
   <code class="type">integer</code> et <code class="type">numeric</code> respectivement. Il n'existe pas
   d'opérateur <code class="type">integer</code> <code class="literal">+</code> <code class="type">numeric</code>
   dans les catalogues systèmes mais il existe un opérateur
   <code class="type">numeric</code> <code class="literal">+</code> <code class="type">numeric</code>. La requête
   sera un succès si une conversion de <code class="type">integer</code> vers
   <code class="type">numeric</code> est disponible et marquée <code class="literal">AS IMPLICIT</code>
    --  ce qui est le cas. L'analyseur appliquera la conversion implicite
   et résoudra la requête comme si elle avait été écrite de cette façon :
   </p></div>

```sql
SELECT CAST ( 2 AS numeric ) + 4.0;
   
```

<div class="pgContent"><p>
  </p><p>
   Maintenant, les catalogues fournissent aussi une conversion de
   <code class="type">numeric</code> vers <code class="type">integer</code>. Si cette conversion était
   marquée <code class="literal">AS IMPLICIT</code>  --  mais ce n'est pas le cas
    --  alors l'analyseur devra choisir entre l'interprétation ci-dessus et
   son alternative (la conversion de la constante <code class="type">numeric</code> en un
   <code class="type">integer</code>) et appliquer l'opérateur <code class="type">integer</code>
   <code class="literal">+</code> <code class="type">integer</code>. Comme il n'a aucune information
   qui lui permettrait de choisir le meilleur moyen, il abandonne et déclare la
   requête comme étant ambigüe. Le fait qu'une seule des conversions est
   indiquée comme implicite est le moyen par lequel nous apprenons à l'analyseur
   de préférer la première solution (c'est-à-dire de transformer une expression
   <code class="type">numeric</code>-and-<code class="type">integer</code> en
   <code class="type">numeric</code>) ; il n'y a pas d'autre moyen.
  </p><p>
   Il est conseillé d'être conservateur sur le marquage du caractère implicite
   des transtypages. Une surabondance de transtypages implicites peut conduire
   <span class="productname">PostgreSQL</span> à interpréter étrangement des commandes,
   voire à se retrouver dans l'incapacité totale de les résoudre parce que plusieurs
   interprétations s'avèrent envisageables. Une bonne règle est de ne réaliser
   des transtypages implicites que pour les transformations entre types de la
   même catégorie générale et qui préservent l'information. Par exemple,
   la conversion entre <code class="type">int2</code> et <code class="type">int4</code> peut être
   raisonnablement implicite mais celle entre <code class="type">float8</code> et
   <code class="type">int4</code> est probablement réservée à l'affectation. Les
   transtypages inter-catégories, tels que de <code class="type">text</code> vers <code class="type">int4</code>,
   sont préférablement exécutés dans le seul mode explicite.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il est parfois nécessaire, pour des raisons de convivialité ou de respect des standards,
    de fournir plusieurs transtypages implicites sur un ensemble de types de données. Ceux-ci
    peuvent alors entraîner des ambiguités qui ne peuvent être évitées, comme ci-dessus. L'analyseur
    possède pour ces cas une heuristique de secours s'appuyant sur les <em class="firstterm">catégories de types</em>
    et les <em class="firstterm">types préférés</em>, qui peut aider à fournir le comportement attendu
    dans ce genre de cas. Voir <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>
    pour plus de détails.
   </p></div><p>
   Pour créer un transtypage, il faut être propriétaire
   du type source ou destination et avoir le droit <code class="literal">USAGE</code>
   sur l'autre type. Seul le superutilisateur peut créer
   un transtypage binairement compatible (une erreur sur un tel transtypage
   peut aisément engendrer un arrêt brutal du serveur).
  </p></div>

## Paramètres { id="id-1.9.3.58.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>typesource</code></em></span></dt><dd><p>
      Le nom du type de donnée source du transtypage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>typecible</code></em></span></dt><dd><p>
      Le nom du type de donnée cible du transtypage.
     </p></dd><dt><span class="term"><code class="literal"><em class="replaceable"><code>nom_fonction</code></em>[(<em class="replaceable"><code>type_argument</code></em> [, ...])]</code></span></dt><dd><p>
      La fonction utilisée pour effectuer la conversion. Le nom de la fonction
      peut être qualifié du nom du schéma. Si ce n'est pas le cas, la
      fonction est recherchée dans le chemin des schémas. Le type de données
      résultant de la fonction doit correspondre au type cible du transtypage.
      Ses arguments sont explicités ci-dessous.
      Si aucune liste d'arguments n'est spécifiée, le nom de la fonction doit
      être unique dans son schéma.
     </p></dd><dt><span class="term"><code class="literal">WITHOUT FUNCTION</code></span></dt><dd><p>
      Indication d'une compatibilité binaire entre le type source et le type
      cible pour qu'aucune fonction ne soit requise pour effectuer la
      conversion.
     </p></dd><dt><span class="term"><code class="literal">WITH INOUT</code></span></dt><dd><p>
      Inique que le transtypage est un transtypage I/O, effectué en appelant
      la fonction de sortie du type de données source, et en passant
      la chaîne résultante à la fonction d'entrée du type de données cible.
     </p></dd><dt><span class="term"><code class="literal">AS ASSIGNMENT</code></span></dt><dd><p>
      Lors d'une affectation, l'invocation du transtypage peut être implicite.
     </p></dd><dt><span class="term"><code class="literal">AS IMPLICIT</code></span></dt><dd><p>
      L'invocation du transtypage peut être implicite dans tout contexte.
     </p></dd></dl></div><p>
   Les fonctions de transtypage ont un à trois arguments. Le
   premier argument est du même type que le type source ou doit être compatible
   avec ce type. Le deuxième argument, si fourni,
   doit être de type <code class="type">integer</code>. Il stocke le modificateur de type associé au type de
   destination, ou <code class="literal">-1</code> en l'absence de modificateur. Le troisième
   argument, si fourni,  doit être de type <code class="type">boolean</code>. Il vaut
   <code class="literal">true</code> si la conversion est explicite, <code class="literal">false</code> dans le
   cas contraire. Bizarrement, le standard SQL appelle des comportements
   différents pour les transtypages explicites et implicites dans certains
   cas. Ce paramètre est fourni pour les fonctions qui implémentent
   de tel transtypages. Il n'est pas recommandé de concevoir des types de
   données utilisateur entrant dans ce cas de figure.
  </p><p>
   Le type de retour d'une fonction de transtypage doit être identique
   ou coercible binairement avec le type cible du transtypage.
  </p><p>
   En général, un transtypage correspond à des types source et destination
   différents. Cependant, il est permis de déclarer un transtypage entre
   types source et destination identiques si la fonction de transtypage a
   plus d'un argument. Cette possibilité est utilisée pour représenter dans le
   catalogue système des fonctions de transtypage agissant sur la longueur d'un type.
   La fonction nommée est utilisée pour convertir la valeur d'un type à la valeur du
   modificateur de type fournie par le second argument.
  </p><p>
   Quand un transtypage concerne des types source et destination différents
   et que la fonction a plus d'un argument, le transtypage
   et la conversion de longueur du type destination sont
   faites en une seule étape. Quand une telle entrée n'est pas disponible, le
   transtypage vers un type qui utilise un modificateur de type implique deux
   étapes, une pour convertir les types de données et la seconde
   pour appliquer le modificateur.
  </p><p>
   Le transtypage du ou vers le type d'un domaine n'a actuellement pas d'effet.
   Transtyper d'un ou vers un domaine utilise le transtypage associé avec
   son type sous-jacent.
  </p></div>

## Notes { id="SQL-CREATECAST-NOTES" }

<div class="pgContent"><p>
   <a class="link" href="sql-dropcast.html" title="DROP CAST"><code class="command">DROP CAST</code></a> est utilisé
   pour supprimer les transtypages utilisateur.
  </p><p>
   Pour convertir les types dans les deux sens, il est obligatoire de déclarer explicitement les deux sens.
  </p><a id="id-1.9.3.58.7.4" class="indexterm"></a><p>
   Il est n'est pas nécessaire habituellement de créer des conversions entre des types
   définis par l'utilisateur et des types de chaîne standards (<code class="type">text</code>,
   <code class="type">varchar</code> et<code class="type">char(<em class="replaceable"><code>n</code></em>)</code>, pas plus
   que pour des types définis par l'utilisateur définis comme entrant dans la catégorie
   des chaînes).
   <span class="productname">PostgreSQL</span> fournit un transtypage I/O automatique pour cela.
   Ce transtypage automatique vers des types chaînes est traité comme des transtypages
   d'affectation, alors que les transtypages automatiques à partir de types chaîne sont
   de type explicite seulement.
   Vous pouvez changer ce comportement en déclarant votre propre conversion
   pour remplacer une conversion automatique. La seule raison usuelle
   de le faire est de vouloir rendre l'appel de la conversion plus simple que le paramétrage
   standard (affectation seulement ou explicite seulement).
   Une autre raison envisageable
   est de vouloir que la conversion se comporte différement de la fonction
   I/O du type ; mais c'est suffisamment déroutant pour que vous y pensiez
   à deux fois avant de le faire. (Un petit nombre de types internes ont
   en fait des comportements différents pour les conversions, principalement
   à cause des besoins du standard SQL.)
  </p><p>
   Bien que cela ne soit pas requis, il est recommandé de
   suivre l'ancienne convention de nommage des fonctions de transtypage
   en fonction du type de données de destination. Beaucoup d'utilisateurs sont
   habitués à convertir des types de données à l'aide d'une notation
   de style fonction, c'est-à-dire
   <em class="replaceable"><code>nom_type</code></em>(<em class="replaceable"><code>x</code></em>). En fait, cette
   notation n'est ni plus ni moins qu'un appel à la fonction d'implantation du transtypage ;
   sa gestion n'est pas spécifique à un transtypage. Le non-respect de cette convention peut
   surprendre certains utilisateurs. Puisque
   <span class="productname">PostgreSQL</span> permet de surcharger un même nom de fonction avec
   différents types d'argument, il n'y a aucune difficulté à avoir plusieurs
   fonctions de conversion vers des types différents qui utilisent toutes le même
   nom de type destination.
  </p><div class="note"><h3 class="title">Note</h3><p>
    En fait, le paragraphe précédent est une sursimplification : il existe
    deux cas pour lesquels une construction d'appel de fonction sera traitée
    comme une demande de conversion sans qu'il y ait correspondance avec une
    fonction réelle. Si un appel de fonction
    <em class="replaceable"><code>nom</code></em>(<em class="replaceable"><code>x</code></em>) ne correspond
    pas exactement à une fonction existante, mais que
    <em class="replaceable"><code>nom</code></em> est le nom d'un type de données et que
    <code class="structname">pg_cast</code> fournit une conversion compatible
    binairement vers ce type à partir du type <em class="replaceable"><code>x</code></em>,
    alors l'appel sera construit à partir de la conversion compatible
    binairement. Cette exception est faite pour que les conversions compatibles
    binairement puissent être appelées en utilisant la syntaxe fonctionnelle,
    même si la fonction manque. De ce fait, s'il n'y pas d'entrée dans
    <code class="structname">pg_cast</code> mais que la conversion serait à partir de
    ou vers un type chaîne, l'appel sera réalisé avec une conversion I/O.
    Cette exception autorise l'appel de conversion I/O en utilisant la syntaxe
    fonctionnelle.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    Il existe aussi une exception à l'exception : le transtypage I/O
    convertissant des types composites en types chaîne de caractères ne peut
    pas être appelé en utilisant la syntaxe fonctionnelle, mais doit être
    écrite avec la syntaxe de transtypage explicite (soit
    <code class="literal">CAST</code> soit <code class="literal">::</code>). Cette exception a été
    ajoutée car, après l'introduction du transtypage I/O automatique, il était
    trop facile de provoquer par erreur une telle conversion alors que l'intention
    était de référencer une fonction ou une colonne.
   </p></div></div>

## Exemples { id="SQL-CREATECAST-EXAMPLES" }

<div class="pgContent"><p>
   Création d'un transtypage d'affectation du type <code class="type">bigint</code> vers le type
   <code class="type">int4</code> à l'aide de la fonction
   <code class="literal">int4(bigint)</code> :
   </p></div>

```sql
CREATE CAST (bigint AS int4) WITH FUNCTION int4(bigint) AS ASSIGNMENT;
   
```

<div class="pgContent"><p>
   (Ce transtypage est déjà prédéfini dans le système.)
  </p></div>

## Compatibilité { id="SQL-CREATECAST-COMPAT" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE CAST</code> est conforme à <acronym class="acronym">SQL</acronym>
   à ceci près que SQL ne mentionne pas les types binairement compatibles et les arguments
   supplémentaires pour les fonctions d'implantation. <code class="literal">AS IMPLICIT</code>
   est aussi une extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-CREATECAST-SEEALSO" }

<div class="pgContent"><p>
   <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>,
   <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>,
   <a class="xref" href="sql-dropcast.html" title="DROP CAST"><span class="refentrytitle">DROP CAST</span></a>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createaggregate.html" title="CREATE AGGREGATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE AGGREGATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createcast.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createcollation.html" title="CREATE COLLATION">CREATE COLLATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-createcast.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_cast.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
