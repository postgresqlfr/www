---
title: "36.1. Le Concept"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Le Concept</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-concept.html">18</a> / <a href="../17/ecpg-concept.html">17</a> / <a href="../16/ecpg-concept.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-connect.html" title="36.2. Gérer les Connexions à la Base de Données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 36. <span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.2. Gérer les Connexions à la Base de Données</td></tr></table></div></div>

## 36\.1\. Le Concept { id="ECPG-CONCEPT" }

<div class="pgContent"><p>
   Un programme SQL embarqué est composé de code écrit dans un langage de
   programmation ordinaire, dans notre cas le C, mélangé avec des commandes SQL
   dans des sections spécialement balisées. Pour compiler le programme,
   le code source (<code class="filename">*.pgc</code>) passe d'abord dans un préprocesseur
   pour SQL embarqué, qui le convertit en un programme C ordinaire (<code class="filename">*.c</code>),
   afin qu'il puisse ensuite être traité par un compilateur C. (Pour les détails sur la compilation
   et l'édition de lien dynamique voyez <a class="xref" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué">Section 36.10</a>).
   Les applications ECPG converties appellent les fonctions de la librairie libpq au travers
   de la librairie SQL embarquée (ecpgli), et communique avec le serveur PostgreSQL au travers du
   protocole client-serveur normal.
  </p><p>
   Le <acronym class="acronym">SQL</acronym> embarqué a des avantages par rapport aux
   autres méthodes de manipulation du <acronym class="acronym">SQL</acronym> dans le code
   C. Premièrement, il s'occupe du laborieux passage d'information de et vers
   les variables de votre programme <acronym class="acronym">C</acronym>. Deuxièmement, le
   code SQL du programme est vérifié à la compilation au niveau syntaxique.
   Troisièmement, le <acronym class="acronym">SQL</acronym> embarqué en C est supporté par beaucoup
   d'autres bases de données <acronym class="acronym">SQL</acronym>. L'implémentation
   <span class="productname">PostgreSQL</span> est conçue pour correspondre à ce standard
   autant que possible, et il est habituellement possible de porter du
   <acronym class="acronym">SQL</acronym> embarqué d'autres bases SQL vers <span class="productname">PostgreSQL</span> assez simplement.
  </p><p>
   Comme déjà expliqué précédemment, les programmes écrits pour du
   <acronym class="acronym">SQL</acronym> embarqué sont des programmes C normaux, avec du
   code spécifique inséré pour exécuter des opérations liées à la base de
   données. Ce code spécial est toujours de la forme :
   </p><pre class="programlisting">
EXEC SQL ...;
   </pre><p>
   Ces ordres prennent, syntaxiquement, la place d'un ordre SQL.
   En fonction de l'ordre lui-même, ils peuvent apparaître au niveau
   global ou à l'intérieur d'une fonction.
  </p><p>
   Les ordres <acronym class="acronym">SQL</acronym> embarqués suivent les règles habituelles
   de sensibilité à la casse du code <acronym class="acronym">SQL</acronym>, et pas celles du
   langage C. De plus, elles permettent des commentaires imbriqués comme dans
   le standard SQL. Néanmoins, la partie C du programme suit le standard C de
   ne pas accepter des commentaires imbriqués. Les ordres
   <acronym class="acronym">SQL</acronym> embarqués utilisent des règles SQL, et non pas des
   règles en C, pour analyser les chaînes placées entre guillemets et les
   identifiants.(Voir respectivement <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS" title="4.1.2.1. Constantes de chaînes">Section 4.1.2.1</a> et
   <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a>. Notez que ECPG assume que
   <code class="varname">standard_conforming_strings</code> vaut
   <code class="literal">on</code>.) Bien sûr, la partie de C du programme suit les
   règles C de mise entre guillemets.
  </p><p>
   Les sections suivantes expliquent tous les ordres SQL embarqués.
  </p></div>
