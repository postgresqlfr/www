---
title: "ALTER TEXT SEARCH DICTIONARY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TEXT SEARCH DICTIONARY</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertsdictionary.html">18</a> / <strong>17</strong> / <a href="../16/sql-altertsdictionary.html">16</a> / <a href="../15/sql-altertsdictionary.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TEXT SEARCH CONFIGURATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-altertsdictionary.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertsparser.html" title="ALTER TEXT SEARCH PARSER">ALTER TEXT SEARCH PARSER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERTSDICTIONARY"></a><div class="titlepage"></div><a id="id-1.9.3.38.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TEXT SEARCH DICTIONARY</span>

<div class="pgContent"><p>ALTER TEXT SEARCH DICTIONARY — modifier la définition d'un dictionnaire de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> (
    <em class="replaceable"><code>option</code></em> [ = <em class="replaceable"><code>valeur</code></em> ] [, ... ]
)
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.38.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TEXT SEARCH DICTIONARY</code> modifie la définition d'un
   dictionnaire de recherche plein texte. Vous pouvez modifier les options
   spécifiques au modèle d'un dictionnaire. Vous pouvez aussi modifier le nom du
   dictionnaire et son propriétaire.
  </p><p>
   Vous devez être superutilisateur pour utiliser <code class="command">ALTER TEXT SEARCH
   DICTIONARY</code>.
  </p></div>

## Paramètres { id="id-1.9.3.38.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du dictionnaire de recherche plein texte (pouvant être qualifié du
      schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>option</code></em></span></dt><dd><p>
      Le nom d'une option, spécifique au modèle, à configurer pour ce
      dictionnaire.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      La nouvelle valeur à utiliser pour une option spécifique au modèle.  Si le
      signe égal et la valeur sont omises, alors toute valeur précédente de
      cette option est supprimée du dictionnaire, permettant ainsi l'utilisation
      de la valeur par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du dictionnaire de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du dictionnaire de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma du dictionnaire de recherche plein texte.
     </p></dd></dl></div><p>
   Les options spécifiques au modèle peuvent apparaître dans n'importe quel
   ordre.
  </p></div>

## Exemples { id="id-1.9.3.38.7" }

<div class="pgContent"><p>
   La commande exemple suivante modifie la liste des mots d'arrêt par un
   dictionnaire basé sur Snowball. Les autres paramètres restent inchangés.
  </p></div>

```sql
ALTER TEXT SEARCH DICTIONARY mon_dico ( StopWords = nouveaurusse );
  
```

<div class="pgContent"><p>
   La commande exemple suivante modifie la langue par le hollandais et supprime
   complètement l'option des mots d'arrêt.
  </p></div>

```sql
ALTER TEXT SEARCH DICTIONARY mon_dico ( language = dutch, StopWords );
  
```

<div class="pgContent"><p>
   La commande exemple suivante <span class="quote">« <span class="quote">met à jour</span> »</span> la définition du
   dictionnaire sans rien modifier.

   </p></div>

```sql
ALTER TEXT SEARCH DICTIONARY mon_dico ( dummy );
   
```

<div class="pgContent"><p>

   (Ceci fonctionne parce que le code de suppression de l'option ne se plaint
   pas s'il n'y a pas d'options.) Cette astuce est utile lors de la modification
   des fichiers de configuration pour le dictionnaire : la commande
   <code class="command">ALTER</code> forcera les sessions existantes à relire les
   fichiers de configuration, ce qu'elles ne feraient jamais si elles les
   avaient déjà lus.
  </p></div>

## Compatibilité { id="id-1.9.3.38.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER TEXT SEARCH DICTIONARY</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.38.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtsdictionary.html" title="CREATE TEXT SEARCH DICTIONARY"><span class="refentrytitle">CREATE TEXT SEARCH DICTIONARY</span></a>, <a class="xref" href="sql-droptsdictionary.html" title="DROP TEXT SEARCH DICTIONARY"><span class="refentrytitle">DROP TEXT SEARCH DICTIONARY</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TEXT SEARCH CONFIGURATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-altertsdictionary.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertsparser.html" title="ALTER TEXT SEARCH PARSER">ALTER TEXT SEARCH PARSER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-altertsdictionary.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_tsdictionary.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
