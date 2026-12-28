---
title: "11.3. Index multicolonnes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index multicolonnes</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/indexes-multicolumn.html">17</a> / <a href="../16/indexes-multicolumn.html">16</a> / <a href="../15/indexes-multicolumn.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexes-types.html" title="11.2. Types d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.2. Types d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/indexes-multicolumn.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-ordering.html" title="11.4. Index et ORDER BY">11.4. Index et ORDER BY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.3\. Index multicolonnes { id="INDEXES-MULTICOLUMN" }

<div class="pgContent"><a id="id-1.5.10.6.2" class="indexterm"></a><p>
   Un index peut porter sur plusieurs colonnes d'une table. Soit, par exemple,
   une table de la forme :
   </p></div>

```sql
CREATE TABLE test2 (
  majeur int,
  mineur int,
  nom varchar
);
```

<div class="pgContent"><p>
   (cas d'un utilisateur gardant son répertoire
   <code class="filename">/dev</code> dans une base de données...)
   et que des requêtes comme :
</p></div>

```sql
SELECT nom FROM test2 WHERE majeur = constante AND mineur = constante;
```

<div class="pgContent"><p>
   sont fréquemment exécutées. Il peut alors être souhaitable de définir un
   index qui porte sur les deux colonnes
   <code class="structfield">majeur</code> et
   <code class="structfield">mineur</code>. Ainsi :
</p></div>

```sql
CREATE INDEX test2_mm_idx ON test2 (majeur, mineur);
```

<div class="pgContent"><p>
  </p><p>
   Actuellement, seuls les types d'index B-tree, GiST, GIN et BRIN supportent
   les index multicolonnes. Qu'il puisse y avoir plusieurs colonnes clés est
   indépendant de si les colonnes <code class="literal">INCLUDE</code> peuvent être
   ajoutées à l'index. Les index peuvent avoir jusqu'à 32 colonnes en
   incluant les colonnes <code class="literal">INCLUDE</code>. Cette limite peut être
   modifiée à la compilation de <span class="productname">PostgreSQL</span>. Voir
   le fichier <code class="filename">pg_config_manual.h</code>.
  </p><p>
   Un index B-tree multicolonne peut être utilisé avec des conditions de
   requêtes impliquant un sous-ensemble quelconque de colonnes de l'index.
   L'index est toutefois plus efficace lorsqu'il y a des contraintes sur les
   premières colonnes (celles de gauche). La règle exacte est la suivante :
   les contraintes d'égalité sur les premières colonnes, et toute contrainte
   d'inégalité sur la première colonne qui ne possède pas de contrainte d'égalité
   est utilisée pour limiter la partie parcourue de l'index. Les contraintes sur
   les colonnes à droite de ces colonnes sont vérifiées dans l'index donc elles
   éviteront toujours à perdre du temps à visiter la table, mais elles ne
   réduiront pas nécessairement la partie de l'index qui doit être visitée. Si un
   parcours d'index B-tree peut appliquer l'optimisation <span class="foreignphrase"><em class="foreignphrase">skip
   scan</em></span> de manière efficace, il appliquera toutes les contraintes
   de colonne lors de la navigation au travers de l'index via des recherches
   répétées d'index. Ceci peut réduire la partie à lire de l'index, même si une
   ou plusieurs colonnes (avant la colonne d'index la moins significative pour le
   prédicat de la requête) manque une contrainte d'égalité standard.
   L'optimisation <span class="foreignphrase"><em class="foreignphrase">skip scan</em></span> fonctionne en générant
   une contrainte interne d'égalité dynamique, qui correspond à toutes les
   valeurs possibles dans une colonne d'index (uniquement pour une colonne à qui
   il manque une contrainte d'égalité venant du prédicat de la requête, et
   seulement quand la contrainte générée peut être utilisée avec une constrainte
   de colonne ultérieure du prédicat de requête).
  </p><p>
   Par exemple, étant donné un index sur <code class="literal">(x, y)</code>, et une
   condition de requête <code class="literal">WHERE y = 7700</code>, un parcours d'index
   B-tree pourrait être capable d'appliquer l'optimisation <span class="foreignphrase"><em class="foreignphrase">skip
   scan</em></span>. Ceci survient généralement quand l'optimiseur de
   requête s'attend à ce que des recherches répétées de <code class="literal">WHERE x = N AND
   y = 7700</code> pour chaque valeur possible de <code class="literal">N</code> (ou
   pour chaque valeur de <code class="literal">x</code> qui est réellement enregistrée
   dans l'index) soient l'approche la plus rapides, étant donné les index
   disponibles sur la table. Cette approche est généralement réalisée uniquement
   s'il y a peu de valeurs <code class="literal">x</code> au point que l'optimiseur
   s'attend à ce que le parcours ignore une majeure partie de l'index (parce que
   la plupart des blocs feuilles ne peut pas contenir les lignes intéressantes).
   S'il existe plus de valeurs <code class="literal">x</code> distinctes, alors l'index
   complet devra être parcouru, donc dans la plupart des cas, l'optimiseur
   préférera un parcours séquentiel de la table, plutôt que d'utiliser l'index.
  </p><p>
   L'optimisation <span class="foreignphrase"><em class="foreignphrase">skip scan</em></span> peut aussi êre
   appliquée de façon sélective, lors des parcours de B-tree qui ont au moins
   quelques contraintes utiles provenant du prédicat de la requête.
  </p><p>
   Par exemple, avec un index sur <code class="literal">(a, b, c)</code> et une condition
   de requête <code class="literal">WHERE a = 5 AND b &gt;= 42 AND c &lt; 77</code>,
   l'index pourraît être parcouru de la première entrée avec
   <code class="literal">a</code> = 5 et <code class="literal">b</code> = 42 jusqu'à la dernière
   entrée avec <code class="literal">a</code> = 5. Les entrées d'index avec
   <code class="literal">c</code> &gt;= 77 n'auront jamais besoin d'être filtrées au
   niveau de latable, mais il pourrait être profitable de les ignorer dans
   l'index. Lorsque l'optimisation <span class="foreignphrase"><em class="foreignphrase">skip scan</em></span> est
   utilisée, le parcours commence une nouvelle recherche dans l'index à la fin
   du groupe <code class="literal">a</code> = 5 et <code class="literal">b</code> = N (c'est-à-dire
   de la position dans l'index où la première ligne <code class="literal">a = 5 AND b = N AND
   c &gt;= 77</code> apparaît), jusqu'au début du prochain groupe identique
   (c'est-à-dire la position dans l'index où la première ligne <code class="literal">a = 5
   AND b = N + 1</code> apparaît).
  </p><p>
   Un index GiST multicolonne peut être utilisé avec des conditions de
   requête qui impliquent un sous-ensemble quelconque de colonnes de l'index. Les
   conditions sur des colonnes supplémentaires restreignent les entrées renvoyées
   par l'index, mais la condition sur la première colonne est la plus importante
   pour déterminer la part de l'index parcourue. Un index GiST est
   relativement inefficace si sa première colonne n'a que quelques valeurs
   distinctes, même s'il y a beaucoup de valeurs distinctes dans les colonnes
   supplémentaires.
  </p><p>
   Un index multicolonne GIN peut être utilisé avec des conditions de requête
   qui impliquent tout sous-ensemble des colonnes de l'index. Contrairement à
   B-tree ou GiST, la qualité de la recherche dans l'index est identique quelles que
   soient les colonnes de l'index que la requête utilise.
  </p><p>
   Un index BRIN multicolonne peut être utilisé avec des conditions dans la
   requête qui impliquent tout sous-ensemble de colonnes dans l'index. Comme
   GIN et contrairement à B-tree ou GiST, l'efficacité de la recherche par
   l'index est la même quelles que soient les colonnes utilisées dans les conditions
   de la requête. La seule raison d'avoir plusieurs index BRIN au lieu d'un
   index BRIN multicolonne sur une table est d'avoir un paramétrage de
   stockage <code class="literal">pages_per_range</code> différent.
  </p><p>
   Chaque colonne doit évidemment être utilisée avec des opérateurs appropriés
   au type de l'index ; les clauses qui impliquent d'autres opérateurs ne
   sont pas prises en compte.
  </p><p>
   Il est préférable d'utiliser les index multicolonnes avec parcimonie. Dans la
   plupart des cas, un index sur une seule colonne est suffisant et préserve
   espace et temps. Les index de plus de trois colonnes risquent fort
   d'être inefficaces, sauf si l'utilisation de cette table est extrêmement
   stylisée. Voir aussi la <a class="xref" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples">Section 11.5</a> et
   <a class="xref" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants">Section 11.9</a> pour les
   discussions sur les mérites des différentes configurations d'index.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexes-types.html" title="11.2. Types d&#x27;index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.2. Types d&#x27;index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/indexes-multicolumn.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-ordering.html" title="11.4. Index et ORDER BY">11.4. Index et ORDER BY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/indexes-multicolumn.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indices.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
