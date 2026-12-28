---
title: "29.5. Listes de colonnes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Listes de colonnes</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-col-lists.html">17</a> / <a href="../16/logical-replication-col-lists.html">16</a> / <a href="../15/logical-replication-col-lists.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.4. Filtres de lignes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-col-lists.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-gencols.html" title="29.6. Réplication d&#x27;une colonne générée">29.6. Réplication d&#x27;une colonne générée <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.5\. Listes de colonnes { id="LOGICAL-REPLICATION-COL-LISTS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-col-lists.html#LOGICAL-REPLICATION-COL-LIST-EXAMPLES">29.5.1. Exemples</a></span></dt></dl></div><p>
   Chaque publication peut indiquer en option aux abonnés les colonnes à
   répliquer pour chaque table. La table du côté abonné doit avoir au moins
   toutes les colonnes publiées. Si aucune liste de colonnes n'est indiquée,
   alors toutes les colonnes du côté du publieur sont répliquées. Voir <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a> pour les détails sur la syntaxe.
  </p><p>
   Le choix des colonnes peut être basé sur des raisons de comportement ou de
   performance. Néanmoins, ne vous basez pas sur cette fonctionnalité pour de la
   sécurité : un abonné mal intentionné est capable d'obtenir des données
   des colonnes qui ne sont pas spécifiquement publiées. D'un point de vue
   sécurité, des protections peuvent être mises en place du côté du publieur.
  </p><p>
   Si aucune liste de colonne n'est indiquée, toutes les colonnes ajoutées
   ultérieurement à la table sont automatiquement répliquées. Cela signifie
   qu'avoir une
   liste de colonnes qui nomme toutes les colonnes n'aboutit pas au même
   comportement que ne pas avoir de liste de colonnes.
  </p><p>
   Une liste de colonnes peut contenir seulement des références de colonnes.
   L'ordre des colonnes dans la liste n'est pas préservé.
  </p><p>
   Les colonnes générées peuvent aussi être indiquées dans une liste de
   colonnes. Ceci permet aux colonnes générées d'être publiées, quelque soit
   le paramètre de publication
   <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-GENERATED-COLUMNS">
   <code class="literal">publish_generated_columns</code></a>. Voir
   <a class="xref" href="logical-replication-gencols.html" title="29.6. Réplication d'une colonne générée">Section 29.6</a> pour les détails.
  </p><p>
   Préciser une liste de colonnes n'est pas possible quand la publication publie
   aussi toutes les tables d'un schéma (clause <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA"><code class="literal">FOR TABLES IN
   SCHEMA</code></a>).
  </p><p>
   Pour les tables partitionnées, le paramètre de publication <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-VIA-PARTITION-ROOT"><code class="literal">publish_via_partition_root</code></a>
   détermine quel liste de
   colonnes utiliser. Si <code class="literal">publish_via_partition_root</code> vaut
   <code class="literal">true</code>, la liste de colonnes utilisée est celle de la table
   partitionnée. Sinon, si <code class="literal">publish_via_partition_root</code> vaut
   <code class="literal">false</code> (valeur par défaut), la liste de colonnes utilisée
   est celle de la partition concernée.
  </p><p>
   Si une publication publie des opérations <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code>, toute liste de colonnes doit inclure les colonnes
   d'identité de réplica de la table (voir <a class="xref" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="literal">REPLICA IDENTITY</code></a>). Si une publication publie
   seulement des opérations <code class="command">INSERT</code>, alors la liste de
   colonnes peut omettre les colonnes d'identité de réplica.
  </p><p>
   Les listes de colonnes n'ont pas d'effet sur la commande
   <code class="literal">TRUNCATE</code>.
  </p><p>
   Lors de la synchronisation initiale des données, seules les colonnes publiées
   sont copiées. Néanmoins, si l'abonné est d'une version antérieure à la 15,
   alors toutes les colonnes dans la table sont copiées lors de la
   synchronisation initiale des données, ignorant en cela les liste de colonnes.
   Si l'abonné a une version antérieure à la 18, alors la synchronisation
   initiale de table ne copiera pas les colonnes générées même si elles sont
   définies sur le publieur.
  </p><div class="warning" id="LOGICAL-REPLICATION-COL-LIST-COMBINING"><h3 class="title">Attention : Combiner des listes de plusieurs publications</h3><p>
    Actuellement, il n'est pas possible qu'une souscription soit entreprise
    auprès de plusieurs publications quand la même table a été publiée avec des
    listes de colonnes différentes. <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>
    interdit la création de telles souscriptions mais il est toujours possible
    d'arriver dans cette situation par l'ajout ou la modification de listes de
    colonnes du côté publication une fois que la souscription a été créée.
   </p><p>
    Ceci signifie que la modification de liste de colonnes sur les publications
    déjà souscrites peut amener à des erreurs du côté souscripteur.
   </p><p>
    Si ce problème affecte une souscription, la seule façon de reprendre la
    réplication est d'ajuster une des listes de colonnes côté publication pour
    que les listes correspondent ; puis soit de créer de nouveau la
    souscription, soit utiliser <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-SETADDDROP-PUBLICATION">
    <code class="literal">ALTER SUBSCRIPTION ... DROP PUBLICATION</code></a> pour supprimer
    une des publications problématiques et l'ajouter de nouveau après.
   </p></div></div>

### 29\.5\.1\. Exemples { id="LOGICAL-REPLICATION-COL-LIST-EXAMPLES" }

<div class="pgContent"><p>
    Créer une table <code class="literal">t1</code> à utiliser dans l'exemple suivant.
</p></div>

```sql
/* pub # */ CREATE TABLE t1(id int, a text, b text, c text, d text, e text, PRIMARY KEY(id));
```

<div class="pgContent"><p>
    Créer une publication <code class="literal">p1</code>. Une liste de colonnes est
    définie pour la table <code class="literal">t1</code> pour réduire le nombre de
    colonnes qui seront répliquées. Notez que l'ordre des noms de colonnes dans
    la liste de colonnes n'a pas d'importance.
</p></div>

```sql
/* pub # */ CREATE PUBLICATION p1 FOR TABLE t1 (id, b, a, d);
```

<div class="pgContent"><p>
     <code class="literal">psql</code> peut être utilisé pour afficher les listes de
     colonnes (si définies) pour chaque publication.
</p></div>

```sql
/* pub # */ \dRp+
                                         Publication p1
  Owner   | All tables | Inserts | Updates | Deletes | Truncates | Generated columns | Via root
----------+------------+---------+---------+---------+-----------+-------------------+----------
 postgres | f          | t       | t       | t       | t         | none              | f
Tables:
    "public.t1" (id, a, b, d)
```

<div class="pgContent"><p>
     <code class="literal">psql</code> peut être utilisé pour afficher les listes de
     colonnes (si définies) pour chaque table.
</p></div>

```sql
/* pub # */ \d t1
                 Table "public.t1"
 Column |  Type   | Collation | Nullable | Default
--------+---------+-----------+----------+---------
 id     | integer |           | not null |
 a      | text    |           |          |
 b      | text    |           |          |
 c      | text    |           |          |
 d      | text    |           |          |
 e      | text    |           |          |
Indexes:
    "t1_pkey" PRIMARY KEY, btree (id)
Publications:
    "p1" (id, a, b, d)
```

<div class="pgContent"><p>
     Sur le nœud abonné, créer une table <code class="literal">t1</code> qui maintenant a
     seulement besoin d'un sous-ensemble des colonnes qui sont sur la table côté
     publieur <code class="literal">t1</code>, et crée aussi l'abonnement
     <code class="literal">s1</code> qui cible la publication <code class="literal">p1</code>.
</p></div>

```sql
/* sub # */ CREATE TABLE t1(id int, b text, a text, d text, PRIMARY KEY(id));
/* sub # */ CREATE SUBSCRIPTION s1
/* sub - */ CONNECTION 'host=localhost dbname=test_pub application_name=s1'
/* sub - */ PUBLICATION p1;
```

<div class="pgContent"><p>
     Sur le nœud publieur, insérer quelques lignes dans la table
     <code class="literal">t1</code>.
</p></div>

```sql
/* pub # */ INSERT INTO t1 VALUES(1, 'a-1', 'b-1', 'c-1', 'd-1', 'e-1');
/* pub # */ INSERT INTO t1 VALUES(2, 'a-2', 'b-2', 'c-2', 'd-2', 'e-2');
/* pub # */ INSERT INTO t1 VALUES(3, 'a-3', 'b-3', 'c-3', 'd-3', 'e-3');
/* pub # */ SELECT * FROM t1 ORDER BY id;
 id |  a  |  b  |  c  |  d  |  e
----+-----+-----+-----+-----+-----
  1 | a-1 | b-1 | c-1 | d-1 | e-1
  2 | a-2 | b-2 | c-2 | d-2 | e-2
  3 | a-3 | b-3 | c-3 | d-3 | e-3
(3 rows)
```

<div class="pgContent"><p>
     Seules les données de la liste de colonnes de la publication
     <code class="literal">p1</code> sont répliquées.
</p></div>

```sql
/* sub # */ SELECT * FROM t1 ORDER BY id;
 id |  b  |  a  |  d
----+-----+-----+-----
  1 | b-1 | a-1 | d-1
  2 | b-2 | a-2 | d-2
  3 | b-3 | a-3 | d-3
(3 rows)
```

<div class="pgContent"><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.4. Filtres de lignes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-col-lists.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-gencols.html" title="29.6. Réplication d&#x27;une colonne générée">29.6. Réplication d&#x27;une colonne générée <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/logical-replication-col-lists.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
