---
title: "ALTER TEXT SEARCH CONFIGURATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TEXT SEARCH CONFIGURATION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertsconfig.html">18</a> / <a href="../17/sql-altertsconfig.html">17</a> / <a href="../16/sql-altertsconfig.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TABLESPACE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-altertsconfig.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY">ALTER TEXT SEARCH DICTIONARY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERTSCONFIG"></a><div class="titlepage"></div><a id="id-1.9.3.37.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TEXT SEARCH CONFIGURATION</span>

<div class="pgContent"><p>ALTER TEXT SEARCH CONFIGURATION — modifier la définition d'une configuration de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ADD MAPPING FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ] WITH <em class="replaceable"><code>nom_dictionnaire</code></em> [, ... ]
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ALTER MAPPING FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ] WITH <em class="replaceable"><code>nom_dictionnaire</code></em> [, ... ]
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ALTER MAPPING REPLACE <em class="replaceable"><code>vieux_dictionnaire</code></em> WITH <em class="replaceable"><code>nouveau_dictionnaire</code></em>
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ALTER MAPPING FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ] REPLACE <em class="replaceable"><code>vieux_dictionnaire</code></em> WITH <em class="replaceable"><code>nouveau_dictionnaire</code></em>
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    DROP MAPPING [ IF EXISTS ] FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ]
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.37.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TEXT SEARCH CONFIGURATION</code> modifie la définition
   d'une configuration de recherche plein texte. Vous pouvez modifier les
   correspondances à partir des types de jeton vers des dictionnaires, ou
   modifier le nom ou le propriétaire de la configuration.
  </p><p>
   Vous devez être le propriétaire de la configuration pour utiliser
   <code class="command">ALTER TEXT SEARCH CONFIGURATION</code>.
  </p></div>

## Paramètres { id="id-1.9.3.37.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la configuration de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_jeton</code></em></span></dt><dd><p>
      Le nom d'un type de jeton qui est émis par l'analyseur de configuration.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_dictionnaire</code></em></span></dt><dd><p>
      Le nom d'un dictionnaire de recherche plein texte à consulter pour le type
      de jeton spécifié. Si plusieurs dictionnaires sont listés, ils sont
      consultés dans l'ordre d'apparence.
     </p></dd><dt><span class="term"><em class="replaceable"><code>ancien_dictionnaire</code></em></span></dt><dd><p>
      Le nom d'un dictionnaire de recherche plein texte à remplacer dans la
      correspondance.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_dictionnaire</code></em></span></dt><dd><p>
      Le nom d'un dictionnaire de recherche plein texte à substituer à
      <em class="replaceable"><code>ancien_dictionnaire</code></em>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la configuration de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>newowner</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la configuration de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la configuration de recherche plein texte.
     </p></dd></dl></div><p>
   La forme <code class="literal">ADD MAPPING FOR</code> installe une liste de
   dictionnaires à consulter pour les types de jeton indiqués ; il y a une
   erreur s'il y a déjà une correspondance pour un des types de jeton. La forme
   <code class="literal">ALTER MAPPING FOR</code> fait de même mais en commençant par
   supprimer toute correspondance existante avec ces types de jeton. Les formes
   <code class="literal">ALTER MAPPING REPLACE</code> substituent <em class="replaceable"><code>nouveau_dictionnaire</code></em> par <em class="replaceable"><code>ancien_dictionnaire</code></em> partout où ce dernier
   apparaît. Ceci se fait pour les seuls types de jeton indiqués quand
   <code class="literal">FOR</code> apparaît ou pour toutes les correspondances de la
   configuration dans le cas contraire. La forme <code class="literal">DROP
   MAPPING</code> supprime tous les dictionnaires pour les types de jeton
   spécifiés, faisant en sorte que les jetons de ces types soient ignorés par la
   configuration de recherche plein texte. Il y a une erreur s'il n'y a pas de
   correspondance pour les types de jeton sauf si <code class="literal">IF EXISTS</code> a
   été ajouté.
  </p></div>

## Exemples { id="id-1.9.3.37.7" }

<div class="pgContent"><p>
   L'exemple suivant remplace le dictionnaire <code class="literal">english</code> avec le
   dictionnaire <code class="literal">swedish</code> partout où <code class="literal">english</code>
   est utilisé dans <code class="literal">ma_config</code>.
  </p></div>

```sql
ALTER TEXT SEARCH CONFIGURATION ma_config
  ALTER MAPPING REPLACE english WITH swedish;
  
```

## Compatibilité { id="id-1.9.3.37.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instructions <code class="command">ALTER TEXT SEARCH
   CONFIGURATION</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.37.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION"><span class="refentrytitle">CREATE TEXT SEARCH CONFIGURATION</span></a>, <a class="xref" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION"><span class="refentrytitle">DROP TEXT SEARCH CONFIGURATION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TABLESPACE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-altertsconfig.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY">ALTER TEXT SEARCH DICTIONARY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-altertsconfig.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_tsconfig.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
