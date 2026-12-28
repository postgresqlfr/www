---
title: "38.13. Types utilisateur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Types utilisateur</span><div class="supported-versions">Supported Versions: <a href="../18/xtypes.html">18</a> / <a href="../17/xtypes.html">17</a> / <a href="../16/xtypes.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="xaggr.html" title="38.12. Agrégats utilisateur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.12. Agrégats utilisateur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xtypes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xoper.html" title="38.14. Opérateurs définis par l&#x27;utilisateur">38.14. Opérateurs définis par l&#x27;utilisateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.13\. Types utilisateur { id="XTYPES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="xtypes.html#XTYPES-TOAST">38.13.1. Considérations sur les TOAST</a></span></dt></dl></div><a id="id-1.8.3.16.2" class="indexterm"></a><p>
  Comme cela est décrit dans la <a class="xref" href="extend-type-system.html" title="38.2. Le système des types de PostgreSQL">Section 38.2</a>,
  <span class="productname">PostgreSQL</span> peut être étendu pour supporter de
  nouveaux types de données. Cette section décrit la définition de nouveaux
  types basiques. Ces types de données sont définis en-dessous du
  <acronym class="acronym">SQL</acronym>. Créer un nouveau type requiert d'implanter des
  fonctions dans un langage de bas niveau, généralement
  le C.
 </p><p>
  Les exemples de cette section sont disponibles dans
  <code class="filename">complex.sql</code> et <code class="filename">complex.c</code>
  du répertoire <code class="filename">src/tutorial</code> de la distribution.
  Voir le fichier <code class="filename">README</code> de ce répertoire pour les instructions
  d'exécution des exemples.
 </p><p>
  <a id="id-1.8.3.16.5.1" class="indexterm"></a>
  <a id="id-1.8.3.16.5.2" class="indexterm"></a>
  Un type utilisateur doit toujours posséder des fonctions d'entrée et de sortie.
  Ces fonctions déterminent la présentation du type en chaînes de caractères
  (pour la saisie par l'utilisateur et le renvoi à l'utilisateur) et son
  organisation en mémoire. La fonction d'entrée prend comme argument une
  chaîne de caractères terminée par NULL et retourne la représentation interne
  (en mémoire) du type. La fonction de sortie prend en argument la
  représentation interne du type et retourne une chaîne de caractères terminée
  par NULL.
 </p><p>
  Il est possible de faire plus que stocker un type, mais il faut pour cela
  implanter des fonctions supplémentaires gérant les opérations souhaitées.
 </p><p>
  Soit le cas d'un type <code class="type">complex</code> représentant les nombres complexes. Une
  façon naturelle de représenter un nombre complexe en mémoire passe par la
  structure C suivante :

  </p><pre class="programlisting">typedef struct Complex {
    double      x;
    double      y;
} Complex;
  </pre><p>

  Ce type ne pouvant tenir sur une simple valeur <code class="type">Datum</code>, il sera passé
  par référence.
 </p><p>
  La représentation externe du type se fera sous la forme de la chaîne
  <code class="literal">(x,y)</code>.
 </p><p>
  En général, les fonctions d'entrée et de sortie ne sont pas compliquées à
  écrire, particulièrement la fonction de sortie.
  Mais lors de la définition de la représentation externe du type par une
  chaîne de caractères, il faudra peut-être écrire un analyseur complet et
  robuste, comme fonction d'entrée, pour cette représentation. Par exemple :

  </p><pre class="programlisting">PG_FUNCTION_INFO_V1(complex_in);

Datum
complex_in(PG_FUNCTION_ARGS)
{
    char       *str = PG_GETARG_CSTRING(0);
    double      x,
                y;
    Complex    *result;

    if (sscanf(str, " ( %lf , %lf )", &amp;x, &amp;y) != 2)
        ereport(ERROR,
                (errcode(ERRCODE_INVALID_TEXT_REPRESENTATION),
                 errmsg("invalid input syntax for type: \"%s\"",
                        str)));

    result = (Complex *) palloc(sizeof(Complex));
    result-&gt;x = x;
    result-&gt;y = y;
    PG_RETURN_POINTER(result);
}
</pre><p>

  La fonction de sortie peut s'écrire simplement :

</p><pre class="programlisting">PG_FUNCTION_INFO_V1(complex_out);

Datum
complex_out(PG_FUNCTION_ARGS)
{
    Complex    *complex = (Complex *) PG_GETARG_POINTER(0);
    char       *result;

    result = psprintf("(%g,%g)", complex-&gt;x, complex-&gt;y);
    PG_RETURN_CSTRING(result);
}
</pre><p>
 </p><p>
  Il est particulièrement important de veiller à ce que les fonctions d'entrée
  et de sortie soient bien inversées l'une par rapport à l'autre. Dans le cas
  contraire, de grosses difficultés pourraient apparaître lors de la sauvegarde
  de la base dans un fichier en vue d'une future relecture de ce fichier.
  Ceci est un problème particulièrement fréquent lorsque des nombres
  à virgule flottante entrent en jeu.
</p><p>
  De manière optionnelle, un type utilisateur peut fournir des
  routines d'entrée et de sortie binaires. Les entrées/sorties binaires sont
  normalement plus rapides mais moins portables que les entrées/sorties
  textuelles. Comme avec les entrées/sorties textuelles, c'est l'utilisateur
  qui définit précisément la représentation binaire externe. La plupart des
  types de données intégrés tentent de fournir une représentation binaire
  indépendante de la machine. Dans le cas du type <code class="type">complex</code>,
  des convertisseurs d'entrées/sorties binaires pour le type
  <code class="type">float8</code> sont utilisés :

</p><pre class="programlisting">PG_FUNCTION_INFO_V1(complex_recv);

Datum
complex_recv(PG_FUNCTION_ARGS)
{
    StringInfo  buf = (StringInfo) PG_GETARG_POINTER(0);
    Complex    *result;

    result = (Complex *) palloc(sizeof(Complex));
    result-&gt;x = pq_getmsgfloat8(buf);
    result-&gt;y = pq_getmsgfloat8(buf);
    PG_RETURN_POINTER(result);
}

PG_FUNCTION_INFO_V1(complex_send);

Datum
complex_send(PG_FUNCTION_ARGS)
{
    Complex    *complex = (Complex *) PG_GETARG_POINTER(0);
    StringInfoData buf;

    pq_begintypsend(&amp;buf);
    pq_sendfloat8(&amp;buf, complex-&gt;x);
    pq_sendfloat8(&amp;buf, complex-&gt;y);
    PG_RETURN_BYTEA_P(pq_endtypsend(&amp;buf));
}
</pre><p>
 </p><p>
  Lorsque les fonctions d'entrée/sortie sont écrites et
  compilées en une bibliothèque partagée, le type
  <code class="type">complex</code> peut être défini en SQL. Tout d'abord,
  il est déclaré comme un type shell :

</p></div>

```sql
CREATE TYPE complex;
  
```

<div class="pgContent"><p>

  Ceci sert de paramètre qui permet de mettre en référence le type pendant
  la définition de ses fonctions E/S. Les fonctions E/S peuvent alors être
  définies :

  </p></div>

```sql
CREATE FUNCTION complex_in(cstring)
    RETURNS complex
    AS 'filename'
    LANGUAGE C IMMUTABLE STRICT;

CREATE FUNCTION complex_out(complex)
    RETURNS cstring
    AS 'filename'
    LANGUAGE C IMMUTABLE STRICT;

CREATE FUNCTION complex_recv(internal)
   RETURNS complex
   AS 'filename'
   LANGUAGE C IMMUTABLE STRICT;

CREATE FUNCTION complex_send(complex)
   RETURNS bytea
   AS 'filename'
   LANGUAGE C IMMUTABLE STRICT;
  
```

<div class="pgContent"><p>
 </p><p>
  La définition du type de données peut ensuite être fournie complètement :
  </p></div>

```sql
CREATE TYPE complex (
   internallength = 16,
   input = complex_in,
   output = complex_out,
   receive = complex_recv,
   send = complex_send,
   alignment = double
);
  
```

<div class="pgContent"><p>
 </p><p>
  <a id="id-1.8.3.16.14.1" class="indexterm"></a>
  Quand un nouveau type de base est défini,
  <span class="productname">PostgreSQL</span> fournit automatiquement le support pour
  des tableaux de ce type. Le type tableau a habituellement le nom du type de
  base préfixé par un caractère souligné (<code class="literal">_</code>).
 </p><p>
  Lorsque le type de données existe, il est possible de déclarer les fonctions
  supplémentaires de définition des opérations utiles pour ce type.
  Les opérateurs peuvent alors être définis par dessus ces fonctions et, si
  nécessaire, des classes d'opérateurs peuvent être créées pour
  le support de l'indexage du type de données. Ces couches supplémentaires sont
  discutées dans les sections suivantes.
 </p><p>
  Si la représentation interne du type de données est de longueur variable, la
  représentation interne doit poursuivre l'organisation standard pour une
  donnée de longueur variable : les quatre premiers octets doivent être
  un champ <code class="type">char[4]</code> qui n'est jamais accédé directement (nommé
  <code class="structfield">vl_len_</code>). Vous devez utiliser la macro
  <code class="function">SET_VARSIZE()</code> pour enregistrer la taille totale de la
  donnée (ceci incluant le champ de longueur lui-même) dans ce champ et
  <code class="function">VARSIZE()</code> pour la récupérer. (Ces macros existent parce
  que le champ de longueur pourrait être encodé suivant la plateforme.)
 </p><p>
  Pour plus de détails, voir la description de la commande <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>.
 </p></div>

### 38\.13\.1\. Considérations sur les TOAST { id="XTYPES-TOAST" }

<div class="pgContent"><a id="id-1.8.3.16.18.2" class="indexterm"></a><p>
   Si les valeurs du type de données varient en taille (sous la forme interne),
   il est généralement préférable que le type de données soit marqué comme TOAST-able (voir
   <a class="xref" href="storage-toast.html" title="73.2. TOAST">Section 73.2</a>). Vous devez le faire même si les données sont
   trop petites pour être compressées ou stockées en externe car
   <acronym class="acronym">TOAST</acronym> peut aussi gagner de la place sur des petites
   données en réduisant la surcharge de l'en-tête.
  </p><p>
   Pour supporter un stockage <acronym class="acronym">TOAST</acronym>, les fonctions C opérant
   sur le type de données doivent toujours faire très attention à déballer les
   valeurs dans le TOAST qui leur sont données par
   <code class="function">PG_DETOAST_DATUM</code>. (Ce détail est généralement caché en
   définissant les macros <code class="function">GETARG_DATATYPE_P</code> spécifiques au
   type.) Puis, lors de l'exécution de la commande <code class="command">CREATE
    TYPE</code>, indiquez la longueur interne comme
   <code class="literal">variable</code> et sélectionnez certaines options de stockage
   spécifiques autres que <code class="literal">plain</code>.
  </p><p>
   Si l'alignement n'est pas important (soit seulement pour une fonction
   spécifique soit parce que le type de données spécifie un alignement par
   octet), alors il est possible d'éviter
   <code class="function">PG_DETOAST_DATUM</code>. Vous pouvez utiliser
   <code class="function">PG_DETOAST_DATUM_PACKED</code> à la place (habituellement
   caché par une macro <code class="function">GETARG_DATATYPE_PP</code>) et utiliser les
   macros <code class="function">VARSIZE_ANY_EXHDR</code> et
   <code class="function">VARDATA_ANY</code> pour accéder à un datum potentiellement
   packagé.
   Encore une fois, les données renvoyées par ces macros ne sont pas alignées
   même si la définition du type de données indique un alignement. Si
   l'alignement est important pour vous, vous devez passer par l'interface
   habituelle, <code class="function">PG_DETOAST_DATUM</code>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Un ancien code déclare fréquemment <code class="structfield">vl_len_</code>
    comme un champ de type <code class="type">int32</code> au lieu de
    <code class="type">char[4]</code>. C'est correct tant que la définition de la structure
    a d'autres champs qui ont au moins un alignement <code class="type">int32</code>.
    Mais il est dangereux d'utiliser une telle définition de structure en
    travaillant avec un datum potentiellement mal aligné ; le compilateur
    peut le prendre comme une indication pour supposer que le datum est en
    fait aligné, ceci amenant des « core dump » sur des architectures qui
    sont strictes sur l'alignement.
   </p></div><p>
   Une autre fonctionnalité, activée par le support des
   <acronym class="acronym">TOAST</acronym> est la possibilité d'avoir une représentation des
   données <em class="firstterm">étendue</em> en mémoire qui est plus agréable à
   utiliser que le format enregistré sur disque. Le format de stockage varlena
   standard ou plat (<span class="quote">« <span class="quote">flat</span> »</span>) est en fait juste un ensemble
   d'octets ; par exemple, il ne peut pas contenir de pointeurs car il
   pourrait être copié à d'autres emplacements en mémoire. Pour les types de
   données complexes, le format plat pourrait être assez coûteux à utiliser,
   donc <span class="productname">PostgreSQL</span> fournit une façon
   d'<span class="quote">« <span class="quote">étendre</span> »</span> le format plat en une représentation qui est plus
   confortable à utiliser, puis passe ce format en mémoire entre les fonctions
   du type de données.
  </p><p>
   Pour utiliser le stockage étendu, un type de données doit fournir un format
   étendu qui suit les règles données dans
   <code class="filename">src/include/utils/expandeddatum.h</code>, et fournir des
   fonctions pour <span class="quote">« <span class="quote">étendre</span> »</span> une valeur varlena plate en un format
   étendu et <span class="quote">« <span class="quote">aplatir</span> »</span> un format étendu en une représentation
   varlena standard. Puis s'assurer que toutes les fonctions C pour le type de
   données puissent accepter chaque représentation, si possible en
   convertissant l'une en l'autre immédiatement à réception. Ceci ne nécessite
   pas de corriger les fonctions existantes pour le type de données car la
   macro standard <code class="function">PG_DETOAST_DATUM</code> est définie pour
   convertir les entrées étendues dans le format plat standard. De ce fait, les
   fonctions existantes qui fonctionnent avec le format varlena plat
   continueront de fonctionner, bien que moins efficacement, avec des entrées
   étendues ; elles n'ont pas besoin d'être converties jusqu'à ou à moins
   que d'avoir de meilleures performances soit important.
  </p><p>
   Les fonctions C qui savent comment fonctionner avec une représentation
   étendue tombent typiquement dans deux catégories : celles qui savent
   seulement gérer le format étendu et celles qui peuvent gérer les deux
   formats. Les premières sont plus simples à écrire mais peuvent être moins
   performantes car la conversion d'une entrée à plat vers sa forme étendue par
   une seule fonction pourrait coûter plus que ce qui est gagné par le format
   étendu. Lorsque seul le format étendu est géré, la conversion des entrées à
   plat vers le format étendu peut être cachée à l'intérieur d'une macro de
   récupération des arguments, pour que la fonction n'apparaisse pas plus
   complexe qu'une fonction travaillant avec le format varlena standard. Pour
   gérer les deux types d'entrée, écrire une fonction de récupération des
   arguments qui peut enelver du toast les entrées varlena externes, à court
   en-tête et compressées, mais qui n'étend pas les entrées. Une telle fonction
   peut être définie comme renvoyant un pointeur vers une union du fichier
   varlena à plat et du format étendu. Ils peuvent utiliser la macro
   <code class="function">VARATT_IS_EXPANDED_HEADER()</code> pour déterminer le format
   reçu.
  </p><p>
   L'infrastructure <acronym class="acronym">TOAST</acronym> permet non seulement de distinguer
   les valeurs varlena standard des valeurs étendues, mais aussi de distinguer
   les pointeurs <span class="quote">« <span class="quote">read-write</span> »</span> et <span class="quote">« <span class="quote">read-only</span> »</span> vers les
   valeurs étendues. Les fonctions C qui ont seulement besoin d'examiner une
   valeur étendue ou qui vont seulement la changer d'une façon sûre et non
   visible sémantiquement, doivent ne pas faire attention au type de pointeur
   qu'elles ont reçus. Les fonctions C qui produisent une version modifiée
   d'une valeur en entrée sont autorisées à modifier une valeur étendue en
   entrée directement si elles reçoivent un pointeur read-only ; dans ce
   cas, elles doivent tout d'abord copier la valeur pour produire la nouvelle
   valeur à modifier. Une fonction C qui a construit une nouvelle valeur
   étendue devrait toujours renvoyer un pointeur read-write vers ce dernier. De
   plus, une fonction C qui modifie une valeur étendue en read-write devrait
   faire attention à laisser la valeur dans un état propre s'il échoue en
   chemin.
  </p><p>
   Pour des exemples de code sur des valeurs étendues, voir l'infrastructure
   sur les tableaux standards, tout particulièrement
   <code class="filename">src/backend/utils/adt/array_expanded.c</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="xaggr.html" title="38.12. Agrégats utilisateur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.12. Agrégats utilisateur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xtypes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xoper.html" title="38.14. Opérateurs définis par l&#x27;utilisateur">38.14. Opérateurs définis par l&#x27;utilisateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/xtypes.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xtypes.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
