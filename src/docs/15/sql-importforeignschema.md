---
title: "IMPORT FOREIGN SCHEMA"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">IMPORT FOREIGN SCHEMA</span><div class="supported-versions">Supported Versions: <a href="../18/sql-importforeignschema.html">18</a> / <a href="../17/sql-importforeignschema.html">17</a> / <a href="../16/sql-importforeignschema.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-grant.html" title="GRANT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> GRANT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-importforeignschema.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-insert.html" title="INSERT">INSERT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-IMPORTFOREIGNSCHEMA"></a><div class="titlepage"></div><a id="id-1.9.3.151.1" class="indexterm"></a></div>

## <span class="refentrytitle">IMPORT FOREIGN SCHEMA</span>

<div class="pgContent"><p>IMPORT FOREIGN SCHEMA — importe les définitions d'une table d'une instance 
   différente</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
IMPORT FOREIGN SCHEMA <em class="replaceable"><code>schema_distant</code></em>
    [ { LIMIT TO | EXCEPT } ( <em class="replaceable"><code>nom_table</code></em> [, ...] ) ]
    FROM SERVER <em class="replaceable"><code>nom_serveur</code></em>
    INTO <em class="replaceable"><code>schema_local</code></em>
    [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ]
  </pre></div>

## Description { id="SQL-IMPORTFOREIGNSCHEMA-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">IMPORT FOREIGN SCHEMA</code> crée une table externe
   qui représente une table existant dans une autre instance.
   L'utilisateur qui lance la commande sera propriétaire de la nouvelle
   table externe. La table sera créée avec des définition de colonnes
   et options en cohérence avec ce qui est définit pour l'instance
   distante.
  </p><p>
   Par défaut, toutes les tables et vues, existantes dans un schéma 
   particulier de l'instance distante, sont importées.
   Il est possible de limiter la liste des tables à un sous ensemble,
   ou d'exclure des tables spécifiques.
   Les nouvelles tables externes sont toutes créées dans le schéma 
   cible, qui doit déjà exister.
  </p><p>
   Pour utiliser <code class="command">IMPORT FOREIGN SCHEMA</code>, l'utilisateur 
   doit avoir le droit <code class="literal">USAGE</code> sur l'instance
   distante, ainsi que le droit <code class="literal">CREATE</code> sur le 
   schéma cible.
  </p></div>

## Paramètres { id="id-1.9.3.151.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>schema_distant</code></em></span></dt><dd><p>
      C'est le schéma distant depuis lequel on réalise l'import. La 
      signification spécifique d'un schéma distant dépend du wrapper de 
      données distantes (foreign data wrapper) en cours d'utilisation.
     </p></dd><dt><span class="term"><code class="literal">LIMIT TO ( <em class="replaceable"><code>nom_table</code></em> [, ...] )</code></span></dt><dd><p>
      Importe seulement les tables distantes qui ont été spécifiées.
      Toutes les autres tables du schéma distant seront ignorées.
     </p></dd><dt><span class="term"><code class="literal">EXCEPT ( <em class="replaceable"><code>nom_table</code></em> [, ...] )</code></span></dt><dd><p>
      Exclut toutes les tables distantes qui ont été spécifiées.
      Toutes les tables du schéma distant seront importées sauf celles
      définies dans cette liste.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Le serveur distant depuis lequel on importe.
     </p></dd><dt><span class="term"><em class="replaceable"><code>schéma_local</code></em></span></dt><dd><p>
      Le schéma dans lequel sont créées les tables externes pour y
      importer les données distantes.    
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ...] )</code></span></dt><dd><p>
      Options à utiliser lors de l'import. 
      Les noms et valeurs autorisés d'options sont spécifiques à chaque 
      wrapper de données distantes.
     </p></dd></dl></div></div>

## Exemples { id="SQL-IMPORTFOREIGNSCHEMA-EXAMPLES" }

<div class="pgContent"><p>
   On importe la définition des tables depuis un schéma distant 
   <code class="structname">films_distants</code> du serveur <code class="structname">
    serveur_film</code>, en créant une table étrangère dans le 
   schéma local <code class="structname">films</code> :
   
   </p></div>

```sql
IMPORT FOREIGN SCHEMA films_distants
    FROM SERVER serveur_film INTO films;
   
```

<div class="pgContent"><p>
  </p><p>
   Comme précédemment mais en important seulement les deux tables 
   <code class="structname">acteurs</code> et
   <code class="literal">réalisateurs</code> (s'ils existent) :
   
   </p></div>

```sql
IMPORT FOREIGN SCHEMA films_distants LIMIT TO (acteurs, réalisateurs)
    FROM SERVER serveur_film INTO films;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-IMPORTFOREIGNSCHEMA-COMPATIBILITY" }

<div class="pgContent"><p>
   La commande <code class="command">IMPORT FOREIGN SCHEMA</code> se conforme au
   standard <acronym class="acronym">SQL</acronym> standard, sauf sur la clause
   <code class="literal">OPTIONS</code> qui est une extension 
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.151.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a>, <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-grant.html" title="GRANT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> GRANT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-importforeignschema.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-insert.html" title="INSERT">INSERT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-importforeignschema.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/import_foreign_schema.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
