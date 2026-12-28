---
title: "CREATE FOREIGN DATA WRAPPER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE FOREIGN DATA WRAPPER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createforeigndatawrapper.html">18</a> / <strong>17</strong> / <a href="../16/sql-createforeigndatawrapper.html">16</a> / <a href="../15/sql-createforeigndatawrapper.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createextension.html" title="CREATE EXTENSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE EXTENSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createforeigndatawrapper.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE">CREATE FOREIGN TABLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEFOREIGNDATAWRAPPER"></a><div class="titlepage"></div><a id="id-1.9.3.65.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span>

<div class="pgContent"><p>CREATE FOREIGN DATA WRAPPER — définit un nouveau wrapper de données
   distantes</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em>
    [ HANDLER <em class="replaceable"><code>fonction_handler</code></em> | NO HANDLER ]
    [ VALIDATOR <em class="replaceable"><code>fonction_validation</code></em> | NO VALIDATOR ]
    [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ]
  </pre></div>

## Description { id="id-1.9.3.65.5" }

<div class="pgContent"><p>
   <code class="command">CREATE FOREIGN DATA WRAPPER</code> crée un nouveau wrapper de
   données distantes. L'utilisateur qui définit un wrapper de données distantes
   devient son propriétaire.
  </p><p>
   Le nom du wrapper de données distantes doit être unique dans la base de
   données.
  </p><p>
   Seuls les superutilisateurs peuvent créer des wrappers de données distantes.
  </p></div>

## Paramètres { id="id-1.9.3.65.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du wrapper de données distantes à créer.
     </p></dd><dt><span class="term"><code class="literal">HANDLER <em class="replaceable"><code>fonction_handler</code></em></code></span></dt><dd><p>
      <em class="replaceable"><code>fonction_handler</code></em> est le nom
      d'une fonction enregistrée précédemment qui sera appelée pour récupérer
      les fonctions d'exécution pour les tables distantes. La fonction de
      gestion ne prend pas d'arguments et son code retour doit être
      <code class="type">fdw_handler</code>.
     </p><p>
      Il est possible de créer un wrapper de données distantes sans fonction
      de gestion mais les tables distantes utilisant un tel wrapper peuvent
      seulement être déclarées mais pas utilisées.
     </p></dd><dt><span class="term"><code class="literal">VALIDATOR <em class="replaceable"><code>fonction_validation</code></em></code></span></dt><dd><p>
      <em class="replaceable"><code>fonction_validation</code></em> est le
      nom d'une fonction déjà enregistrée qui sera appelée pour vérifier les
      options génériques passées au wrapper de données distantes, ainsi que les
      options fournies au serveur distant, aux correspondances d'utilisateurs
      (<span class="foreignphrase"><em class="foreignphrase">user mappings</em></span>) et aux tables distantes
      utilisant le wrapper de données distantes.
      Si aucune fonction de validation n'est spécifiée ou si <code class="literal">NO
       VALIDATOR</code> est spécifié, alors les options ne seront pas
      vérifiées au moment de la création. (Il est possible que les wrappers
      de données distantes ignorent ou rejettent des spécifications d'options
      invalides à l'exécution, en fonction de l'implémentation) La fonction de
      validation doit prendre deux arguments : l'un du type
      <code class="type">text[]</code>, qui contiendra le tableau d'options, tel qu'il est
      stocké dans les catalogues systèmes, et l'autre de type <code class="type">oid</code>,
      qui sera l'OID du catalogue système contenant les options. Le type de
      retour est inconnu ; la fonction doit rapporter les options
      invalides grâce à la fonction <code class="function">ereport(ERROR)</code>.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] )</code></span></dt><dd><p>
      Cette clause spécifie les options pour le nouveau wrapper de données
      distantes. Les noms et valeurs d'options autorisés sont spécifiques à
      chaque wrapper de données distantes. Ils sont validés par la
      fonction de validation du wrapper de données distantes. Les noms des
      options doivent être uniques.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.65.7" }

<div class="pgContent"><p>
   La fonctionnalité de données distantes de <span class="productname">PostgreSQL</span>
   est toujours en développement actif. L'optimisation des requêtes est basique
   (et plutôt laissé aux bons soins du wrapper). Du coup, il existe certainement
   beaucoup de possibilités en terme d'amélioration des performances.
  </p></div>

## Exemples { id="id-1.9.3.65.8" }

<div class="pgContent"><p>
   Créer un wrapper de données distantes <code class="literal">bidon</code> :
   </p></div>

```sql
CREATE FOREIGN DATA WRAPPER bidon;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer un wrapper de données distantes <code class="literal">file</code> avec
   la fonction de validation
   <code class="literal">file_fdw_validator</code> :
   </p></div>

```sql
CREATE FOREIGN DATA WRAPPER postgresql VALIDATOR postgresql_fdw_validator;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer un wrapper de données distantes <code class="literal">monwrapper</code> avec des
   options :
   </p></div>

```sql
CREATE FOREIGN DATA WRAPPER monwrapper
    OPTIONS (debug 'true');
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.65.9" }

<div class="pgContent"><p>
   <code class="command">CREATE FOREIGN DATA WRAPPER</code> est conforme à la norme
   ISO/IEC 9075-9 (SQL/MED), à l'exception des clauses <code class="literal">HANDLER</code> et
   <code class="literal">VALIDATOR</code> qui sont des extensions, et des clauses
   <code class="literal">LIBRARY</code> et <code class="literal">LANGUAGE</code> qui ne sont pas
   implémentées dans <span class="productname">PostgreSQL</span>.
  </p><p>
   Notez, cependant, que la fonctionnalité SQL/MED n'est pas encore conforme
   dans son ensemble.
  </p></div>

## Voir aussi { id="id-1.9.3.65.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER"><span class="refentrytitle">ALTER FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER"><span class="refentrytitle">DROP FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>, <a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a>, <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createextension.html" title="CREATE EXTENSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE EXTENSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createforeigndatawrapper.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE">CREATE FOREIGN TABLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createforeigndatawrapper.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_foreign_data_wrapper.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
