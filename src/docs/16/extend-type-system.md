---
title: "38.2. Le système des types de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Le système des types de <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/extend-type-system.html">18</a> / <a href="../17/extend-type-system.html">17</a> / <strong>16</strong> / <a href="../15/extend-type-system.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="extend-how.html" title="38.1. L&#x27;extensibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.1. L&#x27;extensibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/extend-type-system.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xfunc.html" title="38.3. Fonctions utilisateur">38.3. Fonctions utilisateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.2\. Le système des types de <span class="productname">PostgreSQL</span> { id="EXTEND-TYPE-SYSTEM" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="extend-type-system.html#EXTEND-TYPE-SYSTEM-BASE">38.2.1. Les types de base</a></span></dt><dt><span class="sect2"><a href="extend-type-system.html#EXTEND-TYPE-SYSTEM-CONTAINER">38.2.2. Les types conteneurs</a></span></dt><dt><span class="sect2"><a href="extend-type-system.html#EXTEND-TYPE-SYSTEM-DOMAINS">38.2.3. Les domaines</a></span></dt><dt><span class="sect2"><a href="extend-type-system.html#EXTEND-TYPE-SYSTEM-PSEUDO">38.2.4. Pseudo-types</a></span></dt><dt><span class="sect2"><a href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC">38.2.5. Types et fonctions polymorphes</a></span></dt></dl></div><a id="id-1.8.3.5.2" class="indexterm"></a><a id="id-1.8.3.5.3" class="indexterm"></a><a id="id-1.8.3.5.4" class="indexterm"></a><a id="id-1.8.3.5.5" class="indexterm"></a><a id="id-1.8.3.5.6" class="indexterm"></a><a id="id-1.8.3.5.7" class="indexterm"></a><p>
   Les types de données de <span class="productname">PostgreSQL</span> sont répartis
   en types de base, types conteneurs, domaines et pseudo-types.
  </p></div>

### 38\.2\.1\. Les types de base { id="EXTEND-TYPE-SYSTEM-BASE" }

<div class="pgContent"><p>
    Les types de base sont ceux qui, comme <code class="type">integer</code>, sont implantés
    sous le niveau du langage <acronym class="acronym">SQL</acronym> (typiquement dans un
    langage de bas niveau comme le C). Ils correspondent généralement à ce que
    l'on appelle les types de données abstraits.
    <span class="productname">PostgreSQL</span> ne peut opérer sur de tels types
    qu'au moyen de fonctions utilisateur et n'en comprend le fonctionnement que
    dans la limite de la description qu'en a fait l'utilisateur. Les types de
    base internes sont décrits dans <a class="xref" href="datatype.html" title="Chapitre 8. Types de données">Chapitre 8</a>.
   </p><p>
    Les types énumérés (enum) peuvent être considérés comme une sous-catégorie
    des types de base. La différence principale est qu'ils peuvent être créés
    en utilisant juste les commandes <acronym class="acronym">SQL</acronym>, sans
    programmation de bas niveau. Référez-vous à <a class="xref" href="datatype-enum.html" title="8.7. Types énumération">Section 8.7</a> pour plus d'informations.
   </p></div>

### 38\.2\.2\. Les types conteneurs { id="EXTEND-TYPE-SYSTEM-CONTAINER" }

<div class="pgContent"><p>
    <span class="productname">PostgreSQL</span> a trois genres de types
    <span class="quote">« <span class="quote">conteneurs</span> »</span>, qui sont des types contenant plusieurs valeurs
    d'autres types. Ce sont des tableaux, des valeurs composites et des
    intervalles.
   </p><p>
    Les tableaux peuvent contenir plusieurs valeurs qui sont toutes du même
    type. Un type tableau est automatiquement créé pour chaque type de base,
    type composite, type intervalle et type domaine. Par contre, il n'y a pas
    de tableaux de tableaux. Pour ce qui concerne le système de typage, les
    tableaux multi-dimensionnels sont identiques aux tableaux
    uni-dimensionnels. Référez-vous à <a class="xref" href="arrays.html" title="8.15. Tableaux">Section 8.15</a> pour plus
    d'informations.
   </p><p>
    Les types composites, ou types lignes, sont créés chaque fois qu'un
    utilisateur crée une table. Il est également possible de définir un type
    composite autonome sans table associée. Un type composite n'est
    qu'une simple liste de types de base avec des noms de champs associés. Une
    valeur de type composite est une ligne ou un enregistrement de valeurs de
    champ. La <a class="xref" href="rowtypes.html" title="8.16. Types composites">Section 8.16</a>
    fournit de plus amples informations sur ces types.
   </p><p>

    Un type intervalle (<span class="foreignphrase"><em class="foreignphrase">range</em></span>) peut contenir
    deux valeurs de même type, qui sont les bornes inférieure et supérieure de
    l'intervalle. Les types intervalle sont créés par les utilisateurs,
    bien que quelques-uns soient intégrés.

    Référez-vous à <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a> pour plus d'informations.
   </p></div>

### 38\.2\.3\. Les domaines { id="EXTEND-TYPE-SYSTEM-DOMAINS" }

<div class="pgContent"><p>
    Un domaine est basé sur un type sous-jacent donné particulier, et est
    interchangeable avec ce type dans beaucoup d'utilisations. Cependant,
    un domaine peut avoir des contraintes restreignant ses valeurs à un
    sous-ensemble de ce que permet le type sous-jacent. Les domaines sont
    créés avec la fonction <acronym class="acronym">SQL</acronym> <a class="xref" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="refentrytitle">CREATE DOMAIN</span></a>.
    Référez-vous à <a class="xref" href="domains.html" title="8.18. Types domaine">Section 8.18</a> pour plus d'informations.
   </p></div>

### 38\.2\.4\. Pseudo\-types { id="EXTEND-TYPE-SYSTEM-PSEUDO" }

<div class="pgContent"><p>
    Il existe quelques <span class="quote">« <span class="quote">pseudo-types</span> »</span> pour des besoins
    particuliers. Les pseudo-types ne peuvent pas apparaître comme champs de
    table ou comme composants de types conteneurs, mais ils peuvent être
    utilisés pour déclarer les types des arguments et des résultats de
    fonctions. Dans le système de typage, ils fournissent un mécanisme
    d'identification des classes spéciales de fonctions. La
    <a class="xref" href="datatype-pseudo.html#DATATYPE-PSEUDOTYPES-TABLE" title="Tableau 8.27. Pseudo-Types">Tableau 8.27</a> donne la liste des
    pseudo-types qui existent.
   </p></div>

### 38\.2\.5\. Types et fonctions polymorphes { id="EXTEND-TYPES-POLYMORPHIC" }

<div class="pgContent"><a id="id-1.8.3.5.13.2" class="indexterm"></a><a id="id-1.8.3.5.13.3" class="indexterm"></a><a id="id-1.8.3.5.13.4" class="indexterm"></a><a id="id-1.8.3.5.13.5" class="indexterm"></a><p>
    Les pseudo-types ayant un intérêt particulier sont les <em class="firstterm">types
     polymorphiques</em>, utilisés pour déclarer des
    <em class="firstterm">fonctions polymorphiques</em>. Cette puissante
    fonctionnalité permet à une définition unique de fonction d'opérer sur
    différents types de données, le type de données étant déterminé par le
    type passé lors d'un appel donné. Les types polymorphiques sont indiqués
    dans <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC-TABLE" title="Tableau 38.1. Types polymorphiques">Tableau 38.1</a>. Quelques exemples
    de leurs usages apparaissent dans <a class="xref" href="xfunc-sql.html#XFUNC-SQL-POLYMORPHIC-FUNCTIONS" title="38.5.11. Fonctions SQL polymorphes">Section 38.5.11</a>.
   </p><div class="table" id="EXTEND-TYPES-POLYMORPHIC-TABLE"><p class="title"><strong>Tableau 38.1. Types polymorphiques</strong></p><div class="table-contents"><table class="table" summary="Types polymorphiques" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /></colgroup><thead><tr><th>Nom</th><th>Famille</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">anyelement</code></td><td>Simple</td><td>Indique qu'une fonction accepte n'importe quel type de données</td></tr><tr><td><code class="type">anyarray</code></td><td>Simple</td><td>Indique qu'une fonction accepte n'importe quel type de données tableau.</td></tr><tr><td><code class="type">anynonarray</code></td><td>Simple</td><td>Indique qu'une fonction accepte n'importe quel type de données
        qui n'est pas un tableau</td></tr><tr><td><code class="type">anyenum</code></td><td>Simple</td><td>Indique que cette fonction accepte n'importe quel type de données enum
        (voir <a class="xref" href="datatype-enum.html" title="8.7. Types énumération">Section 8.7</a>)
       </td></tr><tr><td><code class="type">anyrange</code></td><td>Simple</td><td>Indique que cette fonction accepte n'importe quel type interval
        (voir <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a>)
       </td></tr><tr><td><code class="type">anymultirange</code></td><td>Simple</td><td>Indique qu'une fonction accepte tout type de données multirange
       (voir <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a>)
       </td></tr><tr><td><code class="type">anycompatible</code></td><td>Common</td><td>
        Indique que la fonction accepte n'importe quel type de données, avec
        promotion automatique d'arguments multiples en un type de données commun.
       </td></tr><tr><td><code class="type">anycompatiblearray</code></td><td>Common</td><td>
        Indique que la fonction accepte n'importe quel type de données tableau, avec
        promotion automatique d'arguments multiples en un type de données commun.
       </td></tr><tr><td><code class="type">anycompatiblenonarray</code></td><td>Common</td><td>
        Indique que la fonction accepte n'importe quel type de données qui
        n'est pas un tableau, avec promotion automatique d'arguments multiples
        en un type de données commun.
       </td></tr><tr><td><code class="type">anycompatiblerange</code></td><td>Common</td><td>
        Indique que la fonction accepte n'importe quel type de données interval, avec
        promotion automatique d'arguments multiples en un type de données commun.
       </td></tr><tr><td><code class="type">anycompatiblemultirange</code></td><td>Common</td><td>Indique qu'une fonction accepte tout type de données multirange,
       avec une promotion automatique de plusieurs arguments vers un type de
       données commun</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Les arguments et résultats polymorphes sont liés entre eux et sont résolus
    dans un type de données spécifique quand une requête faisant appel à une
    fonction polymorphe est analysée. Quand il y a plus d'un argument
    polymorphique, les types de données courants doivent correspondre comme
    décrit ci-dessous. Si le type de résultat de la fonction est
    polymorphique, or que ses arguments de sortie sont de types
    polymorphiques, alors les types de ces résultats sont déduits par les
    types polymorphiques en entrée présents comme décrit ci-dessous.
   </p><p>
    Pour les types polymorphiques de famille <span class="quote">« <span class="quote">simple</span> »</span>, la
    correspondance et les règles de déduction fonctionnent ainsi :
   </p><p>
    Chaque occurrence (argument
    ou valeur de retour) déclarée comme <code class="type">anyelement</code>
    peut prendre n'importe quel type réel de données mais, lors d'un
    appel de fonction donné, elles doivent toutes avoir le
    <span class="emphasis"><em>même</em></span> type réel. Chaque occurrence déclarée comme
    <code class="type">anyarray</code> peut prendre n'importe quel type de données tableau.
    De façon similaire, les occurrences déclarées en tant que
    <code class="type">anyrange</code> doivent toutes être du même type.
    <code class="type">anymultirange</code>.
   </p><p>
    De la même façon, si des occurrences sont déclarées comme
    <code class="type">anyarray</code> et d'autres comme <code class="type">anyelement</code> ou
    <code class="type">anyarray</code>, le type réel de tableau des occurrences
    <code class="type">anyarray</code> doit être un tableau dont les éléments sont du même
    type que ceux apparaissant dans les occurrences de type
    <code class="type">anyelement</code>. <code class="type">anynonarray</code> est traité de la même
    façon que <code class="type">anyelement</code> mais ajoute une contrainte
    supplémentaire. Le type réel ne doit pas être un tableau.
    <code class="type">anyenum</code> est traité de la même façon que
    <code class="type">anyelement</code> mais ajoute une contrainte supplémentaire. Le
    type doit être un type enuméré.
   </p><p>
    De façon similaire, S'il existe des positions déclarées
    <code class="type">anyrange</code> et d'autres déclarées <code class="type">anyelement</code> ou
    <code class="type">anyarray</code>, le type intervalle réel dans les positions
    <code class="type">anyrange</code> doit être un intervalle dont le sous-type est le
    même type apparaissant dans les positions <code class="type">anyelement</code> et le
    même que le type élément des positions <code class="type">anyarray</code>. S'il existe
    des positions déclarées <code class="type">anymultirange</code>, leur type multirange
    réel doit contenir des intervalles correspondant aux paramètres déclarés
    <code class="type">anyrange</code> et des éléments de base correspondant aux
    paramètres déclarés <code class="type">anyelement</code> et <code class="type">anyarray</code>.
   </p><p>
    Ainsi, quand plusieurs occurrences d'argument sont déclarées avec un type
    polymorphe, seules certaines combinaisons de
    types réels d'argument sont autorisées. Par exemple, une fonction déclarée
    comme <code class="literal">foo(anyelement, anyelement)</code> peut prendre comme
    arguments n'importe quelles valeurs à condition qu'elles soient du même
    type de données.
   </p><p>
    Quand la valeur renvoyée par une fonction est déclarée de type polymorphe,
    il doit exister au moins une occurrence d'argument également polymorphe, et
    le type réel de donnée passé comme argument détermine le(s) type(s) réel(s)
    du résultat renvoyé lors de cet appel à la fonction. Par exemple, s'il
    n'existe pas déjà un mécanisme d'indexation d'éléments de
    tableau, on peut définir une fonction qui code ce mécanisme :
    <code class="literal">indice(anyarray, integer) returns anyelement</code>. La
    déclaration de fonction contraint le premier argument réel à être de type
    tableau et permet à l'analyseur d'inférer le type correct de résultat à
    partir du type réel du premier argument. Une fonction déclarée de cette
    façon <code class="literal">f(anyarray) returns anyenum</code> n'accepte que des
    tableaux contenant des valeurs de type enum.
   </p><p>
    Dans la plupart des cas, l'analyseur peut inférer que le type de données
    réel pour un type résultat polymorphique pour des arguments qui sont d'un
    type polymorphique différent dans la même famille  par exemple
    <code class="type">anyarray</code> peut
    être déduit à partir de <code class="type">anyelement</code> et vice versa. Une exception
    est qu'un résultat polymorphique de type <code class="type">anyrange</code> nécessite
    un argument de type <code class="type">anyrange</code> ; il ne peut pas être
    déduit d'arguments <code class="type">anyarray</code> ou <code class="type">anyelement</code>. Ceci
    est dû au fait qu'il pourrait y avoir plusieurs types d'intervalles avec
    le même sous-type.
   </p><p>
    <code class="type">anynonarray</code> et <code class="type">anyenum</code> ne représentent
    pas des variables de type séparé ; elles sont du même type que
    <code class="type">anyelement</code>, mais avec une contrainte supplémentaire. Par
    exemple, déclarer une fonction <code class="literal">f(anyelement, anyenum)</code>
    est équivalent à la déclarer <code class="literal">f(anyenum, anyenum)</code> :
    les deux arguments réels doivent être du même type enum.
   </p><p>
    Pour la famille de types polymorphiques <span class="quote">« <span class="quote">common</span> »</span>, la
    correspondance et les règles de déduction fonctionnent presque pareilles
    que pour la famille <span class="quote">« <span class="quote">simple</span> »</span>, avec une différence majeure :
    les types courants des arguments n'ont pas besoin d'être identiques,
    aussi longtemps qu'ils peuvent être implicitement convertis en un type commun simple.
    Le type commun est sélectionné en suivant la même règle que pour <code class="literal">UNION</code>
    et les constructions liées (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>).
    La sélection du type commun considère les types présents
    <code class="type">anycompatible</code> et <code class="type">anycompatiblenonarray</code> en entrée,
    les éléments de type tableau <code class="type">anycompatiblearray</code> en entrée, et
    les sous-types <code class="type">anycompatiblerange</code> et
    <code class="type">anycompatiblemultirange</code> en entrée.
    Si <code class="type">anycompatiblenonarray</code> est présent, alors le type commun doit
    être un type qui n'est pas un tableau. Une fois le type commun identifié, les arguments
    en position <code class="type">anycompatible</code> et <code class="type">anycompatiblenonarray</code>
    sont automatiquement convertis en ce type, et les arguments en position
    <code class="type">anycompatiblearray</code> sont automatiquement convertis en type tableau
    pour ce type.

   </p><p>
    Du fait qu'il n'y a pas de moyen de sélectionner le type interval à partir
    uniquement de son sous-type, l'usage de <code class="type">anycompatiblerange</code>
    et/ou <code class="type">anycompatiblemultirange</code> requiert que tous les
    arguments déclarés avec ce type aient le même type range et/ou
    multirange, et que le type du sous-type est en accord avec le type commun
    sélectionné, pour qu'il n'y ait pas de conversion nécessaire de la valeur
    de l'intervalle. Comme avec <code class="type">anyrange</code> et
    <code class="type">anymultirange</code>, l'usage de <code class="type">anycompatiblerange</code> et
    <code class="type">anymultirange</code> en tant que type de résultat de fonction
    demande qu'il y ait un argument <code class="type">anycompatiblerange</code> ou
    <code class="type">anycompatiblemultirange</code>.
   </p><p>
    Notez qu'il n'y a aucun type <code class="type">anycompatibleenum</code>. Un tel
    type ne serait pas très utile, du fait qu'il n'y a normalement aucune
    conversion implicite de types enum, signifiant ainsi qu'il n'y aura aucune
    façon de résoudre un type commun pour des entrées enum différentes.
   </p><p>
    Les familles polymorphiques <span class="quote">« <span class="quote">simple</span> »</span> et <span class="quote">« <span class="quote">common</span> »</span>
    représentent deux ensembles de types de variable indépendants. Considérez
    par exemple :
    </p></div>

```sql
CREATE FUNCTION myfunc(a anyelement, b anyelement,
                       c anycompatible, d anycompatible)
RETURNS anycompatible AS ...
    
```

<div class="pgContent"><p>
    Dans un appel de cette fonction, les deux premières entrées doivent avoir
    le même type exact. Les deux dernières entrées doivent être convertibles
    en un type commun, mais ce type nécessite d'être complétement différent du type
    des deux premières entrées. Le résultat aura le type commun des deux
    dernières entrées.
   </p><p>
    Une fonction variadic (c'est-à-dire une fonction acceptant un nombre
    variable d'arguments, comme dans <a class="xref" href="xfunc-sql.html#XFUNC-SQL-VARIADIC-FUNCTIONS" title="38.5.6. Fonctions SQL avec un nombre variables d'arguments">Section 38.5.6</a>) peut être polymorphique :
    cela se fait en déclarant son dernier paramètre <code class="literal">VARIADIC</code>
    <code class="type">anyarray</code> ou <code class="literal">VARIADIC</code>
    <code class="type">anycompatiblearray</code>. Pour s'assurer de la correspondance des
    arguments et déterminer le type de la valeur en retour, ce type de
    fonction se comporte de la même façon que si vous aviez écrit le nombre
    approprié de paramètres <code class="type">anynonarray</code> ou
    <code class="type">anycompatiblenonarray</code>.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="extend-how.html" title="38.1. L&#x27;extensibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.1. L&#x27;extensibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/extend-type-system.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xfunc.html" title="38.3. Fonctions utilisateur">38.3. Fonctions utilisateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/extend-type-system.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/extend.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
