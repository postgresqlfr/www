---
title: "ALTER EXTENSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER EXTENSION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterextension.html">18</a> / <a href="../17/sql-alterextension.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterextension.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER EVENT TRIGGER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterextension.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER">ALTER FOREIGN DATA WRAPPER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTEREXTENSION"></a><div class="titlepage"></div><a id="id-1.9.3.11.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER EXTENSION</span>

<div class="pgContent"><p>ALTER EXTENSION — 
   modifie la définition d'une extension
  </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> UPDATE [ TO <em class="replaceable"><code>nouvelle_version</code></em> ]
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> ADD <em class="replaceable"><code>objet_membre</code></em>
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> DROP <em class="replaceable"><code>objet_membre</code></em>

<span class="phrase">où <em class="replaceable"><code>objet_membre</code></em> peut être :</span>

  ACCESS METHOD <em class="replaceable"><code>nom_objet</code></em> |
  AGGREGATE <em class="replaceable"><code>nom_agrégat</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) |
  CAST (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>) |
  COLLATION <em class="replaceable"><code>nom_objet</code></em> |
  CONVERSION <em class="replaceable"><code>nom_objet</code></em> |
  DOMAIN <em class="replaceable"><code>nom_objet</code></em> |
  EVENT TRIGGER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN TABLE <em class="replaceable"><code>nom_objet</code></em> |
  FUNCTION <em class="replaceable"><code>nom_fonction</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  MATERIALIZED VIEW <em class="replaceable"><code>nom_objet</code></em> |
  OPERATOR <em class="replaceable"><code>nom_opérateur</code></em> (<em class="replaceable"><code>type_gauche</code></em>, <em class="replaceable"><code>type_droit</code></em>) |
  OPERATOR CLASS <em class="replaceable"><code>nom_objet</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em> |
  OPERATOR FAMILY <em class="replaceable"><code>nom_objet</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em> |
  [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom_objet</code></em> |
  PROCEDURE <em class="replaceable"><code>nom_procédure</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  ROUTINE <em class="replaceable"><code>nom_routine</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  SCHEMA <em class="replaceable"><code>nom_objet</code></em> |
  SEQUENCE <em class="replaceable"><code>nom_objet</code></em> |
  SERVER <em class="replaceable"><code>nom_objet</code></em> |
  TABLE <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH PARSER <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH TEMPLATE <em class="replaceable"><code>nom_objet</code></em> |
  TRANSFORM FOR <em class="replaceable"><code>nom_type</code></em> LANGUAGE <em class="replaceable"><code>nom_langage</code></em> |
  TYPE <em class="replaceable"><code>nom_objet</code></em> |
  VIEW <em class="replaceable"><code>nom_objet</code></em>

<span class="phrase">et <em class="replaceable"><code>signature_agrégat</code></em> est :</span>

* |
[ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] |
[ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] ] ORDER BY [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ]
  </pre></div>

## Description { id="id-1.9.3.11.5" }

<div class="pgContent"><p>
   <code class="command">ALTER EXTENSION</code> modifie la définition d'une extension. Il
   existe plusieurs variantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">UPDATE</code></span></dt><dd><p>
       Met à jour l'extension avec une nouvelle version. L'extension doit
       fournir le script de mise à jour adéquat (voire un ensemble de scripts)
       qui peut modifier la version en cours vers la version demandée.
      </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
       Déplace les objets de l'extension vers un autre schéma. L'extension doit
       permettre que ses objets soient déplacés pour que cette commande
       fonctionne.
      </p></dd><dt><span class="term"><code class="literal">ADD <em class="replaceable"><code>objet_membre</code></em></code></span></dt><dd><p>
       Ajoute un objet existant à l'extension. Cette commande est utilisée
       principalement dans les scripts de mise à jour d'extensions. L'objet
       concerné sera alors considéré comme appartenant à l'extension. Cela
       signifie principalement que l'objet ne pourra être supprimé qu'en
       supprimant l'extension.
      </p></dd><dt><span class="term"><code class="literal">DROP <em class="replaceable"><code>objet_membre</code></em></code></span></dt><dd><p>
       Supprime un objet de l'extension. Cette commande est utilisée
       principalement dans les scripts de mise à jour d'extensions. L'objet
       n'est pas supprimé : il n'appartient simplement plus à l'extension.
      </p></dd></dl></div><p>

   Voir aussi <a class="xref" href="extend-extensions.html" title="38.17. Empaqueter des objets dans une extension">Section 38.17</a> pour des informations
   complémentaires sur les extensions.
  </p><p>
   Seul le propriétaire de l'extension peut utiliser la commande <code class="command">ALTER
   EXTENSION</code> pour supprimer l'extension. Les options
   <code class="literal">ADD</code> ou <code class="literal">DROP</code> nécessitent en complément
   d'être le propriétaire de l'objet concerné par l'ajout ou la suppression.
  </p></div>

## Paramètres { id="id-1.9.3.11.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom de l'extension concernée.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_version</code></em></span></dt><dd><p>
       La nouvelle version de l'extension à installer. Il peut autant s'agir
       d'un identifiant que d'une chaîne de caractère. Si cette version n'est
       pas spécifiée, la commande <code class="command">ALTER EXTENSION UPDATE</code> va
       utiliser tous les éléments de la version par défaut mentionnés dans le
       fichier de contrôle de l'extension.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
       Le nouveau schéma vers lequel déplacer l'extension.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_objet</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_agregat</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_fonction</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_opérateur</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_procédure</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_routine</code></em></span></dt><dd><p>
       Le nom d'un objet qui sera ajouté ou retiré de l'extension. Les noms de
       tables, agrégats, domaines, tables distantes, fonctions, opérateurs,
       classes d'opérateurs, familles d'opérateurs, procédures, routines,
       séquences, objets de recherche de texte, types et vues peuvent être
       qualifiés du nom du schéma.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_source</code></em></span></dt><dd><p>
       Le nom d'un type de données source d'un transtypage.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_cible</code></em></span></dt><dd><p>
       Le nom du type de donnée cible d'un transtypage.
      </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
       Le mode du paramètre d'une fonction, d'une procédure ou d'un
       agrégat : <code class="literal">IN</code>, <code class="literal">OUT</code>,
       <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>. La valeur par
       défaut est <code class="literal">IN</code>. Notez que la commande <code class="command">ALTER
       EXTENSION</code> ne tient en réalité pas compte des paramètres dont le
       mode est <code class="literal">OUT</code> car les paramètres en entrée sont
       suffisants pour déterminer la signature de la fonction. Il est ainsi
       possible de ne spécifier que les paramètres de mode
       <code class="literal">IN</code>, <code class="literal">INOUT</code> et
       <code class="literal">VARIADIC</code>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
       Le nom du paramètre de la fonction, de la procédure, ou de l'agrégat
       concerné. Notez que la commande <code class="command">ALTER EXTENSION</code> ne
       tient pas compte en réalité des noms de paramètre, car les types de
       données sont suffisants pour déterminer la signature de la méthode.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
       Le(s) type(s) de donnée des paramètres de la fonction, de la procédure ou
       de l'agrégat concerné (éventuellement qualifié du nom du schéma).
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em><br /></span><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
       Le type de données des arguments (éventuellement qualifié du nom du
       schéma) d'une fonction, d'une procédure ou d'un agrégat. Écrire
       <code class="literal">NONE</code> pour l'argument manquant d'un opérateur préfixé.
      </p></dd><dt><span class="term"><code class="literal">PROCEDURAL</code></span></dt><dd><p>
       Le mot clé <code class="literal">PROCEDURAL</code> n'est pas nécessaire. Il peut
       être omis.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_type</code></em></span></dt><dd><p>
       Le nom du type de données pour la transformation.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_language</code></em></span></dt><dd><p>
       Le nom du langage pour la transformation.
      </p></dd></dl></div><p>
  </p></div>

## Exemples { id="id-1.9.3.11.7" }

<div class="pgContent"><p>
   Pour mettre à jour l'extension <code class="literal">hstore</code> à la version
   2.0 :
   </p></div>

```sql
ALTER EXTENSION hstore UPDATE TO '2.0';
   
```

<div class="pgContent"><p>
  </p><p>
   Pour modifier le schéma de l'extension <code class="literal">hstore</code> par
   <code class="literal">utils</code> :
   </p></div>

```sql
ALTER EXTENSION hstore SET SCHEMA utils;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour ajouter une procédure stockée existante à l'extension
   <code class="literal">hstore</code> :
   </p></div>

```sql
ALTER EXTENSION hstore ADD FUNCTION populate_record(anyelement, hstore);
   
```

## Compatibilité { id="id-1.9.3.11.8" }

<div class="pgContent"><p>
   <code class="command">ALTER EXTENSION</code> est une extension de
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-ALTEREXTENSION-SEE-ALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createextension.html" title="CREATE EXTENSION"><span class="refentrytitle">CREATE EXTENSION</span></a>, <a class="xref" href="sql-dropextension.html" title="DROP EXTENSION"><span class="refentrytitle">DROP EXTENSION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER EVENT TRIGGER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterextension.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER">ALTER FOREIGN DATA WRAPPER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-alterextension.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_extension.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
