---
title: "F.18. intagg -- agrégateur et énumérateur d'entiers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">intagg  --  agrégateur et énumérateur d'entiers</span><div class="supported-versions">Supported Versions: <a href="../18/intagg.html">18</a> / <strong>17</strong> / <a href="../16/intagg.html">16</a> / <a href="../15/intagg.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="hstore.html" title="F.17. hstore  --  type de données clé/valeur hstore"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.17. hstore  --  type de données clé/valeur hstore</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/intagg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="intarray.html" title="F.19. intarray  --  manipuler des tableaux d&#x27;entiers">F.19. intarray  --  manipuler des tableaux d&#x27;entiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.18\. intagg \-\- agrégateur et énumérateur d'entiers { id="INTAGG" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="intagg.html#INTAGG-FUNCTIONS">F.18.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="intagg.html#INTAGG-SAMPLES">F.18.2. Exemples d'utilisation</a></span></dt></dl></div><a id="id-1.11.7.29.2" class="indexterm"></a><p>
  Le module <code class="filename">intagg</code> fournit un
  agrégateur d'entiers et un énumérateur. <code class="filename">intagg</code> est
  maintenant obsolète car il existe des fonctions natives qui fournissent
  les mêmes fonctionnalités et au-delà. Néanmoins, le module est toujours disponible
  pour la compatibilité et utilise ces fonctions natives.
 </p></div>

### F\.18\.1\. Fonctions { id="INTAGG-FUNCTIONS" }

<div class="pgContent"><a id="id-1.11.7.29.4.2" class="indexterm"></a><a id="id-1.11.7.29.4.3" class="indexterm"></a><p>
   L'agrégateur est une fonction d'agrégat
   <code class="function">int_array_aggregate(integer)</code> qui produit un tableau
   d'entiers contenant exactement les entiers fournis en argument.
   Cette fonction appelle <code class="function">array_agg</code>, qui fait la
   même chose pour n'importe quel type de tableau.
  </p><a id="id-1.11.7.29.4.5" class="indexterm"></a><p>
   L'énumérateur est une fonction
   <code class="function">int_array_enum(integer[])</code> qui renvoie
   <code class="type">setof integer</code>. C'est essentiellement une opération inverse de
   l'agrégateur : elle développe un tableau d'entiers en un ensemble de
   lignes. Cette fonction utilise <code class="function">unnest</code>, qui fait la
   même chose pour n'importe quel type de tableau.
  </p></div>

### F\.18\.2\. Exemples d'utilisation { id="INTAGG-SAMPLES" }

<div class="pgContent"><p>
   Un grand nombre de bases de données utilisent la notion de table
   <span class="quote">« <span class="quote">plusieurs-à-plusieurs</span> »</span> (<span class="foreignphrase"><em class="foreignphrase">many to
   many</em></span>). Ce type de table
   se trouve habituellement entre deux tables indexées, par exemple :
  </p></div>

```sql
CREATE TABLE left_table  (id INT PRIMARY KEY, ...);
CREATE TABLE right_table (id INT PRIMARY KEY, ...);
CREATE TABLE many_to_many(id_left  INT REFERENCES left_table,
                          id_right INT REFERENCES right_table);
  
```

<div class="pgContent"><p>
   C'est habituellement utilisé de cette façon :
  </p></div>

```sql
SELECT right_table.*
FROM right_table JOIN many_to_many ON (right_table.id = many_to_many.id_right)
WHERE many_to_many.id_left = item;
  
```

<div class="pgContent"><p>
   Cela renverra tous les éléments de la table de droite pour un enregistrement
   donné de la table de gauche. C'est une construction très courante en SQL.
  </p><p>
   Cette méthode devient complexe lorsqu'il existe de nombreuses entrées dans la
   table <code class="structname">many_to_many</code>. Souvent, une jointure
   de ce type résulte en un parcours d'index et une récupération de chaque
   enregistrement de la table de droite pour une entrée de la table de gauche.
   Sur un système très dynamique, il n'y a pas grand-chose à faire. Au contraire,
   lorsqu'une partie des données est statique, une table de résumé peut être
   créée par agrégation.
  </p></div>

```sql
CREATE TABLE summary AS
  SELECT id_left, int_array_aggregate(id_right) AS rights
  FROM many_to_many
  GROUP BY id_left;
  
```

<div class="pgContent"><p>
   Ceci crée une table avec une ligne par élément gauche et un tableau d'éléments
   droits. Sans un moyen d'utiliser ce tableau, c'est à peu près
   inutilisable, d'où l'énumérateur.
  </p><p>
   Exemple :
  </p></div>

```sql
SELECT id_left, int_array_enum(rights) FROM summary WHERE id_left = item;
  
```

<div class="pgContent"><p>
   La requête ci-dessus, qui utilise <code class="function">int_array_enum</code>, produit les mêmes résultats
   que celle-ci :
  </p></div>

```sql
SELECT id_left, id_right FROM many_to_many WHERE id_left = item;
  
```

<div class="pgContent"><p>
   Ici la requête sur la table de résumé
   ne récupère qu'une ligne de la table alors que la requête directe à
   <code class="structname">many_to_many</code> doit faire un parcours d'index et
   récupérer une ligne par enregistrement.
  </p><p>
   Sur une instance, un <code class="command">EXPLAIN</code> a montré qu'une requête avec
   un coût de 8488 a été réduite à un coût de 329. La requête
   originale était une jointure impliquant la table
   <code class="structname">many_to_many</code>, remplacée par :
  </p></div>

```sql
SELECT id_right, count(id_right) FROM
  ( SELECT id_left, int_array_enum(rights) AS id_right
    FROM summary
    JOIN (SELECT id FROM left_table
          WHERE id = item) AS lefts
    ON (summary.id_left = lefts.id)
   ) AS list
  GROUP BY id_right
  ORDER BY count DESC;
  
```

<div class="pgContent"><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="hstore.html" title="F.17. hstore  --  type de données clé/valeur hstore"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.17. hstore  --  type de données clé/valeur hstore</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/intagg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="intarray.html" title="F.19. intarray  --  manipuler des tableaux d&#x27;entiers">F.19. intarray  --  manipuler des tableaux d&#x27;entiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/intagg.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/intagg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
