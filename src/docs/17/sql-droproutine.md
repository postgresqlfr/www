---
title: "DROP ROUTINE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP ROUTINE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droproutine.html">18</a> / <strong>17</strong> / <a href="../16/sql-droproutine.html">16</a> / <a href="../15/sql-droproutine.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-droprole.html" title="DROP ROLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DROP ROLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-droproutine.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-droprule.html" title="DROP RULE">DROP RULE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-DROPROUTINE"></a><div class="titlepage"></div><a id="id-1.9.3.127.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP ROUTINE</span>

<div class="pgContent"><p>DROP ROUTINE — Supprimer une routine</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP ROUTINE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.127.5" }

<div class="pgContent"><p>
   <code class="command">DROP ROUTINE</code> supprime la définition d'une routine
   existante ou de plusieurs. Le terme <span class="quote">« <span class="quote">routine</span> »</span> inclut les
   fonctions d'agrégat, les fonctions normales et les
   procédures. Voir <a class="xref" href="sql-dropaggregate.html" title="DROP AGGREGATE"><span class="refentrytitle">DROP AGGREGATE</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a>, et <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a> pour
   la description des paramètres, plus d'exemples, et de détails.
  </p></div>

## Notes { id="SQL-DROPROUTINE-NOTES" }

<div class="pgContent"><p>
   Les règles de recherche utilisées par <code class="command">DROP ROUTINE</code> sont
   fondamentalement les mêmes que pour <code class="command">DROP
   PROCEDURE</code> ; en particulier, <code class="command">DROP ROUTINE</code>
   considère lui-aussi une liste d'arguments qui n'a pas de marqueurs
   <em class="replaceable"><code>argmode</code></em> comme utilisant
   probablement la définition du standard SQL pour laquelle des arguments
   <code class="literal">OUT</code> sont inclus dans la liste.
   (<code class="command">DROP AGGREGATE</code> et <code class="command">DROP FUNCTION</code> ne
   le fait pas.)
  </p><p>
   Dans certains cas où le même nom est partagé par des routines de type
   différent, il est possible que <code class="command">DROP ROUTINE</code> échoue avec
   une erreur d'ambiguïté quand une commande plus spécifique
   (<code class="command">DROP FUNCTION</code>, etc.) fonctionnerait. Indiquer
   précisément la liste des types d'arguments peut aussi résoudre de tels
   problèmes.
  </p><p>
   Ces règles de recherche sont aussi utilisées par d'autres commandes qui
   agissent sur les routines existantes, telles que <code class="command">ALTER
   ROUTINE</code> et <code class="command">COMMENT ON ROUTINE</code>.
  </p></div>

## Exemples { id="SQL-DROPROUTINE-EXAMPLES" }

<div class="pgContent"><p>
   Pour supprimer la routine <code class="literal">foo</code> pour le type
   <code class="type">integer</code> :
   </p></div>

```sql
DROP ROUTINE foo(integer);
   
```

<div class="pgContent"><p>
   Cette commande fonctionnera indépendamment du type de
   <code class="literal">foo</code> (fonction d'agrégat, fonction, procédure).
  </p></div>

## Compatibilité { id="SQL-DROPROUTINE-COMPATIBILITY" }

<div class="pgContent"><p>
   Cette commande se conforme au standard SQL, avec ces extensions
   <span class="productname">PostgreSQL</span> :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>Le standard autorise aussi la suppression d'une routine par commande.</p></li><li class="listitem"><p>L'option <code class="literal">IF EXISTS</code> est une extension.</p></li><li class="listitem"><p>La possibilité de spécifier les modes et noms des arguments est une
     extension, et les règles de recherche diffèrent quand les modes sont
     indiqués.</p></li><li class="listitem"><p>Les fonctions d'agrégat définies par les utilisateurs sont une
     extension.</p></li></ul></div><p>
  </p></div>

## Voir aussi { id="id-1.9.3.127.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-dropaggregate.html" title="DROP AGGREGATE"><span class="refentrytitle">DROP AGGREGATE</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a>, <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a>, <a class="xref" href="sql-alterroutine.html" title="ALTER ROUTINE"><span class="refentrytitle">ALTER ROUTINE</span></a></span><p>
   Notez qu'il n'existe pas de commande <code class="literal">CREATE ROUTINE</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-droprole.html" title="DROP ROLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DROP ROLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-droproutine.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-droprule.html" title="DROP RULE">DROP RULE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-droproutine.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/drop_routine.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
