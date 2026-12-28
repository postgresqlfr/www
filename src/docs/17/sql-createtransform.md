---
title: "CREATE TRANSFORM"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TRANSFORM</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createtransform.html">18</a> / <strong>17</strong> / <a href="../16/sql-createtransform.html">16</a> / <a href="../15/sql-createtransform.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createtstemplate.html" title="CREATE TEXT SEARCH TEMPLATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TEXT SEARCH TEMPLATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createtransform.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtrigger.html" title="CREATE TRIGGER">CREATE TRIGGER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATETRANSFORM"></a><div class="titlepage"></div><a id="id-1.9.3.92.1" class="indexterm"></a></div>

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
   </p></div>

```sql
CREATE TYPE hstore ...;

CREATE EXTENSION plpython3u;
   
```

<div class="pgContent"><p>
   Puis créer les fonctions idoines :
   </p></div>

```sql
CREATE FUNCTION hstore_to_plpython(val internal) RETURNS internal
LANGUAGE C STRICT IMMUTABLE
AS ...;

CREATE FUNCTION plpython_to_hstore(val internal) RETURNS hstore
LANGUAGE C STRICT IMMUTABLE
AS ...;
   
```

<div class="pgContent"><p>
   Et enfin, créer la transformation pour les lier ensemble :
   </p></div>

```sql
CREATE TRANSFORM FOR hstore LANGUAGE plpython3u (
    FROM SQL WITH FUNCTION hstore_to_plpython(internal),
    TO SQL WITH FUNCTION plpython_to_hstore(internal)
);
   
```

<div class="pgContent"><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createtstemplate.html" title="CREATE TEXT SEARCH TEMPLATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TEXT SEARCH TEMPLATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createtransform.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtrigger.html" title="CREATE TRIGGER">CREATE TRIGGER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createtransform.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_transform.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
