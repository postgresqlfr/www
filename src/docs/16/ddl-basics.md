<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>5.1. Notions fondamentales sur les tables</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ddl.html" title="Chapitre 5. Définition des données" /><link rel="next" href="ddl-default.html" title="5.2. Valeurs par défaut" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Notions fondamentales sur les tables</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl.html" title="Chapitre 5. Définition des données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-default.html" title="5.2. Valeurs par défaut">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 5. Définition des données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.2. Valeurs par défaut</td></tr></table></div><div class="sect1" id="DDL-BASICS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">5.1. Notions fondamentales sur les tables <a href="#DDL-BASICS" class="id_link">#</a></h2></div></div></div><a id="id-1.5.4.3.2" class="indexterm"></a><a id="id-1.5.4.3.3" class="indexterm"></a><a id="id-1.5.4.3.4" class="indexterm"></a><p>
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

   </p><pre class="programlisting">CREATE TABLE ma_premiere_table (
    premiere_colonne text,
    deuxieme_colonne integer
);</pre><p>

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

   </p><pre class="programlisting">CREATE TABLE produits (
    no_produit integer,
    nom text,
    prix numeric
);</pre><p>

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

   </p><pre class="programlisting">DROP TABLE ma_premiere_table;
DROP TABLE produits;</pre><p>

   Tenter de supprimer une table qui n'existe pas lève une erreur. Il est
   néanmoins habituel, dans les fichiers de scripts SQL, d'essayer de
   supprimer chaque table avant de la créer. Les messages d'erreur sont alors
   ignorés afin que le script fonctionne, que la table existe ou non.
   (La variante <code class="literal">DROP TABLE IF EXISTS</code> peut aussi être
   utilisée pour éviter les messages d'erreur, mais elle ne fait pas partie
   du standard SQL.)
  </p><p>
   Pour la procédure de modification d'une table qui existe déjà, voir la
   <a class="xref" href="ddl-alter.html" title="5.6. Modification des tables">Section 5.6</a> plus loin dans ce chapitre.
  </p><p>
   Les outils précédemment décrits permettent de créer des tables
   fonctionnelles. Le reste de ce chapitre est consacré à l'ajout de
   fonctionnalités à la définition de tables pour garantir l'intégrité des
   données, la sécurité ou l'ergonomie. Le lecteur impatient d'insérer des
   données dans ses tables peut sauter au <a class="xref" href="dml.html" title="Chapitre 6. Manipulation de données">Chapitre 6</a> et lire le
   reste de ce chapitre plus tard.
  </p></div></div></body></html>