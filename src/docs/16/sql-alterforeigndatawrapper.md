---
title: "ALTER FOREIGN DATA WRAPPER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER FOREIGN DATA WRAPPER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterforeigndatawrapper.html">18</a> / <a href="../17/sql-alterforeigndatawrapper.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterforeigndatawrapper.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterextension.html" title="ALTER EXTENSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER EXTENSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterforeigndatawrapper.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE">ALTER FOREIGN TABLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERFOREIGNDATAWRAPPER"></a><div class="titlepage"></div><a id="id-1.9.3.12.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER FOREIGN DATA WRAPPER</span>

<div class="pgContent"><p>ALTER FOREIGN DATA WRAPPER — modifier la définition d'un wrapper de données distantes</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em>
    [ HANDLER <em class="replaceable"><code>fonction_handler</code></em> | NO HANDLER ]
    [ VALIDATOR <em class="replaceable"><code>fonction_validation</code></em> | NO VALIDATOR ]
    [ OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ]) ]
ALTER FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div>

## Description { id="id-1.9.3.12.5" }

<div class="pgContent"><p>
   <code class="command">ALTER FOREIGN DATA WRAPPER</code> modifie la définition d'un
   wrapper de données distantes. La première forme de la commande modifie les
   fonctions de support ou les options génériques du wrapper de données
   distantes (au moins une clause est nécessaire). La seconde forme modifie le
   propriétaire du wrapper de données distantes.
  </p><p>
   Seuls les superutilisateurs peuvent modifier les wrappers de données
   distantes. De plus, seuls les superutilisateurs peuvent être propriétaires
   de wrappers de données distantes.
  </p></div>

## Paramètres { id="id-1.9.3.12.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un wrapper de données distantes existant.
     </p></dd><dt><span class="term"><code class="literal">HANDLER <em class="replaceable"><code>fonction_handler</code></em></code></span></dt><dd><p>
      Spécifie une nouvelle fonction de gestion pour le wrapper de données
      distantes.
     </p></dd><dt><span class="term"><code class="literal">NO HANDLER</code></span></dt><dd><p>
      Cette clause est utilisée pour spécifier que le wrapper de données
      distantes ne doit plus avoir de fonction de gestion.
     </p><p>
      Notez que les tables distantes qui utilisent un wrapper de données
      distantes, sans fonction de gestion, ne peuvent pas être utilisées.
     </p></dd><dt><span class="term"><code class="literal">VALIDATOR <em class="replaceable"><code>fonction_validation</code></em></code></span></dt><dd><p>
      Indique une fonction de validation pour le wrapper de données distantes.
     </p><p>
      Notez qu'il est possible que des options pré-existantes du wrapper de
      données distantes, ou de ses serveurs, correspondances d'utilisateurs ou
      tables distantes, soient invalides d'après le nouveau validateur.
      <span class="productname">PostgreSQL</span> ne vérifie pas ça. C'est à
      l'utilisateur de s'assurer que ces options sont correctes avant d'utiliser
      le wrapper de données distantes modifié. Néanmoins, toute option précisée
      dans cette commande <code class="command">ALTER FOREIGN DATA WRAPPER</code> sera
      vérifiée en utilisant le nouveau validateur.
     </p></dd><dt><span class="term"><code class="literal">NO VALIDATOR</code></span></dt><dd><p>
      Cette option est utilisée pour spécifier que le wrapper de données
      distantes n'aura plus de fonction de validation.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ] )</code></span></dt><dd><p>
      Modifie les options du wrapper de données distantes.
      <code class="literal">ADD</code>, <code class="literal">SET</code> et <code class="literal">DROP</code>
      spécifient l'action à réaliser. <code class="literal">ADD</code> est pris par défaut
      si aucune opération n'est explicitement spécifiée. Les noms des options
      doivent être uniques ; les noms et valeurs sont validés en utilisant
      la fonction de validation du wrapper de données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nom du nouveau propriétaire du wrapper de données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du wrapper de données distantes.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.12.7" }

<div class="pgContent"><p>
   Modifier le wrapper de données distantes <code class="literal">dbi</code>, ajouter
   l'option <code class="literal">foo</code>, supprimer <code class="literal">bar</code> :
   </p></div>

```sql
ALTER FOREIGN DATA WRAPPER dbi OPTIONS (ADD foo '1', DROP bar);
   
```

<div class="pgContent"><p>
  </p><p>
   Modifier la fonction de validation du wrapper de données distantes
   <code class="literal">dbi</code> en <code class="literal">bob.myvalidator</code> :
   </p></div>

```sql
ALTER FOREIGN DATA WRAPPER dbi VALIDATOR bob.myvalidator;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.12.8" }

<div class="pgContent"><p>
   <code class="command">ALTER FOREIGN DATA WRAPPER</code> se conforme à ISO/IEC 9075-9
   (SQL/MED). Néanmoins, les clauses <code class="literal">HANDLER</code>,
   <code class="literal">VALIDATOR</code>, <code class="literal">OWNER TO</code> et
   <code class="literal">RENAME</code> sont des extensions.
  </p></div>

## Voir aussi { id="id-1.9.3.12.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER"><span class="refentrytitle">DROP FOREIGN DATA WRAPPER</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterextension.html" title="ALTER EXTENSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER EXTENSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterforeigndatawrapper.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE">ALTER FOREIGN TABLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-alterforeigndatawrapper.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_foreign_data_wrapper.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
