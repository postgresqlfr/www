---
title: "CREATE TRANSFORM"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TRANSFORM</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createtransform.html">18</a> / <a href="../17/sql-createtransform.html">17</a> / <a href="../16/sql-createtransform.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtstemplate.html" title="CREATE TEXT SEARCH TEMPLATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtrigger.html" title="CREATE TRIGGER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TEXT SEARCH TEMPLATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TRIGGER</td></tr></table></div><a id="SQL-CREATETRANSFORM"></a><div class="titlepage"></div><a id="id-1.9.3.92.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE TRANSFORM</span>

<div class="pgContent"><p>CREATE TRANSFORM — définir une nouvelle transformation</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE [ OR REPLACE ] TRANSFORM FOR <em class="replaceable"><code>nom_type</code></em> LANGUAGE <em class="replaceable"><code>nom_lang</code></em> (
    FROM SQL WITH FUNCTION <em class="replaceable"><code>nom_fonction_from_sql_</code></em> [ (<em class="replaceable"><code>type_argument</code></em> [, ...]) ],
    TO SQL WITH FUNCTION <em class="replaceable"><code>nom_fonction_to_sql_</code></em> [ (<em class="replaceable"><code>type_argument</code></em> [, ...]) ]
);
  </pre></div>

## Description { id="SQL-CREATETRANSFORM-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE TRANSFORM</code> définit une nouvelle transformation.
   <code class="command">CREATE OR REPLACE TRANSFORM</code> va soit créer une
   nouvelle transformation, soit en remplacer une déjà existante.
  </p><p>
   Une transformation définit comment adapter un type de données à un
   langage procédural.
   Par exemple, pour une fonction en PL/Python écrite avec le type
   <code class="type">hstore</code>, PL/Python n'a pas les informations permettant
   de déterminer comment il doit présenter ces valeurs dans un
   environnement Python.
   Par défaut, les implémentations d'un langage vont utiliser la
   représentation typée text, mais c'est loin d'être optimal lorsque la
   représentation devrait être typée en tableau associatif ou liste.
  </p><p>
   Une transformation spécifie 2 fonctions :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Une fonction <span class="quote">« <span class="quote">from SQL</span> »</span> qui convertit le type depuis
      l'environnement SQL vers le langage.
      Cette fonction sera appelée pour un argument d'une fonction écrite
      dans ce langage.
     </p></li><li class="listitem"><p>
      Une fonction <span class="quote">« <span class="quote">to SQL</span> »</span> qui convertit le type depuis
      le langage vers l'environnement SQL.
      Cette fonction sera appelée sur la valeur retournée par une
      fonction écrite dans ce langage.
     </p></li></ul></div><p>
   Il n'est pas nécessaire de définir l'ensemble de ces fonctions. Si
   l'une d'entre elle n'est pas spécifiée et au besoin le comportement
   par défaut du langage sera appliqué.
   (Pour éviter qu'une transformation soit effectuée dans un sens,
   vous pouvez aussi écrire une fonction de transformation qui renvoie
   systématiquement une erreur.)
  </p><p>
   Pour pouvoir créer une transformation, vous devez être le
   propriétaire du type et avoir le droit <code class="literal">USAGE</code>
   sur le type et le droit <code class="literal">USAGE</code> sur le
   langage, ainsi qu'être le propriétaire et avoir le droit
   <code class="literal">EXECUTE</code> sur les fonctions from-SQL et to-SQL
   si spécifié.
  </p></div>

## Paramètres { id="id-1.9.3.92.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_type</code></em></span></dt><dd><p>
      Le nom du type de données de la transformation.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_lang</code></em></span></dt><dd><p>
      Le nom du langage de la transformation.
     </p></dd><dt><span class="term"><code class="literal"><em class="replaceable"><code>nom_fonction_from_sql</code></em>[(<em class="replaceable"><code>type_argument</code></em> [, ...])]</code></span></dt><dd><p>
      Nom de la fonction qui va convertir le type depuis
      l'environnement SQL vers le langage. Il doit prendre un argument
      type <code class="type">internal</code> et renvoyer un type <code class="type">internal
      </code>.
      L'argument présent sera du type de la transformation, et la
      fonction devrait être codée en tant que tel.
      (Mais il n'est pas autorisé de déclarer une fonction de niveau
      SQL qui retournerait un type <code class="type">internal</code> sans avoir au
      moins un argument de type <code class="type">internal</code>.)
      La valeur retournée sera spécifique à ce qui est implémenté dans
      le langage.
      Si aucune liste n'est spécifiée en argument, le nom de la fonction doit
      être unique dans son schéma.
     </p></dd><dt><span class="term"><code class="literal"><em class="replaceable"><code>nom_fonction_to_sql</code></em>[(<em class="replaceable"><code>type_argument</code></em> [, ...])]</code></span></dt><dd><p>
      Nom de la fonction qui va convertir le type depuis le langage
      vers l'environnement SQL. Il doit prendre un argument de
      type <code class="type">internal</code> et renvoyer un type qui est le type de
      la transformation.
      Cet argument sera spécifique à ce qui est implémenté dans le
      langage.
      Si aucune liste n'est spécifiée en argument, le nom de la fonction doit
      être unique dans son schéma.
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATETRANSFORM-NOTES" }

<div class="pgContent"><p>
   Utiliser <a class="link" href="sql-droptransform.html" title="DROP TRANSFORM"><code class="command">DROP TRANSFORM</code></a>
   pour supprimer des transformations.
  </p></div>

## Exemples { id="SQL-CREATETRANSFORM-EXAMPLES" }

<div class="pgContent"><p>
   Pour créer une transformation pour le type <code class="type">hstore</code> et le
   langage <code class="literal">plpython3u</code>, il faut d'abord définir le type
   et le langage :
   </p><pre class="programlisting">
CREATE TYPE hstore ...;

CREATE EXTENSION plpython3u;
   </pre><p>
   Puis créer les fonctions idoines :
   </p><pre class="programlisting">
CREATE FUNCTION hstore_to_plpython(val internal) RETURNS internal
LANGUAGE C STRICT IMMUTABLE
AS ...;

CREATE FUNCTION plpython_to_hstore(val internal) RETURNS hstore
LANGUAGE C STRICT IMMUTABLE
AS ...;
   </pre><p>
   Et enfin, créer la transformation pour les lier ensemble :
   </p><pre class="programlisting">
CREATE TRANSFORM FOR hstore LANGUAGE plpython3u (
    FROM SQL WITH FUNCTION hstore_to_plpython(internal),
    TO SQL WITH FUNCTION plpython_to_hstore(internal)
);
   </pre><p>
   En pratique, cette commande est encapsulée dans les extensions.
  </p><p>
   La section <code class="filename">contrib</code> contient un certain nombre
   d'extensions fournissant des transformations, qui peuvent être
   utilisés comme des exemples concrets.
  </p></div>

## Compatibilité { id="SQL-CREATETRANSFORM-COMPAT" }

<div class="pgContent"><p>
   Cette forme de <code class="command">CREATE TRANSFORM</code> est une extension
   <span class="productname">PostgreSQL</span>. Il existe une commande
   <code class="command">CREATE TRANSFORM</code> dans le standard <acronym class="acronym">SQL</acronym>,
   mais elle est utilisée pour adapter les types de données
   aux langages clients. Cette utilisation n'est pas supportée par
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-CREATETRANSFORM-SEEALSO" }

<div class="pgContent"><p>
   <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>,
   <a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a>,
   <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>,
   <a class="xref" href="sql-droptransform.html" title="DROP TRANSFORM"><span class="refentrytitle">DROP TRANSFORM</span></a>
  </p></div>
