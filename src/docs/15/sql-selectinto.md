---
title: "SELECT INTO"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SELECT INTO</span><div class="supported-versions">Supported Versions: <a href="../18/sql-selectinto.html">18</a> / <a href="../17/sql-selectinto.html">17</a> / <a href="../16/sql-selectinto.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-select.html" title="SELECT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SELECT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-selectinto.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set.html" title="SET">SET <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-SELECTINTO"></a><div class="titlepage"></div><a id="id-1.9.3.173.1" class="indexterm"></a></div>

## <span class="refentrytitle">SELECT INTO</span>

<div class="pgContent"><p>SELECT INTO — définit une nouvelle table à partir des résultats d'une
   requête</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">[ WITH [ RECURSIVE ] <em class="replaceable"><code>requête_with</code></em> [, ...] ]
SELECT [ ALL | DISTINCT [ ON ( <em class="replaceable"><code>expression</code></em> [, ...] ) ] ]
   [ { * | <em class="replaceable"><code>expression</code></em> [ [ AS ] <em class="replaceable"><code>nom_sortie</code></em> ] } [, ...] ]
    INTO [ TEMPORARY | TEMP | UNLOGGED ] [ TABLE ] <em class="replaceable"><code>nouvelle_table</code></em>
    [ FROM <em class="replaceable"><code>élément_from</code></em> [, ...] ]
    [ WHERE <em class="replaceable"><code>condition</code></em> ]
    [ GROUP BY <em class="replaceable"><code>expression</code></em> [, ...] ]
    [ HAVING <em class="replaceable"><code>condition</code></em> ]
    [ WINDOW <em class="replaceable"><code>nom_window</code></em> AS ( <em class="replaceable"><code>définition_window</code></em> ) [, ...] ]
    [ { UNION | INTERSECT | EXCEPT } [ ALL | DISTINCT ] <em class="replaceable"><code>select</code></em> ]
    [ ORDER BY <em class="replaceable"><code>expression</code></em> [ ASC | DESC | USING <em class="replaceable"><code>opérateur</code></em> ] [, ...] ]
    [ LIMIT { <em class="replaceable"><code>nombre</code></em> | ALL } ]
    [ OFFSET <em class="replaceable"><code>début</code></em> [ ROW | ROWS ] ]
    [ FETCH { FIRST | NEXT } [ <em class="replaceable"><code>nombre</code></em> ] { ROW | ROWS } ONLY ]
    [ FOR { UPDATE | SHARE } [ OF <em class="replaceable"><code>nomtable</code></em> [, ...] ] [ NOWAIT ] [...] ]
  </pre></div>

## Description { id="id-1.9.3.173.5" }

<div class="pgContent"><p>
   <code class="command">SELECT INTO</code> crée une nouvelle table en la remplissant
   avec des données récupérées par une requête. Les données ne sont pas
   renvoyées au client comme le fait habituellement l'instruction
   <code class="command">SELECT</code>. Les nouvelles colonnes de la table ont les noms
   et les types de données associés avec les colonnes en sortie du
   <code class="command">SELECT</code>.
  </p></div>

## Paramètres { id="id-1.9.3.173.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span></dt><dd><p>
      Si spécifié, la table est créée comme une table temporaire. Référez-vous
      à <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus de détails.
     </p></dd><dt><span class="term"><code class="literal">UNLOGGED</code></span></dt><dd><p>
      Si spécifié, la table est créée comme une table non tracée dans les
      journaux de transactions. Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour
      plus de détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>new_table</code></em></span></dt><dd><p>
      Le nom de la table à créer (pouvant être qualifié par le nom du schéma).
     </p></dd></dl></div><p>
   Tous les autres paramètres sont décrits en détail dans <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p></div>

## Notes { id="id-1.9.3.173.7" }

<div class="pgContent"><p>
   <a class="link" href="sql-createtableas.html" title="CREATE TABLE AS"><code class="command">CREATE TABLE AS</code></a>
   est fonctionnellement équivalent à
   <code class="command">SELECT INTO</code>. <code class="command">CREATE TABLE AS</code> est la
   syntaxe recommandée car cette forme de <code class="command">SELECT INTO</code> n'est
   pas disponible dans <span class="application">ECPG</span> ou
   <span class="application">PL/pgSQL</span>. En effet, ils interprètent la clause
   <code class="literal">INTO</code> différemment. De plus, <code class="command">CREATE TABLE
    AS</code> offre un ensemble de fonctionnalités plus important que celui
   de <code class="command">SELECT INTO</code>.
  </p><p>
   En contraste à <code class="command">CREATE TABLE AS</code>, <code class="command">SELECT
    INTO</code> ne permet pas de spécifier les propriétés telles que la
   méthode d'accès à la table avec <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-METHOD"><code class="literal">USING <em class="replaceable"><code>method</code></em></code></a>
   ou le tablespace de la table avec <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-TABLESPACE"><code class="literal">TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em></code></a>. Utilisez
   <code class="command">CREATE TABLE AS</code> si nécessaire. De ce fait, la méthode d'accès
   par défaut de la table est choisie pour la nouvelle table. Voir <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD">default_table_access_method</a> pour plus d'informations.
  </p></div>

## Exemples { id="id-1.9.3.173.8" }

<div class="pgContent"><p>
   Crée une nouvelle table <code class="literal">films_recent</code> ne contenant que
   les entrées récentes de la table <code class="literal">films</code> :

   </p></div>

```sql
SELECT * INTO films_recent FROM films WHERE date_prod >= '2002-01-01';
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.173.9" }

<div class="pgContent"><p>
   Le standard SQL utilise <code class="command">SELECT INTO</code> pour représenter la
   sélection de valeurs dans des variables scalaires d'un programme hôte
   plutôt que la création d'une nouvelle table. Ceci est en fait
   l'utilisation trouvée dans <span class="application">ECPG</span> (voir <a class="xref" href="ecpg.html" title="Chapitre 36. ECPG -- SQL embarqué en C">Chapitre 36</a>) et dans <span class="application">PL/pgSQL</span> (voir <a class="xref" href="plpgsql.html" title="Chapitre 43. PL/pgSQL -- Langage de procédures SQL">Chapitre 43</a>). L'usage de <span class="productname">PostgreSQL</span> de
   <code class="command">SELECT INTO</code> pour représenter une création de table est
   historique. Certaines autres implémentations SQL utilisent aussi
   <code class="command">SELECT INTO</code> de cette façon (mais la plupart des
   implémentations SQL acceptent <code class="command">CREATE TABLE AS</code> à la
   place). En dehors de ces considérations de compatibilité, il est
   préférable d'utiliser <code class="command">CREATE TABLE AS</code> dans un nouveau
   programme.
  </p></div>

## Voir aussi { id="id-1.9.3.173.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtableas.html" title="CREATE TABLE AS"><span class="refentrytitle">CREATE TABLE AS</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-select.html" title="SELECT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SELECT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-selectinto.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set.html" title="SET">SET <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-selectinto.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/select_into.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
