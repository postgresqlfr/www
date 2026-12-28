---
title: "41.3. Déclarations"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Déclarations</span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-declarations.html">18</a> / <strong>17</strong> / <a href="../16/plpgsql-declarations.html">16</a> / <a href="../15/plpgsql-declarations.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-structure.html" title="41.2. Structure de PL/pgSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.2. Structure de PL/pgSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-declarations.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-expressions.html" title="41.4. Expressions">41.4. Expressions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 41\.3\. Déclarations { id="PLPGSQL-DECLARATIONS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-declarations.html#PLPGSQL-DECLARATION-PARAMETERS">41.3.1. Déclarer des paramètres de fonctions</a></span></dt><dt><span class="sect2"><a href="plpgsql-declarations.html#PLPGSQL-DECLARATION-ALIAS">41.3.2. <code class="literal">ALIAS</code></a></span></dt><dt><span class="sect2"><a href="plpgsql-declarations.html#PLPGSQL-DECLARATION-TYPE">41.3.3. Copie de types</a></span></dt><dt><span class="sect2"><a href="plpgsql-declarations.html#PLPGSQL-DECLARATION-ROWTYPES">41.3.4. Types ligne</a></span></dt><dt><span class="sect2"><a href="plpgsql-declarations.html#PLPGSQL-DECLARATION-RECORDS">41.3.5. Types record</a></span></dt><dt><span class="sect2"><a href="plpgsql-declarations.html#PLPGSQL-DECLARATION-COLLATION">41.3.6. Collationnement des variables <span class="application">PL/pgSQL</span></a></span></dt></dl></div><p>
   Toutes les variables utilisées dans un bloc doivent être déclarées dans la
   section déclaration du bloc. Les seules exceptions sont que la variable de
   boucle d'une boucle <code class="literal">FOR</code> effectuant une itération sur
   des valeurs entières est automatiquement déclarée comme variable entière
   (type integer), et de la même façon une variable de boucle
   <code class="literal">FOR</code> effectuant une itération sur le résultat d'un
   curseur est automatiquement déclarée comme variable de type
   record.
  </p><p>
   Les variables <span class="application">PL/pgSQL</span> peuvent être de n'importe quel type de données
   tels que <code class="type">integer</code>, <code class="type">varchar</code> et
   <code class="type">char</code>.
  </p><p>
   Quelques exemples de déclaration de variables :
   </p><pre class="programlisting">id_utilisateur integer;
quantité numeric(5);
url varchar;
ma_ligne nom_table%ROWTYPE;
mon_champ nom_table.nom_colonne%TYPE;
une_ligne RECORD;
   </pre><p>
  </p><p>
   La syntaxe générale d'une déclaration de variable est :
   </p><pre class="synopsis"><em class="replaceable"><code>nom</code></em> [<span class="optional"> CONSTANT </span>] <em class="replaceable"><code>type</code></em> [<span class="optional"> COLLATE <em class="replaceable"><code>nom_collationnement</code></em> </span>] [<span class="optional"> NOT NULL </span>] [<span class="optional"> { DEFAULT | := | = } <em class="replaceable"><code>expression</code></em> </span>];
   </pre><p>
   La clause <code class="literal">DEFAULT</code>, si indiquée, spécifie la valeur
   initiale affectée à la variable quand on entre dans le bloc.
   Si la clause <code class="literal">DEFAULT</code> n'est pas indiquée, la variable
   est initialisée à la valeur <acronym class="acronym">SQL</acronym> NULL.
   L'option <code class="literal">CONSTANT</code> empêche la modification de la
   variable après initialisation, de sorte que sa valeur reste constante pour la durée du bloc.
   L'option <code class="literal">COLLATE</code> indique le collationnement à
   utiliser pour la variable (voir <a class="xref" href="plpgsql-declarations.html#PLPGSQL-DECLARATION-COLLATION" title="41.3.6. Collationnement des variables PL/pgSQL">Section 41.3.6</a>).
   Si <code class="literal">NOT NULL</code> est spécifié, l'affectation d'une valeur
   NULL aboutira à une erreur d'exécution. Les valeurs par défaut de toutes
   les variables déclarées <code class="literal">NOT NULL</code> doivent être
   précisées, donc non NULL.
   Le signe d'égalité (<code class="literal">=</code>) peut être utilisé à la place de
   <code class="literal">:=</code>, qui lui est conforme au PL/SQL.
  </p><p>
   La valeur par défaut d'une variable est évaluée et affectée à la variable
   à chaque entrée du bloc (pas seulement une fois lors de l'appel de la
   fonction). Ainsi, par exemple, l'affectation de <code class="literal">now()</code>
   à une variable de type  <code class="type">timestamp</code> donnera à la variable
   l'heure de l'appel de la fonction courante, et non l'heure au moment où
   la fonction a été précompilée.
  </p><p>
   Exemples :
   </p><pre class="programlisting">quantité integer DEFAULT 32;
url varchar := 'http://mysite.com';
transaction_time CONSTANT timestamp with time zone := now();
</pre><p>
     </p><p>
      Une fois déclarée, la valeur d'une valeur peut être utilisée dans les
      expressions d'initialisation qui suivent, dans le même bloc. Par
      exemple :
</p></div>

```sql
DECLARE
  x integer := 1;
  y integer := x + 1;
```

<div class="pgContent"><p>
  </p></div>

### 41\.3\.1\. Déclarer des paramètres de fonctions { id="PLPGSQL-DECLARATION-PARAMETERS" }

<div class="pgContent"><p>
    Les paramètres passés aux fonctions sont nommés par les identifiants
    <code class="literal">$1</code>, <code class="literal">$2</code>,
    etc.  Éventuellement, des alias peuvent être déclarés pour les noms de paramètres
    de type <code class="literal">$<em class="replaceable"><code>n</code></em></code> afin d'améliorer la
    lisibilité. L'alias ou l'identifiant numérique peuvent être utilisés indifféremment
    pour se référer à la valeur du paramètre.
   </p><p>
    Il existe deux façons de créer un alias. La façon préférée est de donner
    un nom au paramètre dans la commande <code class="command">CREATE FUNCTION</code>,
    par exemple :

    </p></div>

```sql
CREATE FUNCTION taxe_ventes(sous_total real) RETURNS real AS $$
BEGIN
    RETURN sous_total * 0.06;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>
    L'autre façon est de déclarer explicitement un alias en utilisant la
    syntaxe de déclaration :

    </p><pre class="synopsis"><em class="replaceable"><code>nom</code></em> ALIAS FOR $<em class="replaceable"><code>n</code></em>;
    </pre><p>

    Le même exemple dans ce style ressemble à ceci :
    </p></div>

```sql
CREATE FUNCTION taxe_ventes(real) RETURNS real AS $$
DECLARE
    sous_total ALIAS FOR $1;
BEGIN
    RETURN sous_total * 0.06;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>
   </p><div class="note"><h3 class="title">Note</h3><p>
     Ces deux exemples ne sont pas complètement identiques. Dans le premier cas,
     <code class="literal">sous_total</code> peut être référencé comme
     <code class="literal">taxe_ventes.sous_total</code>, alors que ce n'est pas possible
     dans le second cas. (Si nous avions attaché un label au bloc interne,
     <code class="literal">sous_total</code> aurait pu utiliser ce label à la place.)
    </p></div><p>
    Quelques exemples de plus :
    </p></div>

```sql
CREATE FUNCTION instr(varchar, integer) RETURNS integer AS $$
DECLARE
    v_string ALIAS FOR $1;
    index ALIAS FOR $2;
BEGIN
    -- quelques traitements utilisant ici v_string et index
END;
$$ LANGUAGE plpgsql;


CREATE FUNCTION concat_champs_selectionnes(in_t un_nom_de_table) RETURNS text AS $$
BEGIN
    RETURN in_t.f1 || in_t.f3 || in_t.f5 || in_t.f7;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>
   </p><p>
    Quand une fonction <span class="application">PL/pgSQL</span> est déclarée avec
    des paramètres en sortie, ces derniers se voient attribués les noms
    <code class="literal">$<em class="replaceable"><code>n</code></em></code> et des alias optionnels
    de la même façon que les paramètres en entrée. Un paramètre en sortie est
    une variable qui commence avec la valeur NULL ; il
    devrait se voir attribuer une valeur lors de l'exécution de la fonction.
    La valeur finale du paramètre est ce qui est renvoyée. Par exemple,
    l'exemple taxe_ventes peut s'écrire de cette façon :

    </p></div>

```sql
CREATE FUNCTION taxe_ventes(sous_total real, OUT taxe real) AS $$
BEGIN
    taxe := sous_total * 0.06;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>

    Notez que nous avons omis <code class="literal">RETURNS real</code>. Nous aurions
    pu l'inclure mais cela aurait été redondant.
   </p><p>
    Pour appeler une fonction avec des paramètres <code class="literal">OUT</code>,
    omettez les paramètres en sortie dans l'appel de la fonction :
</p></div>

```sql
SELECT sales_tax(100.00);
```

<div class="pgContent"><p>
   </p><p>
    Les paramètres en sortie sont encore plus utiles lors du retour de
    plusieurs valeurs. Un exemple trivial est :

    </p></div>

```sql
CREATE FUNCTION somme_n_produits(x int, y int, OUT somme int, OUT produit int) AS $$
BEGIN
    somme := x + y;
    produit := x * y;
END;
$$ LANGUAGE plpgsql;

SELECT * FROM somme_n_produits(2, 4);
 somme | produit
-------+---------
     6 |       8
    
```

<div class="pgContent"><p>

    D'après ce qui a été vu dans la <a class="xref" href="xfunc-sql.html#XFUNC-OUTPUT-PARAMETERS" title="36.5.4. Fonctions SQL avec des paramètres en sortie">Section 36.5.4</a>,
    ceci crée réellement un type d'enregistrement anonyme pour les résultats
    de la fonction. Si une clause <code class="literal">RETURNS</code> est donnée, elle doit
    spécifier <code class="literal">RETURNS record</code>.
   </p><p>
    Ceci fonctionne aussi avec les procédures, par exemple :

    </p></div>

```sql
CREATE PROCEDURE sum_n_product(x int, y int, OUT sum int, OUT prod int) AS $$
BEGIN
    sum := x + y;
    prod := x * y;
END;
$$ LANGUAGE plpgsql;
```

<div class="pgContent"><p>

    Dans un appel à une procédure, tous les paramètres doivent être spécifiés.
    Pour les paramètres en sortie, <code class="literal">NULL</code> pourrait être
    indiqué lors de l'appel de la procédure en SQL :

    </p></div>

```sql
CALL sum_n_product(2, 4, NULL, NULL);

 sum | prod
-----+------
   6 |    8
```

<div class="pgContent"><p>

    Néanmoins, lors de l'appel d'une procédure à partir de
    <span class="application">PL/pgSQL</span>, vous devez écrire à la place une
    variable pour chaque paramètre en sortie ; la variable recevra le
    résultat de l'appel. Voir <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-STATEMENTS-CALLING-PROCEDURE" title="41.6.3. Appeler une procédure">Section 41.6.3</a> pour les détails.
   </p><p>
    Voici une autre façon de déclarer une fonction
    <span class="application">PL/pgSQL</span>, cette fois avec <code class="literal">RETURNS
     TABLE</code> :

    </p></div>

```sql
CREATE FUNCTION extended_sales(p_itemno int)
RETURNS TABLE(quantity int, total numeric) AS $$
BEGIN
    RETURN QUERY SELECT s.quantity, s.quantity * s.price FROM sales AS s
                 WHERE s.itemno = p_itemno;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>

    C'est exactement équivalent à déclarer un ou plusieurs paramètres
    <code class="literal">OUT</code> et à spécifier <code class="literal">RETURNS SETOF
     <em class="replaceable"><code>un_type</code></em></code>.
   </p><p>
    Lorsque le type de retour d'une fonction <span class="application">PL/pgSQL</span>
    est déclaré comme type polymorphe (see
    <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="36.2.5. Types et fonctions polymorphes">Section 36.2.5</a>), un
    paramètre spécial <code class="literal">$0</code> est créé.
    Son type de donnée est le type effectif de retour de la fonction, déduit d'après
    les types en entrée (voir la <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="36.2.5. Types et fonctions polymorphes">Section 36.2.5</a>).
    Ceci permet à la fonction d'accéder à son type de retour réel comme on le voit ici
    avec la <a class="xref" href="plpgsql-declarations.html#PLPGSQL-DECLARATION-TYPE" title="41.3.3. Copie de types">Section 41.3.3</a>.
    <code class="literal">$0</code> est initialisé à NULL et peut être modifié par la fonction,
    de sorte qu'il peut être utilisé pour contenir la variable de retour si besoin est,
    bien que cela ne soit pas requis. On peut aussi donner un alias à
    <code class="literal">$0</code>. Par exemple, cette fonction s'exécute comme un
    opérateur <code class="literal">+</code> pour n'importe quel type de données :
    </p></div>

```sql
CREATE FUNCTION ajoute_trois_valeurs(v1 anyelement, v2 anyelement, v3 anyelement)
RETURNS anyelement AS $$
DECLARE
    resultat ALIAS FOR $0;
BEGIN
    resultat := v1 + v2 + v3;
    RETURN resultat;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>
   </p><p>
    Le même effet peut être obtenu en déclarant un ou plusieurs paramètres
    polymorphes en sortie de types. Dans ce
    cas, le paramètre spécial <code class="literal">$0</code> n'est pas utilisé ;
    les paramètres en sortie servent ce même but. Par exemple :

    </p></div>

```sql
CREATE FUNCTION ajoute_trois_valeurs(v1 anyelement, v2 anyelement, v3 anyelement,
                                 OUT somme anyelement)
AS $$
BEGIN
    somme := v1 + v2 + v3;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>
   </p><p>
    En pratique, il pourrait être plus utile de déclarer une fonction
    polymorphique en utilisant la famille de types
    <code class="type">anycompatible</code>, pour que survienne la promotion automatique
    des arguments en entrée vers un type commune. Par exemple :

    </p></div>

```sql
CREATE FUNCTION ajoute_trois_valeurs(v1 anycompatible, v2 anycompatible, v3 anycompatible)
RETURNS anycompatible AS $$
BEGIN
    RETURN v1 + v2 + v3;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>

    Avec cet exemple, un appel tel que

    </p></div>

```sql
SELECT ajoute_trois_valeurs(1, 2, 4.7);
    
```

<div class="pgContent"><p>

    fonctionnera, promouvant automatiquement les arguments entiers en
    numériques. La fonction utilisant <code class="type">anyelement</code> nécessiterait
    que vous convertissiez manuellement les trois arguments sur le même type
    de données.
   </p></div>

### 41\.3\.2\. <code class="literal">ALIAS</code> { id="PLPGSQL-DECLARATION-ALIAS" }

<div class="pgContent"><pre class="synopsis">
<em class="replaceable"><code>nouveaunom</code></em> ALIAS FOR <em class="replaceable"><code>anciennom</code></em>;
   </pre><p>
    La syntaxe <code class="literal">ALIAS</code> est plus générale que la section
    précédente pourrait faire croire : vous pouvez déclarer un alias pour
    n'importe quelle variable et pas seulement des paramètres de fonction.
    L'utilisation principale de cette instruction est l'attribution d'un
    autre nom aux variables aux noms prédéterminés, telles que <code class="varname">NEW</code>
    ou <code class="varname">OLD</code> au sein d'une fonction trigger.
   </p><p>
    Exemples:
    </p></div>

```sql
DECLARE
  anterieur ALIAS FOR old;
  misajour ALIAS FOR new;
    
```

<div class="pgContent"><p>
   </p><p>
    <code class="literal">ALIAS</code> créant deux manières différentes de nommer
    le même objet, son utilisation à outrance peut prêter à confusion. Il vaut
    mieux ne l'utiliser uniquement pour se passer des noms prédéterminés.
   </p></div>

### 41\.3\.3\. Copie de types { id="PLPGSQL-DECLARATION-TYPE" }

<div class="pgContent"><pre class="synopsis"><em class="replaceable"><code>nom</code></em> <em class="replaceable"><code>table</code></em>.<em class="replaceable"><code>colonne</code></em>%TYPE
<em class="replaceable"><code>nom</code></em> <em class="replaceable"><code>variable</code></em>%TYPE

   </pre><p>
    <code class="literal">%TYPE</code> fournit le type de données d'une table column
    ou une variable <span class="application">PL/pgSQL</span> précédemment déclarée.
    Vous pouvez l'utiliser pour déclarer des variables qui
    contiendront des valeurs de base de données. Par exemple, disons que vous
    avez une colonne nommée <code class="literal">id_utilisateur</code> dans votre table
    <code class="literal">utilisateurs</code>. Pour déclarer une variable du même type de
    données que <code class="literal">utilisateurs.id_utilisateur</code>, vous pouvez
    écrire :
    </p><pre class="programlisting">id_utilisateur utilisateurs.id_utilisateur%TYPE;
    </pre><p>
   </p><p>
    Il est aussi possible d'écrire la décoration de tableau après
    <code class="literal">%TYPE</code>, de ce fait créant une variable qui détient
    un tableau du type référencé :
</p><pre class="programlisting">
user_ids users.user_id%TYPE[];
user_ids users.user_id%TYPE ARRAY[4];  -- équivalent à la ligne précédente
</pre><p>
    Tout comme la déclaration de colonnes de la table comme des tableaux,
    il n'importe pas si vous écrivez plusieurs paires de crochet ou des
    dimensions spécifiques de tableaux :
    <span class="productname">PostgreSQL</span> traite tous les tableaux d'un type
    d'élément donné comme le même type, quelque soit les dimensions.
    (Voir <a class="xref" href="arrays.html#ARRAYS-DECLARATION" title="8.15.1. Déclaration des types tableaux">Section 8.15.1</a>.)
   </p><p>
    En utilisant <code class="literal">%TYPE</code> vous n'avez pas besoin de connaître
    le type de données de la structure à laquelle vous faites référence et, plus
    important, si le type de données de l'objet référencé change dans le futur (par
    exemple : vous changez le type de <code class="literal">id_utilisateur</code> de
    <code class="type">integer</code> à <code class="type">real</code>), vous pouvez ne pas avoir besoin de
    changer votre définition de fonction.
   </p><p>
    <code class="literal">%TYPE</code> est particulièrement utile dans le cas de fonctions
    polymorphes puisque les types de données nécessaires aux variables internes
    peuvent changer d'un appel à l'autre. Des variables appropriées peuvent être
    créées en appliquant <code class="literal">%TYPE</code> aux arguments de la fonction ou à
    la variable fictive de résultat.
   </p></div>

### 41\.3\.4\. Types ligne { id="PLPGSQL-DECLARATION-ROWTYPES" }

<div class="pgContent"><pre class="synopsis"><em class="replaceable"><code>nom</code></em> <em class="replaceable"><code>nom_table</code></em><code class="literal">%ROWTYPE</code>;
<em class="replaceable"><code>nom</code></em> <em class="replaceable"><code>nom_type_composite</code></em>;
   </pre><p>
    Une variable de type composite est appelée variable <em class="firstterm">ligne</em> (ou
    variable <em class="firstterm">row-type</em>). Une telle variable peut contenir une ligne entière
    de résultat de requête <code class="command">SELECT</code> ou <code class="command">FOR</code>, du moment
    que l'ensemble de colonnes de la requête correspond au type déclaré de la variable.
    Les champs individuels de la valeur row sont accessibles en utilisant la notation
    pointée, par exemple <code class="literal">varligne.champ</code>.
   </p><p>
    Une variable ligne peut être déclarée de façon à avoir le même type que les lignes
    d'une table ou d'une vue existante, en utilisant la notation
    <em class="replaceable"><code>nom_table</code></em><code class="literal">%ROWTYPE</code>.
    Elle peut aussi être déclarée en donnant un nom de type composite. Chaque table
    ayant un type de données associé du même nom, il importe peu dans
    <span class="productname">PostgreSQL</span> que vous écriviez <code class="literal">%ROWTYPE</code> ou pas.
    Cependant, la forme utilisant <code class="literal">%ROWTYPE</code> est plus portable.
   </p><p>
    Comme avec <code class="literal">%TYPE</code>, <code class="literal">%ROWTYPE</code> peut être
    suivi par des décorations de tableau pour déclarer une variable qui détient un tableau du type composite référencé.
   </p><p>
    Les paramètres d'une fonction peuvent être des types composites
    (lignes complètes de tables). Dans ce cas, l'identifiant correspondant
    <code class="literal">$<em class="replaceable"><code>n</code></em></code> sera une variable ligne à partir de laquelle
    les champs peuvent être sélectionnés avec la notation pointée, par exemple <code class="literal">$1.id_utilisateur</code>.
   </p><p>
    Voici un exemple d'utilisation des types composites. <code class="structname">table1</code>
    et <code class="structname">table2</code> sont des tables ayant au moins les champs
    mentionnés :

    </p></div>

```sql
CREATE FUNCTION assemble_champs(t_ligne table1) RETURNS text AS $$
DECLARE
    t2_ligne table2%ROWTYPE;
BEGIN
    SELECT * INTO t2_ligne FROM table2 WHERE ... ;
    RETURN t_ligne.f1 || t2_ligne.f3 || t_ligne.f5 || t2_ligne.f7;
END;
$$ LANGUAGE plpgsql;

SELECT assemble_champs(t.*) FROM table1 t WHERE ... ;
    
```

<div class="pgContent"><p>
   </p></div>

### 41\.3\.5\. Types record { id="PLPGSQL-DECLARATION-RECORDS" }

<div class="pgContent"><p>
    </p><pre class="synopsis"><em class="replaceable"><code>nom</code></em> RECORD;
    </pre><p>
   </p><p>
    Les variables record sont similaires aux variables de type ligne mais n'ont
    pas de structure prédéfinie. Elles empruntent la structure effective de
    type ligne de la ligne à laquelle elles sont affectées durant une commande
    <code class="command">SELECT</code> ou <code class="command">FOR</code>. La sous-structure d'une
    variable record peut changer à chaque fois qu'on l'affecte. Une conséquence
    de cela est qu'elle n'a pas de sous-structure jusqu'à ce qu'elle ait été
    affectée, et toutes les tentatives pour accéder à un de ses champs
    entraînent une erreur d'exécution.
   </p><p>
    Notez que <code class="literal">RECORD</code> n'est pas un vrai type de données mais seulement un
    paramètre fictif (placeholder). Il faut aussi réaliser que lorsqu'une fonction
    <span class="application">PL/pgSQL</span> est déclarée renvoyer un type <code class="type">record</code>,
    il ne s'agit pas tout à fait du même concept qu'une variable record, même si
    une telle fonction peut aussi utiliser une variable record pour contenir son
    résultat. Dans les deux cas, la structure réelle de la ligne n'est pas connue quand
    la fonction est écrite mais, dans le cas d'une fonction renvoyant un type
    <code class="type">record</code>, la structure réelle est déterminée quand la requête appelante est
    analysée, alors qu'une variable record peut changer sa structure de ligne à la volée.
   </p></div>

### 41\.3\.6\. Collationnement des variables <span class="application">PL/pgSQL</span> { id="PLPGSQL-DECLARATION-COLLATION" }

<div class="pgContent"><a id="id-1.8.8.5.14.2" class="indexterm"></a><p>
    Quand une fonction <span class="application">PL/pgSQL</span> a un ou
    plusieurs paramètres dont le type de données est collationnable, un
    collationnement est identifié pour chaque appel de fonction
    dépendant des collationnements affectés aux arguments réels, comme
    décrit dans <a class="xref" href="collation.html" title="23.2. Support des collations">Section 23.2</a>. Si un collationnement est
    identifié avec succès (autrement dit, qu'il n'y a pas de conflit de
    collationnements implicites parmi les arguments), alors tous les
    paramètres collationnables sont traités comme ayant un
    collationnement implicite. Ceci affectera le comportement des
    opérations sensibles au collationnement dans la fonction. Par exemple,
    avec cette fonction

    </p></div>

```sql
CREATE FUNCTION plus_petit_que(a text, b text) RETURNS boolean AS $$
BEGIN
    RETURN a < b;
END;
$$ LANGUAGE plpgsql;

SELECT plus_petit_que(champ_text_1, champ_text_2) FROM table1;
SELECT plus_petit_que(champ_text_1, champ_text_2 COLLATE "C") FROM table1;
    
```

<div class="pgContent"><p>

    La première utilisation de <code class="function">less_than</code> utilisera
    le collationnement par défaut de <code class="structfield">champ_text_1</code>
    et de <code class="structfield">champ_text_2</code> pour la comparaison
    alors que la seconde utilisation prendra le collationnement
    <code class="literal">C</code>.
   </p><p>
    De plus, le collationnement identifié est aussi considéré comme le
    collationnement de toute variable locale de type collationnable. Du
    coup, cette procédure stockée ne fonctionnera pas différemment de
    celle-ci :

    </p></div>

```sql
CREATE FUNCTION plus_petit_que(a text, b text) RETURNS boolean AS $$
DECLARE
    local_a text := a;
    local_b text := b;
BEGIN
    RETURN local_a < local_b;
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>
   </p><p>
    S'il n'y a pas de paramètres pour les types de données collationnables
    ou qu'aucun collationnement commun ne peut être identifié pour eux,
    alors les paramètres et les variables locales utilisent le
    collationnement par défaut de leur type de données (qui est
    habituellement le collationnement par défaut de la base de données
    mais qui pourrait être différent pour les variables des types
    domaines).
   </p><p>
    Une variable locale d'un type de données collationnable peut avoir
    un collationnement différent qui lui est associé en incluant l'option
    <code class="literal">COLLATE</code> dans sa déclaration, par exemple

    </p></div>

```sql
DECLARE
    local_a text COLLATE "en_US";
    
```

<div class="pgContent"><p>

    Cette option surcharge le collationnement qui serait normalement
    donné à la variable d'après les règles ci-dessus.
   </p><p>
    De plus, les clauses <code class="literal">COLLATE</code> explicites peuvent
    être écrites à l'intérieur d'une fonction si forcer l'utilisation
    d'un collationnement particulier est souhaité pour une opération
    particulière. Par exemple,

    </p></div>

```sql
CREATE FUNCTION plus_petit_que_c(a text, b text) RETURNS boolean AS $$
BEGIN
    RETURN a < b COLLATE "C";
END;
$$ LANGUAGE plpgsql;
    
```

<div class="pgContent"><p>

    Ceci surcharge les collationnements associés avec les colonnes de la
    table, les paramètres ou la variable locales utilisées dans
    l'expression, comme cela arriverait dans une commande SQL simple.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-structure.html" title="41.2. Structure de PL/pgSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.2. Structure de PL/pgSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-declarations.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-expressions.html" title="41.4. Expressions">41.4. Expressions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/plpgsql-declarations.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
