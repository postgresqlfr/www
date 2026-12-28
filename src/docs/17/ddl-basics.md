---
title: "5.1. Notions fondamentales sur les tables"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Notions fondamentales sur les tables</span><div class="supported-versions">Supported Versions: <a href="../18/ddl-basics.html">18</a> / <strong>17</strong> / <a href="../16/ddl-basics.html">16</a> / <a href="../15/ddl-basics.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 5. Définition des données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ddl-basics.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-default.html" title="5.2. Valeurs par défaut">5.2. Valeurs par défaut <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.1\. Notions fondamentales sur les tables { id="DDL-BASICS" }

<div class="pgContent"><a id="id-1.5.4.3.2" class="indexterm"></a><a id="id-1.5.4.3.3" class="indexterm"></a><a id="id-1.5.4.3.4" class="indexterm"></a><p>
   Une table dans une base relationnelle ressemble beaucoup à un tableau sur
   papier : elle est constituée de lignes et de colonnes. Le nombre et
   l'ordre des colonnes sont fixes et chaque colonne a un nom. Le nombre de
   lignes est variable  --  il représente le nombre de données stockées à
   un instant donné. Le SQL n'apporte aucune garantit sur l'ordre des lignes
   dans une table. Quand une table est lue, les lignes apparaissent dans un
   ordre non spécifié, sauf si un tri est demandé explicitement. Tout cela
   est expliqué dans le <a class="xref" href="queries.html" title="Chapitre 7. Requêtes">Chapitre 7</a>. De plus, le SQL n'attribue
   pas d'identifiant unique aux lignes. Il est donc possible d'avoir
   plusieurs lignes identiques au sein d'une table. C'est une conséquence du
   modèle mathématique sur lequel repose le SQL, même si cela n'est
   habituellement pas souhaitable. Il est expliqué plus bas dans ce chapitre
   comment traiter ce problème.
  </p><p>
   Chaque colonne a un type de données. Ce type limite l'ensemble de valeurs
   qu'il est possible d'attribuer à une colonne. Il attribue également une
   sémantique aux données stockées dans la colonne pour permettre les calculs
   sur celles-ci. Par exemple, une colonne déclarée dans un type numérique
   n'accepte pas les chaînes textuelles ; les données stockées dans une
   telle colonne peuvent être utilisées dans des calculs mathématiques. Par
   opposition, une colonne déclarée de type chaîne de caractères accepte
   pratiquement n'importe quel type de données, mais ne se prête pas aux
   calculs mathématiques. D'autres types d'opérations, telle la concaténation
   de chaînes, sont cependant disponibles.
  </p><p>
   <span class="productname">PostgreSQL</span> inclut un ensemble important de types
   de données intégrés pour s'adapter à diverses applications. Les
   utilisateurs peuvent aussi définir leurs propres types de données.
  </p><p>
   La plupart des types de données intégrés ont des noms et des sémantiques
   évidents. C'est pourquoi leur explication détaillée est reportée au <a class="xref" href="datatype.html" title="Chapitre 8. Types de données">Chapitre 8</a>.
  </p><p>
   Parmi les types les plus utilisés, on trouve <code class="type">integer</code> pour les
   entiers, <code class="type">numeric</code> pour les éventuelles fractions,
   <code class="type">text</code> pour les chaînes de caractères, <code class="type">date</code> pour
   les dates, <code class="type">time</code> pour les heures et <code class="type">timestamp</code>
   pour les valeurs qui contiennent à la fois une date et une heure.
  </p><a id="id-1.5.4.3.10" class="indexterm"></a><p>
   Pour créer une table, on utilise la commande nommée <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>. Dans cette commande, il est nécessaire
   d'indiquer, au minimum, le nom de la table, les noms des colonnes et le
   type de données de chacune d'elles. Par exemple :

   </p></div>

```sql
CREATE TABLE ma_premiere_table (
    premiere_colonne text,
    deuxieme_colonne integer
);
```

<div class="pgContent"><p>

   Cela crée une table nommée <code class="literal">ma_premiere_table</code> avec deux
   colonnes. La première colonne, nommée <code class="literal">premiere_colonne</code>,
   est de type <code class="type">text</code> ; la seconde colonne, nommée
   <code class="literal">deuxieme_colonne</code>, est de type <code class="type">integer</code>. Les
   noms des tables et des colonnes se conforment à la syntaxe des
   identifiants expliquée dans la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a>.
   Les noms des types sont souvent aussi des identifiants, mais il existe des
   exceptions. Le séparateur de la liste des colonnes est la virgule. La
   liste doit être entre parenthèses.
  </p><p>
   L'exemple qui précède est à l'évidence extrêmement simpliste. On donne
   habituellement aux tables et aux colonnes des noms qui indiquent les
   données stockées. L'exemple ci-dessous est un peu plus réaliste :

   </p></div>

```sql
CREATE TABLE produits (
    no_produit integer,
    nom text,
    prix numeric
);
```

<div class="pgContent"><p>

   (Le type <code class="type">numeric</code> peut stocker des fractions telles que les
   montants.)
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Quand de nombreuses tables liées sont créées, il est préférable de définir
    un motif cohérent pour le nommage des tables et des colonnes. On a ainsi
    la possibilité d'utiliser le pluriel ou le singulier des noms, chacune
    ayant ses fidèles et ses détracteurs.
   </p></div><p>
   Le nombre de colonnes d'une table est limité. En fonction du type de
   données des colonnes, il oscille entre 250 et 1600. Définir une table avec
   un nombre de colonnes proche de cette limite est, cependant, très
   inhabituel et doit conduire à se poser des questions quant à la conception
   du modèle.
  </p><a id="id-1.5.4.3.15" class="indexterm"></a><p>
   Lorsqu'une table n'est plus utile, elle peut être supprimée à l'aide de la
   commande <a class="xref" href="sql-droptable.html" title="DROP TABLE"><span class="refentrytitle">DROP TABLE</span></a>. Par exemple :

   </p></div>

```sql
DROP TABLE ma_premiere_table;
DROP TABLE produits;
```

<div class="pgContent"><p>

   Tenter de supprimer une table qui n'existe pas lève une erreur. Il est
   néanmoins habituel, dans les fichiers de scripts SQL, d'essayer de
   supprimer chaque table avant de la créer. Les messages d'erreur sont alors
   ignorés afin que le script fonctionne, que la table existe ou non.
   (La variante <code class="literal">DROP TABLE IF EXISTS</code> peut aussi être
   utilisée pour éviter les messages d'erreur, mais elle ne fait pas partie
   du standard SQL.)
  </p><p>
   Pour la procédure de modification d'une table qui existe déjà, voir la
   <a class="xref" href="ddl-alter.html" title="5.7. Modification des tables">Section 5.7</a> plus loin dans ce chapitre.
  </p><p>
   Les outils précédemment décrits permettent de créer des tables
   fonctionnelles. Le reste de ce chapitre est consacré à l'ajout de
   fonctionnalités à la définition de tables pour garantir l'intégrité des
   données, la sécurité ou l'ergonomie. Le lecteur impatient d'insérer des
   données dans ses tables peut sauter au <a class="xref" href="dml.html" title="Chapitre 6. Manipulation de données">Chapitre 6</a> et lire le
   reste de ce chapitre plus tard.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 5. Définition des données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ddl-basics.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-default.html" title="5.2. Valeurs par défaut">5.2. Valeurs par défaut <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ddl-basics.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
