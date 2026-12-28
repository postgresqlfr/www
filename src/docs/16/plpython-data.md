---
title: "46.2. Valeur des données avec PL/Python"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Valeur des données avec PL/Python</span><div class="supported-versions">Supported Versions: <a href="../18/plpython-data.html">18</a> / <a href="../17/plpython-data.html">17</a> / <strong>16</strong> / <a href="../15/plpython-data.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpython-funcs.html" title="46.1. Fonctions PL/Python"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 46.1. Fonctions PL/Python</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpython-data.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpython-sharing.html" title="46.3. Partage de données">46.3. Partage de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 46\.2\. Valeur des données avec PL/Python { id="PLPYTHON-DATA" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-TYPE-MAPPING">46.2.1. Type de données</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-NULL">46.2.2. Null, None</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-ARRAYS">46.2.3. Tableaux, Listes</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-COMPOSITE-TYPES">46.2.4. Types composites</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-SET-RETURNING-FUNCS">46.2.5. Fonctions renvoyant des ensembles</a></span></dt></dl></div><p>De manière générale, le but de PL/Python est de fournir une relation
   <span class="quote">« <span class="quote">naturelle</span> »</span> entre PostgreSQL et le monde Python. Ces règles
   relationelles sont décrites ci-dessous.
  </p></div>

### 46\.2\.1\. Type de données { id="PLPYTHON-DATA-TYPE-MAPPING" }

<div class="pgContent"><p>
    Quand une procédure stockée PL/python est appelée, les paramètres de la
    fonction sont convertis de leur type de données PostgreSQL vers un type
    correspondant en Python :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Le type PostgreSQL <code class="type">boolean</code> est converti vers le type Python
       <code class="type">bool</code>.
      </p></li><li class="listitem"><p>
       Les types PostgreSQL <code class="type">smallint</code>, <code class="type">int</code>,
       <code class="type">bigint</code> et <code class="type">oid</code> sont convertis vers le type
       Python <code class="type">int</code>.
      </p></li><li class="listitem"><p>
       Les types PostgreSQL <code class="type">real</code> et <code class="type">double</code> sont
       convertis vers le type Python <code class="type">float</code>.
      </p></li><li class="listitem"><p>
       Le type PostgreSQL <code class="type">numeric</code> est converti vers le type
       Python <code class="type">Decimal</code>. Ce type est importé à partir du paquet
       <code class="literal">cdecimal</code> s'il est disponible. Dans le cas contraire,
       <code class="literal">decimal.Decimal</code> est utilisé à partir de la bibliothèque
       standard. <code class="literal">cdecimal</code> est bien plus performant que
       <code class="literal">decimal</code>. Néanmoins, avec Python 3.3 et les versions ultérieures,
       <code class="literal">cdecimal</code> a été intégré dans la bibliothèque standard
       sous le nom de <code class="literal">decimal</code>, donc la différence n'est plus
       valide.
      </p></li><li class="listitem"><p>
       Le type PostgreSQL <code class="type">bytea</code> est converti vers le type Python
       <code class="type">bytes</code>.
      </p></li><li class="listitem"><p>
       Tous les autres types de données, incluant les types chaînes de
       caractères de PostgreSQL, sont convertis vers un type Python
       <code class="type">str</code> (en Unicode comme toutes les chaînes Python).
      </p></li><li class="listitem"><p>
       Pour les données non scalaires, voir ci-dessous.
      </p></li></ul></div><p>
   </p><p>
    Quand une fonction PL/python renvoie des données, la valeur de retour est
    convertie en type de données PostgreSQL comme suit:
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Quand le type de la valeur PostgreSQL renvoyée est <code class="type">boolean</code>,
       la valeur de retour sera évaluée en fonction des règles
       <span class="emphasis"><em>Python</em></span>. Ainsi, les 0 et les chaines vides sont
       fausses, mais la valeur <code class="literal">'f'</code> est vraie.
      </p></li><li class="listitem"><p>
       Quand le type de retour PostgreSQL est <code class="type">bytea</code>, la valeur de
       retour sera convertie vers le type Python <code class="type">bytes</code> en utilisant
       les fonctions internes de Python, et le résultat sera converti de nouveau
       en <code class="type">bytea</code>.
      </p></li><li class="listitem"><p>
       Pour tous les autres types de données renvoyées, la valeur de retour est
       convertie en une chaîne de caractère en utilisant la fonction Python interne
       <code class="literal">str</code>, et le résultat est passé à la fonction d'entrée du
       type de données PostgreSQL. (si la valeur Python est un flottant, il est
       converti en utilisant la fonction interne <code class="literal">repr</code> au lieu de
       <code class="literal">str</code>, pour éviter la perte de précision.)
      </p><p>
       Les chaînes sont automatiquement converties dans l'encodage du serveur
       PostgreSQL quand elles lui sont passées à PostgreSQL.
      </p></li><li class="listitem"><p>
       Pour les données non-scalaires, voir ci-dessous.
      </p></li></ul></div><p>

    Notez que les erreurs logiques entre le type de retour déclaré dans
    PostgreSQL et le type de l'objet Python renvoyé ne sont pas détectées. La
    valeur sera convertie dans tous les cas.
   </p></div>

### 46\.2\.2\. Null, None { id="PLPYTHON-DATA-NULL" }

<div class="pgContent"><p>
    Si une valeur SQL NULL<a id="id-1.8.11.10.4.2.1" class="indexterm"></a> est passée à une fonction,
    la valeur de l'argument apparaîtra comme <code class="symbol">None</code> au niveau de
    Python. Par exemple, la définition de la fonction <code class="function">pymax</code>
    indiquée dans <a class="xref" href="plpython-funcs.html" title="46.1. Fonctions PL/Python">Section 46.1</a> renverra la mauvaise réponse
    pour des entrées NULL. Nous pouvons jouer <code class="literal">STRICT</code> à la
    définition de la fonction pour faire en sorte que
    <span class="productname">PostgreSQL</span> fasse quelque-chose de plus
    raisonnable : si une valeur NULL est passée, la fonction ne sera pas
    appelée du tout mais renverra juste un résultat NULL automatiquement.
    Sinon, vous pouvez vérifier les entrées NULL dans le corps de la
    fonction :

    </p></div>

```sql
CREATE FUNCTION pymax (a integer, b integer)
  RETURNS integer
AS $$
  if (a is None) or (b is None):
    return None
  if a > b:
    return a
  return b
$$ LANGUAGE plpython3u;
    
```

<div class="pgContent"><p>

    Comme montré ci-dessus, pour renvoyer une valeur SQL NULL à partir d'une
    fonction PL/Python, renvoyez la valeur <code class="symbol">None</code>. Ceci peut
    se faire que la fonction soit stricte ou non.
   </p></div>

### 46\.2\.3\. Tableaux, Listes { id="PLPYTHON-ARRAYS" }

<div class="pgContent"><p>
    Les valeurs de type tableaux SQL sont passées via PL/Python comme des listes
    Python. Pour renvoyer une valeur de type tableau SQL par une fonction
    PL/Python, renvoyez une liste Python :

    </p></div>

```sql
CREATE FUNCTION return_arr()
  RETURNS int[]
AS $$
return [1, 2, 3, 4, 5]
$$ LANGUAGE plpython3u;

SELECT return_arr();
 return_arr
-------------
 {1,2,3,4,5}
(1 row)
    
```

<div class="pgContent"><p>

    Les tableaux multi-dimensionnels sont passés dans PL/Python en tant que
    listes Python imbriquées.  Un tableau à 2 dimensions est une liste de
    liste, par exemple.  Quand une fonction PL/Python renvoie un tableau SQL
    multi-dimensionnel, les listes internes doivent avoir la même taille à
    chaque niveau.  Par exemple :

    </p></div>

```sql
CREATE FUNCTION test_type_conversion_array_int4(x int4[]) RETURNS int4[] AS $$
plpy.info(x, type(x))
return x
$$ LANGUAGE plpython3u;

SELECT * FROM test_type_conversion_array_int4(ARRAY[[1,2,3],[4,5,6]]);
INFO:  ([[1, 2, 3], [4, 5, 6]], <type 'list'>)
 test_type_conversion_array_int4
---------------------------------
 {{1,2,3},{4,5,6}}
(1 row)
    
```

<div class="pgContent"><p>

    Les autres séquences Python, comme les tuples, sont également acceptées
    pour compatibilité descendante avec les versions 9.6 et inférieures de
    PostgreSQL, quand les tableaux multi-dimensionnels n'étaient pas supportés.
    Cependant, ils sont toujours traités comme des tableaux à une dimension,
    car ils sont ambigus avec les types composites.  Pour la même raison, quand
    un type composite est utilisé dans un tableau multi-dimensionnel, il doit
    être représenté par un tuple, plutôt que par une liste.
   </p><p>
    Notez que, avec Python, les chaînes sont des séquences, ce qui peut avoir
    des effets indésirables qui peuvent être familiers aux codeurs Python :

    </p></div>

```sql
CREATE FUNCTION return_str_arr()
  RETURNS varchar[]
AS $$
return "hello"
$$ LANGUAGE plpython3u;

SELECT return_str_arr();
 return_str_arr
----------------
 {h,e,l,l,o}
(1 row)
    
```

<div class="pgContent"><p>
   </p></div>

### 46\.2\.4\. Types composites { id="PLPYTHON-DATA-COMPOSITE-TYPES" }

<div class="pgContent"><p>
    Les arguments de type composite sont passés à la fonction via une
    correspondance Python. Les noms d'élément de la correspondance sont les noms
    d'attribut du type composite. Si un attribut a une valeur NULL dans la ligne
    traitée; il a la valeur NULL dans sa correspondance. Voici un exemple :

    </p></div>

```sql
CREATE TABLE employe (
  nom text,
  salaire integer,
  age integer
);

CREATE FUNCTION trop_paye (e employe)
  RETURNS boolean
AS $$
  if e["salaire"] > 200000:
    return True
  if (e["age"] < 30) and (e["salaire"] > 100000):
    return True
  return False
$$ LANGUAGE plpython3u;
    
```

<div class="pgContent"><p>
   </p><p>
    Il existe plusieurs façons de renvoyer une ligne ou des types composites à
    partir d'une fonction Python. Les exemples suivants supposent que nous
    avons :

    </p></div>

```sql
CREATE TABLE valeur_nommee (
  nom   text,
  valeur  integer
);
    
```

<div class="pgContent"><p>
    ou
    </p></div>

```sql
CREATE TYPE valeur_nommee AS (
  nom   text,
  valeur  integer
);
    
```

<div class="pgContent"><p>

    Une valeur composite peut être renvoyée comme :
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Un type séquence (ligne ou liste), mais pas
       un ensemble parce que ce n'est pas indexable</span></dt><dd><p>
        Les objets séquences renvoyés doivent avoir le même nombre d'éléments que
        le type composite a de champs. L'élément d'index 0 est affecté au
        premier champ du type composite, 1 au second et ainsi de suite. Par
        exemple :

        </p><pre class="programlisting">CREATE FUNCTION cree_paire (nom text, valeur integer)
  RETURNS valeur_nommee
AS $$
  return ( nom, valeur )
  # ou autrement, en tant que liste : return [ nom, valeur ]
$$ LANGUAGE plpython3u;
        </pre><p>

        Pour renvoyer NULL dans une colonne, insérez <code class="symbol">None</code> à la
        position correspondante.
       </p><p>
        Quand un tableau de types composites est retourné, il ne peut pas être
        retourné comme une liste, car il est ambigu de savoir si la liste
        Python représente un type composite ou une autre dimension de tableau.
       </p></dd><dt><span class="term">Correspondance (dictionnaire)</span></dt><dd><p>
        La valeur de chaque colonne du type résultat est récupérée à partir de la
        correspondance avec le nom de colonne comme clé. Exemple :

        </p><pre class="programlisting">CREATE FUNCTION cree_paire (nom text, valeur integer)
  RETURNS valeur_nommee
AS $$
  return { "nom": nom, "valeur": valeur }
$$ LANGUAGE plpython3u;
        </pre><p>

        Des paires clés/valeurs supplémentaires du dictionnaire sont ignorées.
        Les clés manquantes sont traitées comme des erreurs.
        Pour renvoyer NULL comme une colonne, insérez <code class="symbol">None</code>
        avec le nom de la colonne correspondante comme clé.
       </p></dd><dt><span class="term">Objet (tout objet fournissant la méthode <code class="literal">__getattr__</code>)</span></dt><dd><p>
        Ceci fonctionne de la même façon qu'une correspondance.
        Exemple :

        </p><pre class="programlisting">CREATE FUNCTION cree_paire (nom text, valeur integer)
  RETURNS valeur_nommee
AS $$
  class valeur_nommee:
    def __init__ (self, n, v):
      self.nom = n
      self.valeur = v
  return valeur_nommee(nom, valeur)

  # ou simplement
  class nv: pass
  nv.nom = nom
  nv.valeur = valeur
  return nv
$$ LANGUAGE plpython3u;
        </pre><p>
       </p></dd></dl></div><p>
   </p><p>
    Les fonctions ayant des paramètres <code class="literal">OUT</code> sont
    aussi supportées. Par exemple :
    </p></div>

```sql
CREATE FUNCTION multiout_simple(OUT i integer, OUT j integer) AS $$
return (1, 2)
$$ LANGUAGE plpython3u;

SELECT * FROM multiout_simple();
    
```

<div class="pgContent"><p>
   </p><p>
    Les paramètres en sortie de procédures sont renvoyés de la même façon. Par
    exemple :
    </p></div>

```sql
CREATE PROCEDURE python_triple(INOUT a integer, INOUT b integer) AS $$
return (a * 3, b * 3)
$$ LANGUAGE plpython3u;

CALL python_triple(5, 10);
    
```

<div class="pgContent"><p>
   </p></div>

### 46\.2\.5\. Fonctions renvoyant des ensembles { id="PLPYTHON-DATA-SET-RETURNING-FUNCS" }

<div class="pgContent"><p>
    Une fonction <span class="application">PL/Python</span> peut aussi renvoyer des
    ensembles scalaires ou des types composites. Il existe plusieurs façon de
    faire ceci parce que l'objet renvoyé est transformé en interne en itérateur.
    Les exemples suivants supposent que nous avons le type composite :

    </p></div>

```sql
CREATE TYPE greeting AS (
  how text,
  who text
);
    
```

<div class="pgContent"><p>

    Un résultat ensemble peut être renvoyé à partir de :
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Un type séquence (ligne, liste, ensemble)</span></dt><dd><p>
        </p><pre class="programlisting">CREATE FUNCTION greet (how text)
  RETURNS SETOF greeting
AS $$
  # renvoie la ligne contenant les listes en tant que types composites
  # toutes les autres combinaisons fonctionnent aussi
  return ( [ how, "World" ], [ how, "PostgreSQL" ], [ how, "PL/Python" ] )
$$ LANGUAGE plpython3u;
        </pre><p>
       </p></dd><dt><span class="term">L'itérateur (tout objet fournissant les méthodes <code class="symbol">__iter__</code>
       et <code class="symbol">__next__</code>)</span></dt><dd><p>
        </p><pre class="programlisting">CREATE FUNCTION greet (how text)
  RETURNS SETOF greeting
AS $$
  class producer:
    def __init__ (self, how, who):
      self.how = how
      self.who = who
      self.ndx = -1

    def __iter__ (self):
      return self

    def __next__ (self):
      self.ndx += 1
      if self.ndx == len(self.who):
        raise StopIteration
      return ( self.how, self.who[self.ndx] )

  return producer(how, [ "World", "PostgreSQL", "PL/Python" ])
$$ LANGUAGE plpython3u;
        </pre><p>
       </p></dd><dt><span class="term">Le générateur (<code class="literal">yield</code>)</span></dt><dd><p>
        </p><pre class="programlisting">CREATE FUNCTION greet (how text)
  RETURNS SETOF greeting
AS $$
  for who in [ "World", "PostgreSQL", "PL/Python" ]:
    yield ( how, who )
$$ LANGUAGE plpython3u;
        </pre><p>
       </p></dd></dl></div><p>
   </p><p>
    Les fonctions renvoyant des ensembles et ayant des paramètres
    <code class="literal">OUT</code>  (en utilisant <code class="literal">RETURNS SETOF
     record</code>) sont aussi supportées. Par exemple :
    </p></div>

```sql
CREATE FUNCTION multiout_simple_setof(n integer, OUT integer, OUT integer) RETURNS SETOF record AS $$
return [(1, 2)] * n
$$ LANGUAGE plpython3u;

SELECT * FROM multiout_simple_setof(3);
    
```

<div class="pgContent"><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpython-funcs.html" title="46.1. Fonctions PL/Python"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 46.1. Fonctions PL/Python</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpython-data.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpython-sharing.html" title="46.3. Partage de données">46.3. Partage de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/plpython-data.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpython.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
