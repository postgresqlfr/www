---
title: "ALTER TABLESPACE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TABLESPACE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertablespace.html">18</a> / <strong>17</strong> / <a href="../16/sql-altertablespace.html">16</a> / <a href="../15/sql-altertablespace.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altertable.html" title="ALTER TABLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TABLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-altertablespace.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION">ALTER TEXT SEARCH CONFIGURATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERTABLESPACE"></a><div class="titlepage"></div><a id="id-1.9.3.36.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TABLESPACE</span>

<div class="pgContent"><p>ALTER TABLESPACE — Modifier la définition d'un tablespace</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>option_tablespace</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )
ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> RESET ( <em class="replaceable"><code>option_tablespace</code></em> [, ... ] )
  </pre></div>

## Description { id="id-1.9.3.36.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TABLESPACE</code> modifie la définition d'un tablespace.
  </p><p>
   Seul le propriétaire du tablespace peut changer la définition d'un
   tablespace. Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire (les
   superutilisateurs ont automatiquement tous ces droits).
  </p></div>

## Paramètres { id="id-1.9.3.36.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du tablespace.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>

      Le nouveau nom du tablespace. Le nouveau nom ne peut pas débuter par
      <code class="literal">pg_</code> car ces noms sont réservés aux tablespaces
      système.

     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du tablespace.
     </p></dd><dt><span class="term"><em class="replaceable"><code>option_tablespace</code></em></span></dt><dd><p>
      Un paramètre du tablespace à configurer ou réinitialiser. Actuellement,
      les seuls paramètres disponibles sont <code class="varname">seq_page_cost</code>
      <code class="varname">random_page_cost</code>,
      <code class="varname">effective_io_concurrency</code> et
      <code class="varname">maintenance_io_concurrency</code>. Configurer une valeur pour
      un tablespace particulier surchargera l'estimation habituelle du
      planificateur pour le coût de lecture de pages pour les tables du
      tablespace, et le comportement de lecture en avance de l'exécuteur, comme
      indiqué par les paramètres de configuration du même nom (voir <a class="xref" href="runtime-config-query.html#GUC-SEQ-PAGE-COST">seq_page_cost</a>, <a class="xref" href="runtime-config-query.html#GUC-RANDOM-PAGE-COST">random_page_cost</a>,
      <a class="xref" href="runtime-config-resource.html#GUC-EFFECTIVE-IO-CONCURRENCY">effective_io_concurrency</a>, <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-IO-CONCURRENCY">maintenance_io_concurrency</a>). Ceci peut être utile si un
      tablespace se trouve sur un disque qui est plus rapide ou plus lent du
      reste du système d'entrées/sorties.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.36.7" }

<div class="pgContent"><p>
   Renommer le tablespace <code class="literal">espace_index</code> en
   <code class="literal">raid_rapide</code> :
   </p></div>

```sql
ALTER TABLESPACE espace_index RENAME TO raid_rapide;
   
```

<div class="pgContent"><p>
  </p><p>
   Modifier le propriétaire du tablespace
   <code class="literal">espace_index</code> :
   </p></div>

```sql
ALTER TABLESPACE espace_index OWNER TO mary;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.36.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER TABLESPACE</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.36.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>, <a class="xref" href="sql-droptablespace.html" title="DROP TABLESPACE"><span class="refentrytitle">DROP TABLESPACE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altertable.html" title="ALTER TABLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TABLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-altertablespace.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION">ALTER TEXT SEARCH CONFIGURATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-altertablespace.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_tablespace.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
