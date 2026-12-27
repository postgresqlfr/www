---
title: "8.7. Types énumération"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types énumération</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-enum.html">18</a> / <strong>17</strong> / <a href="../16/datatype-enum.html">16</a> / <a href="../15/datatype-enum.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-boolean.html" title="8.6. Type booléen">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-geometric.html" title="8.8. Types géométriques">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.6. Type booléen </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.8. Types géométriques</td></tr></table></div></div>

## 8\.7\. Types énumération { id="DATATYPE-ENUM" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-enum.html#DATATYPE-ENUM-DECLARATION">8.7.1. Déclaration de types énumérés</a></span></dt><dt><span class="sect2"><a href="datatype-enum.html#DATATYPE-ENUM-ORDERING">8.7.2. Tri</a></span></dt><dt><span class="sect2"><a href="datatype-enum.html#DATATYPE-ENUM-TYPE-SAFETY">8.7.3. Sûreté du type</a></span></dt><dt><span class="sect2"><a href="datatype-enum.html#DATATYPE-ENUM-IMPLEMENTATION-DETAILS">8.7.4. Détails d'implémentation</a></span></dt></dl></div><a id="id-1.5.7.15.2" class="indexterm"></a><a id="id-1.5.7.15.3" class="indexterm"></a><p>
    Les types énumérés (enum) sont des types de données qui comprennent un
    ensemble statique, prédéfini de valeurs dans un ordre spécifique. Ils sont
    équivalents aux types <code class="type">enum</code> dans de nombreux langages de
    programmation. Les jours de la semaine ou un ensemble de valeurs de statut
    pour un type de données sont de bons exemples de type enum.
   </p></div>

### 8\.7\.1\. Déclaration de types énumérés { id="DATATYPE-ENUM-DECLARATION" }

<div class="pgContent"><p>
     Les types enum sont créés en utilisant la commande <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>.
     Par exemple :

</p><pre class="programlisting">
CREATE TYPE mood AS ENUM ('sad', 'ok', 'happy');
    </pre><p>

    Une fois créé, le type enum peut être utilisé dans des définitions de
    table et de fonction, comme tous les autres types :

    </p><pre class="programlisting">
CREATE TYPE humeur AS ENUM ('triste', 'ok', 'heureux');
CREATE TABLE personne (
    nom text,
    humeur_actuelle humeur
);
INSERT INTO personne VALUES ('Moe', 'heureux');
SELECT * FROM personne WHERE humeur_actuelle = 'heureux';
 name | humeur_actuelle
------+-----------------
 Moe  | heureux
(1 row)
    </pre><p>
   </p></div>

### 8\.7\.2\. Tri { id="DATATYPE-ENUM-ORDERING" }

<div class="pgContent"><p>
    L'ordre des valeurs dans un type enum correspond à l'ordre dans lequel
    les valeurs sont créées lors de la déclaration du type. Tous les
    opérateurs de comparaison et les fonctions d'agrégats relatives peuvent
    être utilisés avec des types enum. Par exemple :

    </p><pre class="programlisting">
INSERT INTO personne VALUES ('Larry', 'triste');
INSERT INTO personne VALUES ('Curly', 'ok');
SELECT * FROM personne WHERE humeur_actuelle &gt; 'triste';
 nom   | humeur_actuelle
-------+-----------------
 Moe   | heureux
 Curly | ok
(2 rows)

SELECT * FROM personne WHERE humeur_actuelle &gt; 'triste' ORDER BY humeur_actuelle;
 nom   | humeur_actuelle
-------+--------------
 Curly | ok
 Moe   | heureux
(2 rows)

SELECT nom
FROM personne
WHERE humeur_actuelle = (SELECT MIN(humeur_actuelle) FROM personne);
 nom
-------
 Larry
(1 row)
    </pre><p>
   </p></div>

### 8\.7\.3\. Sûreté du type { id="DATATYPE-ENUM-TYPE-SAFETY" }

<div class="pgContent"><p>
    Chaque type de données énuméré est séparé et ne peut pas être comparé
    aux autres types énumérés. Par exemple :

    </p><pre class="programlisting">
CREATE TYPE niveau_de_joie AS ENUM ('heureux', 'très heureux', 'ecstatique');
CREATE TABLE vacances (
    nombre_de_semaines integer,
    niveau_de_joie niveau_de_joie
);
INSERT INTO vacances(nombre_de_semaines,niveau_de_joie) VALUES (4, 'heureux');
INSERT INTO vacances(nombre_de_semaines,niveau_de_joie) VALUES (6, 'très heureux');
INSERT INTO vacances(nombre_de_semaines,niveau_de_joie) VALUES (8, 'ecstatique');
INSERT INTO vacances(nombre_de_semaines,niveau_de_joie) VALUES (2, 'triste');
ERROR:  invalid input value for enum niveau_de_joie: "triste"
SELECT personne.nom, vacances.nombre_de_semaines FROM personne, vacances
  WHERE personne.humeur_actuelle = vacances.niveau_de_joie;
ERROR:  operator does not exist: humeur = niveau_de_joie
    </pre><p>
   </p><p>
    Si vous avez vraiment besoin de ce type de conversion, vous pouvez soit
    écrire un opérateur personnalisé soit ajouter des conversions explicites
    dans votre requête :

    </p><pre class="programlisting">
SELECT personne.nom, vacances.nombre_de_semaines FROM personne, vacances
  WHERE personne.humeur_actuelle::text = vacances.niveau_de_joie::text;
 nom  | nombre_de_semaines
------+--------------------
 Moe  |         4
(1 row)

    </pre><p>
   </p></div>

### 8\.7\.4\. Détails d'implémentation { id="DATATYPE-ENUM-IMPLEMENTATION-DETAILS" }

<div class="pgContent"><p>
    Les labels enum sont sensibles à la casse, donc <code class="type">'heureux'</code>
    n'est pas identique à <code class="type">'HEUREUX'</code>. Les espaces blancs dans les
    labels sont aussi pris en compte.
   </p><p>
    Bien que les types enum aient principalement pour but d'être des ensembles
    statiques de valeurs, il est possible d'ajouter de nouvelles valeurs à un
    type enum existant et de renommer les valeurs existantes (voir <a class="xref" href="sql-altertype.html" title="ALTER TYPE"><span class="refentrytitle">ALTER TYPE</span></a>). Les valeurs existantes ne peuvent pas être
    supprimées d'un type enum, pas plus qu'il n'est possible de modifier
    l'ordre de tri de ces valeurs, si ce n'est en supprimant puis en re-
    créant le type enum.
   </p><p>
    Une valeur enum occupe quatre octets sur disque. La longueur du label texte
    d'une valeur enum est limité au paramètre <code class="symbol">NAMEDATALEN</code>
    codé en dur dans <span class="productname">PostgreSQL</span> ; dans les
    constructions standard, cela signifie un maximum de 63 octets.
   </p><p>
    Les traductions des valeurs enum internes vers des labels texte sont
    gardées dans le catalogue système <a class="link" href="catalog-pg-enum.html" title="51.20. pg_enum">
     <code class="structname">pg_enum</code></a>. Interroger ce catalogue directement
    peut s'avérer utile.
   </p></div>
