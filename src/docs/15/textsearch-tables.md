---
title: "12.2. Tables et index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Tables et index</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-tables.html">18</a> / <a href="../17/textsearch-tables.html">17</a> / <a href="../16/textsearch-tables.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch-intro.html" title="12.1. Introduction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.1. Introduction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/textsearch-tables.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-controls.html" title="12.3. Contrôler la recherche plein texte">12.3. Contrôler la recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.2\. Tables et index { id="TEXTSEARCH-TABLES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="textsearch-tables.html#TEXTSEARCH-TABLES-SEARCH">12.2.1. Rechercher dans une table</a></span></dt><dt><span class="sect2"><a href="textsearch-tables.html#TEXTSEARCH-TABLES-INDEX">12.2.2. Créer des index</a></span></dt></dl></div><p>
   Les exemples de la section précédente illustrent la correspondance plein
   texte en utilisant des chaînes simples. Cette section montre comment
   rechercher les données de la table, parfois en utilisant des index.
  </p></div>

### 12\.2\.1\. Rechercher dans une table { id="TEXTSEARCH-TABLES-SEARCH" }

<div class="pgContent"><p>
    Il est possible de faire des recherches plein texte sans index. Une requête
    qui ne fait qu'afficher le champ <code class="structname">title</code> de chaque
    ligne contenant le mot <code class="literal">friend</code> dans son champ
    <code class="structfield">body</code> ressemble à ceci :

    </p></div>

```sql
SELECT title
FROM pgweb
WHERE to_tsvector('english', body) @@ to_tsquery('english', 'friend');
    
```

<div class="pgContent"><p>

    Cela trouve aussi les mots relatifs comme <code class="literal">friends</code>
    et <code class="literal">friendly</code>, car ils ont tous la même racine, le même
    lexème normalisé.
   </p><p>
    La requête ci-dessus spécifie que la configuration
    <code class="literal">english</code> doit être utilisée pour analyser et normaliser
    les chaînes. Nous pouvons aussi omettre les paramètres de
    configuration :

    </p></div>

```sql
SELECT title
FROM pgweb
WHERE to_tsvector(body) @@ to_tsquery('friend');
    
```

<div class="pgContent"><p>

    Cette requête utilisera l'ensemble de configuration indiqué par <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TEXT-SEARCH-CONFIG">default_text_search_config</a>.
   </p><p>
    Un exemple plus complexe est de sélectionner les dix documents les plus
    récents qui contiennent les mots <code class="literal">create</code> et
    <code class="literal">table</code> dans les champs <code class="structname">title</code> ou
    <code class="structname">body</code> :

    </p></div>

```sql
SELECT title
FROM pgweb
WHERE to_tsvector(title || ' ' || body) @@ to_tsquery('create & table')
ORDER BY last_mod_date DESC LIMIT 10;
    
```

<div class="pgContent"><p>

    Pour plus de clarté, nous omettons les appels à la fonction
    <code class="function">coalesce</code> qui est nécessaire pour rechercher les lignes
    contenant <code class="literal">NULL</code> dans un des deux champs.
   </p><p>
    Bien que ces requêtes fonctionnent sans index, la plupart des applications
    trouvent cette approche trop lente, sauf peut-être pour des recherches
    occasionnelles. Une utilisation pratique de la recherche plein texte réclame
    habituellement la création d'un index.
   </p></div>

### 12\.2\.2\. Créer des index { id="TEXTSEARCH-TABLES-INDEX" }

<div class="pgContent"><p>
    Nous pouvons créer un index <acronym class="acronym">GIN</acronym> (<a class="xref" href="textsearch-indexes.html" title="12.9. Types d'index préférés pour la recherche plein texte">Section 12.9</a>) pour accélérer les recherches plein
    texte :

    </p></div>

```sql
CREATE INDEX pgweb_idx ON pgweb USING GIN(to_tsvector('english', body));
    
```

<div class="pgContent"><p>

    Notez que la version à deux arguments de <code class="function">to_tsvector</code>
    est utilisée. Seules les fonctions de recherche plein texte qui spécifient
    un nom de configuration peuvent être utilisées dans les index sur des
    expressions
    (<a class="xref" href="indexes-expressional.html" title="11.7. Index d'expressions">Section 11.7</a>). Ceci est dû au fait que le contenu
    de l'index ne doit pas être affecté par <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TEXT-SEARCH-CONFIG">default_text_search_config</a>. Dans le cas contraire, le
    contenu de l'index peut devenir incohérent parce que différentes entrées
    pourraient contenir des <code class="type">tsvector</code> créés avec différentes
    configurations de recherche plein texte et qu'il ne serait plus possible de
    deviner à quelle configuration fait référence une entrée. Il serait
    impossible de sauvegarder et restaurer correctement un tel index.
   </p><p>
    Comme la version à deux arguments de <code class="function">to_tsvector</code> a
    été utilisée dans l'index ci-dessus, seule une référence de la requête
    qui utilise la version à deux arguments de <code class="function">to_tsvector</code>
    avec le même nom de configuration utilise cet index. C'est-à-dire que
    <code class="literal">WHERE to_tsvector('english', body) @@ 'a &amp; b'</code> peut
    utiliser l'index, mais <code class="literal">WHERE to_tsvector(body) @@ 'a &amp; b'</code>
    ne le peut pas. Ceci nous assure qu'un index est seulement utilisé avec la
    même configuration que celle utilisée pour créer les entrées de l'index.
   </p><p>
    Il est possible de configurer des index avec des expressions plus complexes
    où le nom de la configuration est indiqué dans une autre colonne. Par
    exemple :

    </p></div>

```sql
CREATE INDEX pgweb_idx ON pgweb USING GIN(to_tsvector(config_name, body));
    
```

<div class="pgContent"><p>

    où <code class="literal">config_name</code> est une colonne de la table
    <code class="literal">pgweb</code>. Ceci permet l'utilisation de configurations
    mixtes dans le même index tout en enregistrant la configuration utilisée
    pour chaque entrée d'index. Ceci est utile dans le cas d'une bibliothèque
    de documents dans différentes langues. Encore une fois, les requêtes
    voulant utiliser l'index doivent être écrites pour correspondre à
    l'index, donc
    <code class="literal">WHERE to_tsvector(config_name, body) @@ 'a &amp; b'</code>.
   </p><p>
    Les index peuvent même concaténer des colonnes :

    </p></div>

```sql
CREATE INDEX pgweb_idx ON pgweb USING GIN(to_tsvector('english', title || ' ' || body));
    
```

<div class="pgContent"><p>
   </p><p>
    Une autre approche revient à créer une colonne <code class="type">tsvector</code>
    séparée pour contenir le résultat de <code class="function">to_tsvector</code>.
    Pour garder cette colonne automatiquement à jour par rapport à la source,
    on peut utiliser une colonne générée stockée. Cet
    exemple est une concaténation de <code class="literal">title</code> et
    <code class="literal">body</code>, en utilisant <code class="function">coalesce</code> pour
    s'assurer qu'un champ est toujours indexé même si l'autre vaut
    <code class="literal">NULL</code> :

    </p></div>

```sql
ALTER TABLE pgweb
    ADD COLUMN textsearchable_index_col tsvector
               GENERATED ALWAYS AS (to_tsvector('english', coalesce(title, '') || ' ' || coalesce(body, ''))) STORED;
    
```

<div class="pgContent"><p>

    Puis nous créons un index <acronym class="acronym">GIN</acronym> pour accélérer la
    recherche :

    </p></div>

```sql
CREATE INDEX textsearch_idx ON pgweb USING GIN(textsearchable_index_col);
    
```

<div class="pgContent"><p>

    Maintenant, nous sommes prêts pour des recherches plein texte rapides :

    </p></div>

```sql
SELECT title
FROM pgweb
WHERE textsearchable_index_col @@ to_tsquery('create & table')
ORDER BY last_mod_date DESC
LIMIT 10;
    
```

<div class="pgContent"><p>
   </p><p>
    Un avantage de l'approche de la colonne séparée sur un index par
    expression est qu'il n'est pas nécessaire de spécifier explicitement la
    configuration de recherche plein texte dans les requêtes pour utiliser
    l'index. Comme indiqué dans l'exemple ci-dessus, la requête peut dépendre
    de <code class="varname">default_text_search_config</code>. Un autre avantage est que
    les recherches seront plus rapides, car il n'est plus nécessaire de refaire
    des appels à <code class="function">to_tsvector</code> pour vérifier la
    correspondance de l'index. (Ceci est plus important lors de l'utilisation
    d'un index GiST par rapport à un index GIN ; voir la <a class="xref" href="textsearch-indexes.html" title="12.9. Types d'index préférés pour la recherche plein texte">Section 12.9</a>.)
    Néanmoins, l'approche de l'index par expression est plus simple à
    configurer et elle réclame moins d'espace disque, car la représentation
    <code class="type">tsvector</code> n'est pas réellement stockée.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch-intro.html" title="12.1. Introduction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.1. Introduction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/textsearch-tables.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-controls.html" title="12.3. Contrôler la recherche plein texte">12.3. Contrôler la recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/textsearch-tables.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
