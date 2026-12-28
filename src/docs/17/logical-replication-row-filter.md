---
title: "29.4. Filtres de lignes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Filtres de lignes</span><div class="supported-versions">Supported Versions: <a href="../18/logical-replication-row-filter.html">18</a> / <strong>17</strong> / <a href="../16/logical-replication-row-filter.html">16</a> / <a href="../15/logical-replication-row-filter.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication-failover.html" title="29.3. Failover en réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.3. Failover en réplication logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/logical-replication-row-filter.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes">29.5. Listes de colonnes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.4\. Filtres de lignes { id="LOGICAL-REPLICATION-ROW-FILTER" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-RULES">29.4.1. Règles des filtres de lignes</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-RESTRICTIONS">29.4.2. Restrictions de l'expression</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-TRANSFORMATIONS">29.4.3. Transformations d'un UPDATE</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-PARTITIONED-TABLE">29.4.4. Tables partitionnées</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-INITIAL-DATA-SYNC">29.4.5. Synchronisation initiale des données</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-COMBINING">29.4.6. Combiner plusieurs filtres de lignes</a></span></dt><dt><span class="sect2"><a href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-EXAMPLES">29.4.7. Exemples</a></span></dt></dl></div><p>
   Par défaut, toutes les données de toutes les tables publiées seront
   répliquées aux abonnés appropriés. Les données répliquées peuvent être
   réduites en utilisant un <em class="firstterm">filtre de lignes</em>. Un
   utilisateur pourrait choisir d'utiliser des filtres de lignes pour des
   raisons de comportement, de sécurité ou de performance. Si une table publiée
   configure un filtre de lignes, une ligne est répliquée seulement si ses
   données satisfont l'expression du filtre de lignes. Cela permet à un ensemble
   de tables d'être répliquées partiellement. Le filtre de lignes est défini par
   table. Utilisez une clause <code class="literal">WHERE</code> après le nom de la table
   pour chaque table publiée dont les données doivent être filtrées. La clause
   <code class="literal">WHERE</code> doit être entourée de parenthèses. Voir <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a> pour les détails.
  </p></div>

### 29\.4\.1\. Règles des filtres de lignes { id="LOGICAL-REPLICATION-ROW-FILTER-RULES" }

<div class="pgContent"><p>
    Les filtres de lignes sont appliqués <span class="emphasis"><em>avant</em></span> de publier
    les changements. Si le filtre de ligne est évalué à <code class="literal">false</code>
    ou <code class="literal">NULL</code>, alors la ligne n'est pas répliquée. L'expression
    de la clause <code class="literal">WHERE</code> est évaluée avec le même rôle utilisé
    pour la connexion de réplication (soit le rôle indiqué dans la clause
    <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-CONNECTION"><code class="literal">CONNECTION</code></a>
    de l'instruction <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>). Les filtres de ligne n'ont pas deffet
    sur la commande <code class="command">TRUNCATE</code>.
   </p></div>

### 29\.4\.2\. Restrictions de l'expression { id="LOGICAL-REPLICATION-ROW-FILTER-RESTRICTIONS" }

<div class="pgContent"><p>
    La clause <code class="literal">WHERE</code> autorise uniquement des expressions simples.
    Elle ne peut pas contenir de fonctions, opérateurs, types et collations
    définis par les utilisateurs, des références aux colonnes système ou à des
    fonctions internes non immutables.
   </p><p>
    Si une publication publie des opérations <code class="command">UPDATE</code> ou
    <code class="command">DELETE</code>, la clause <code class="literal">WHERE</code> du filtre de
    lignes doit contenir uniquement les colonnes couvertes par l'identité de
    réplica (voir <a class="xref" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="literal">REPLICA IDENTITY</code></a>). Si une
    publication publie uniquement des opérations <code class="command">INSERT</code>, la
    clause <code class="literal">WHERE</code> du filtre de ligne peut utiliser toute
    colonne.
   </p></div>

### 29\.4\.3\. Transformations d'un UPDATE { id="LOGICAL-REPLICATION-ROW-FILTER-TRANSFORMATIONS" }

<div class="pgContent"><p>
    À chaque fois qu'un <code class="command">UPDATE</code> est traité, l'expression du
    filtre de lignes est évaluée pour l'ancienne et la nouvelle ligne (autrement
    dit, en utilisant les données avant et après la mise à jour). Si les deux
    évaluations valent <code class="literal">true</code>, les modifications de
    l'<code class="command">UPDATE</code> sont répliquées. Si les deux évaluations valent
    <code class="literal">false</code>, les modifications ne sont pas répliquées. Si
    seulement une des deux évaluations vaut true, la commande
    <code class="command">UPDATE</code> est transformée en <code class="command">INSERT</code> ou
    <code class="command">DELETE</code>, pour éviter toute incohérence de données. La
    ligne sur l'abonné doit refléter ce qui est défini par l'expression de
    filtre de lignes sur le publieur.
   </p><p>
    Si l'ancienne ligne satisfait l'expression du filtre de lignes (elle a été
    envoyée sur l'abonné) contrairement à la nouvelle ligne, alors, d'un point
    de vue de la cohérence des données, l'ancienne ligne devrait être supprimée
    de l'abonné. Donc la commande <code class="command">UPDATE</code> est transformée en
    commande <code class="command">DELETE</code>.
   </p><p>
    Si l'ancienne ligne ne satisfait pas l'expression du filtre de lignes (elle
    n'a pas été envoyée sur l'abonné) contrairement à la nouvelle ligne, alors,
    d'un point de vue de la cohérence des données, la nouvelle ligne doit être
    ajoutée à l'abonné. Donc la commande <code class="command">UPDATE</code> est
    transformée en commande <code class="command">INSERT</code>.
   </p><p>
    <a class="xref" href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-TRANSFORMATIONS-SUMMARY" title="Tableau 29.1. Résumé des transformations d'un UPDATE">Tableau 29.1</a>
    résume les transformations appliquées.
   </p><div class="table" id="LOGICAL-REPLICATION-ROW-FILTER-TRANSFORMATIONS-SUMMARY"><p class="title"><strong>Tableau 29.1. Résumé des transformations d'un <code class="command">UPDATE</code></strong></p><div class="table-contents"><table class="table" summary="Résumé des transformations d'un UPDATE" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Ancienne ligne</th><th>Nouvelle ligne</th><th>Transformation</th></tr></thead><tbody><tr><td>pas de correspondance</td><td>pas de correspondance</td><td>ne réplique pas</td></tr><tr><td>pas de correspondance</td><td>correspondance</td><td><code class="literal">INSERT</code></td></tr><tr><td>correspondance</td><td>pas de correspondance</td><td><code class="literal">DELETE</code></td></tr><tr><td>correspondance</td><td>correspondance</td><td><code class="literal">UPDATE</code></td></tr></tbody></table></div></div><br class="table-break" /></div>

### 29\.4\.4\. Tables partitionnées { id="LOGICAL-REPLICATION-ROW-FILTER-PARTITIONED-TABLE" }

<div class="pgContent"><p>
    Si la publication contient une table partitionnée, le paramètre de
    publication <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-VIA-PARTITION-ROOT"><code class="literal">publish_via_partition_root</code></a>
    détermine le filtre de lignes à utiliser. Si
    <code class="literal">publish_via_partition_root</code> vaut <code class="literal">true</code>,
    le filtre de ligne de la <span class="emphasis"><em>table partitionnée racine</em></span> est
    utilisé. Si <code class="literal">publish_via_partition_root</code> vaut
    <code class="literal">false</code> (ce qui est le cas par défaut), le filtre de lignes
    de chaque <span class="emphasis"><em>partition</em></span> est utilisé.
   </p></div>

### 29\.4\.5\. Synchronisation initiale des données { id="LOGICAL-REPLICATION-ROW-FILTER-INITIAL-DATA-SYNC" }

<div class="pgContent"><p>
    Si la souscription requiert une copie des données pré-existantes de la table
    et qu'une publication contient des clauses <code class="literal">WHERE</code>, seules
    les données qui satisfont les expressions des filtres de ligne sont copiées
    sur l'abonné.
   </p><p>
    Si la souscription a plusieurs publications dans lesquelles une table a été
    publiée avec différentes clauses <code class="literal">WHERE</code>, les lignes qui
    satisfont <span class="emphasis"><em>une</em></span> des expressions seront copiées. Voir
    <a class="xref" href="logical-replication-row-filter.html#LOGICAL-REPLICATION-ROW-FILTER-COMBINING" title="29.4.6. Combiner plusieurs filtres de lignes">Section 29.4.6</a> pour les détails.
   </p><div class="warning"><h3 class="title">Avertissement</h3><p>
     Comme la synchronisation initiale des données ne prend pas en compte le
     paramètre <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH"><code class="literal">publish</code></a>
     lors de la copie des données
     pré-existantes de la table, certaines lignes pourraient être copiées alors
     qu'elles n'auraient pas été répliquées avec des instructions DML.
     Référez-vous à <a class="xref" href="logical-replication-architecture.html#LOGICAL-REPLICATION-SNAPSHOT" title="29.8.1. Instantané initial">Section 29.8.1</a>, et à
     <a class="xref" href="logical-replication-subscription.html#LOGICAL-REPLICATION-SUBSCRIPTION-EXAMPLES" title="29.2.2. Exemples : Mettre en place la réplication logique">Section 29.2.2</a> pour des
     exemples.
    </p></div><div class="note"><h3 class="title">Note</h3><p>
     Si l'abonné est d'une version antérieure à la 15, la copie des données
     pré-existantes n'utilise pas les filtres de ligne même s'ils sont définis
     dans la publication. Ceci est dû au fait que les anciennes versions peuvent
     seulement copier les données de la table entière.
    </p></div></div>

### 29\.4\.6\. Combiner plusieurs filtres de lignes { id="LOGICAL-REPLICATION-ROW-FILTER-COMBINING" }

<div class="pgContent"><p>
    Si la souscription a plusieurs publications pour lesquelles la même table a
    été publiée avec des filtres de lignes différents (pour la même opération
    <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH"><code class="literal">publish</code></a>,
    ces expressions sont assemblées avec un OU
    logique, pour que les lignes satisfaisant au moins <span class="emphasis"><em>une</em></span>
    expression seront répliquées. Cela signifie que les autres filtres de lignes
    pour la même table deviennent redondants si :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Une des publications n'a pas de filtres de lignes ;
      </p></li><li class="listitem"><p>
       Une des publications a été créée en utilisant <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES"><code class="literal">FOR ALL
       TABLES</code></a>. Cette clause n'autorise pas les filtres de
       lignes ;
      </p></li><li class="listitem"><p>
       Une des publications a été créée en utilisant <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA"><code class="literal">FOR TABLES
       IN SCHEMA</code></a> et la table appartient au schéma référencé.
       Cette clause n'autorise pas les filtres de lignes.
      </p></li></ul></div></div>

### 29\.4\.7\. Exemples { id="LOGICAL-REPLICATION-ROW-FILTER-EXAMPLES" }

<div class="pgContent"><p>
    Créer quelques tables à utiliser dans les exemples suivants.
</p><pre class="programlisting">
test_pub=# CREATE TABLE t1(a int, b int, c text, PRIMARY KEY(a,c));
CREATE TABLE
test_pub=# CREATE TABLE t2(d int, e int, f int, PRIMARY KEY(d));
CREATE TABLE
test_pub=# CREATE TABLE t3(g int, h int, i int, PRIMARY KEY(g));
CREATE TABLE
</pre><p>
    Créer quelques publications. La publication <code class="literal">p1</code> a une
    table (<code class="literal">t1</code>) et cette table a un filtre de lignes. La
    publication <code class="literal">p2</code> a deux tables. La table
    <code class="literal">t1</code> n'a pas de filtre de lignes, et la table
    <code class="literal">t2</code> a un filtre de lignes. La publication
    <code class="literal">p3</code> a deux tables, qui ont toutes les deux un filtre de
    lignes.
</p><pre class="programlisting">
test_pub=# CREATE PUBLICATION p1 FOR TABLE t1 WHERE (a &gt; 5 AND c = 'NSW');
CREATE PUBLICATION
test_pub=# CREATE PUBLICATION p2 FOR TABLE t1, t2 WHERE (e = 99);
CREATE PUBLICATION
test_pub=# CREATE PUBLICATION p3 FOR TABLE t2 WHERE (d = 10), t3 WHERE (g = 10);
CREATE PUBLICATION
</pre><p>
    <code class="command">psql</code> peut être utilisé pour afficher les expressions
    de filtres de lignes (si défini) pour chaque publication.
</p><pre class="programlisting">
test_pub=# \dRp+
                               Publication p1
  Owner   | All tables | Inserts | Updates | Deletes | Truncates | Via root
----------+------------+---------+---------+---------+-----------+----------
 postgres | f          | t       | t       | t       | t         | f
Tables:
    "public.t1" WHERE ((a &gt; 5) AND (c = 'NSW'::text))

                               Publication p2
  Owner   | All tables | Inserts | Updates | Deletes | Truncates | Via root
----------+------------+---------+---------+---------+-----------+----------
 postgres | f          | t       | t       | t       | t         | f
Tables:
    "public.t1"
    "public.t2" WHERE (e = 99)

                               Publication p3
  Owner   | All tables | Inserts | Updates | Deletes | Truncates | Via root
----------+------------+---------+---------+---------+-----------+----------
 postgres | f          | t       | t       | t       | t         | f
Tables:
    "public.t2" WHERE (d = 10)
    "public.t3" WHERE (g = 10)
</pre><p>
    <code class="command">psql</code> peut être utilisé pour afficher les expressions des
    filtres de lignes (si défini) pour chaque table. La table
    <code class="literal">t1</code> est membre de deux publications, mais a un filtre de
    lignes uniquement dans <code class="literal">p1</code>. La table
    <code class="literal">t2</code> est membre de deux publications, et a un filtre de
    lignes différent sur chacune.
</p><pre class="programlisting">
test_pub=# \d t1
                 Table "public.t1"
 Column |  Type   | Collation | Nullable | Default
--------+---------+-----------+----------+---------
 a      | integer |           | not null |
 b      | integer |           |          |
 c      | text    |           | not null |
Indexes:
    "t1_pkey" PRIMARY KEY, btree (a, c)
Publications:
    "p1" WHERE ((a &gt; 5) AND (c = 'NSW'::text))
    "p2"

test_pub=# \d t2
                 Table "public.t2"
 Column |  Type   | Collation | Nullable | Default
--------+---------+-----------+----------+---------
 d      | integer |           | not null |
 e      | integer |           |          |
 f      | integer |           |          |
Indexes:
    "t2_pkey" PRIMARY KEY, btree (d)
Publications:
    "p2" WHERE (e = 99)
    "p3" WHERE (d = 10)

test_pub=# \d t3
                 Table "public.t3"
 Column |  Type   | Collation | Nullable | Default
--------+---------+-----------+----------+---------
 g      | integer |           | not null |
 h      | integer |           |          |
 i      | integer |           |          |
Indexes:
    "t3_pkey" PRIMARY KEY, btree (g)
Publications:
    "p3" WHERE (g = 10)
</pre><p>
    Sur le nœud abonné, créer une table <code class="literal">t1</code> avec la même
    définition que celle du publieur, et créer aussi la souscription
    <code class="literal">s1</code> vers la publication <code class="literal">p1</code>.
</p><pre class="programlisting">
test_sub=# CREATE TABLE t1(a int, b int, c text, PRIMARY KEY(a,c));
CREATE TABLE
test_sub=# CREATE SUBSCRIPTION s1
test_sub-# CONNECTION 'host=localhost dbname=test_pub application_name=s1'
test_sub-# PUBLICATION p1;
CREATE SUBSCRIPTION
</pre><p>
    Insérer quelques lignes. Seules les lignes satisfaisant la clause
    <code class="literal">t1 WHERE</code> de la publication <code class="literal">p1</code> sont
    répliquées.
</p><pre class="programlisting">
test_pub=# INSERT INTO t1 VALUES (2, 102, 'NSW');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (3, 103, 'QLD');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (4, 104, 'VIC');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (5, 105, 'ACT');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (6, 106, 'NSW');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (7, 107, 'NT');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (8, 108, 'QLD');
INSERT 0 1
test_pub=# INSERT INTO t1 VALUES (9, 109, 'NSW');
INSERT 0 1

test_pub=# SELECT * FROM t1;
 a |  b  |  c
---+-----+-----
 2 | 102 | NSW
 3 | 103 | QLD
 4 | 104 | VIC
 5 | 105 | ACT
 6 | 106 | NSW
 7 | 107 | NT
 8 | 108 | QLD
 9 | 109 | NSW
(8 rows)
</pre><p>
</p><pre class="programlisting">
test_sub=# SELECT * FROM t1;
 a |  b  |  c
---+-----+-----
 6 | 106 | NSW
 9 | 109 | NSW
(2 rows)
</pre><p>
    Mettre à jour quelques données, où les valeurs de l'ancienne et de la
    nouvelle ligne satisfont la clause <code class="literal">t1 WHERE</code> de la
    publication <code class="literal">p1</code>. La commande <code class="command">UPDATE</code>
    réplique les changements de façon normale.
</p><pre class="programlisting">
test_pub=# UPDATE t1 SET b = 999 WHERE a = 6;
UPDATE 1

test_pub=# SELECT * FROM t1;
 a |  b  |  c
---+-----+-----
 2 | 102 | NSW
 3 | 103 | QLD
 4 | 104 | VIC
 5 | 105 | ACT
 7 | 107 | NT
 8 | 108 | QLD
 9 | 109 | NSW
 6 | 999 | NSW
(8 rows)
</pre><p>
</p><pre class="programlisting">
test_sub=# SELECT * FROM t1;
 a |  b  |  c
---+-----+-----
 9 | 109 | NSW
 6 | 999 | NSW
(2 rows)
</pre><p>
    Mettre à jour des données de façon à ce que les valeurs de l'ancienne ligne
    ne satisfont pas la clause <code class="literal">t1 WHERE</code> de la publication
    <code class="literal">p1</code>, mais que les valeurs de la nouvelle ligne la
    satisfont. La commande <code class="command">UPDATE</code> est transformée en une
    commande <code class="command">INSERT</code> et les changements sont répliqués. Voir
    la nouvelle ligne sur l'abonné.
</p><pre class="programlisting">
test_pub=# UPDATE t1 SET a = 555 WHERE a = 2;
UPDATE 1

test_pub=# SELECT * FROM t1;
  a  |  b  |  c
-----+-----+-----
   3 | 103 | QLD
   4 | 104 | VIC
   5 | 105 | ACT
   7 | 107 | NT
   8 | 108 | QLD
   9 | 109 | NSW
   6 | 999 | NSW
 555 | 102 | NSW
(8 rows)
</pre><p>
</p><pre class="programlisting">
test_sub=# SELECT * FROM t1;
  a  |  b  |  c
-----+-----+-----
   9 | 109 | NSW
   6 | 999 | NSW
 555 | 102 | NSW
(3 rows)
</pre><p>
    Mettre à jour des données de façon à ce que les valeurs de l'ancienne ligne
    satisfont la clause <code class="literal">t1 WHERE</code> de la publication
    <code class="literal">p1</code>, mais que les valeurs de la nouvelle ligne ne la
    satisfont pas. La commande <code class="command">UPDATE</code> est transformée en une
    commande <code class="command">DELETE</code> et les changements sont répliqués. Voir
    la nouvelle ligne supprimée sur l'abonné.
</p><pre class="programlisting">
test_pub=# UPDATE t1 SET c = 'VIC' WHERE a = 9;
UPDATE 1

test_pub=# SELECT * FROM t1;
  a  |  b  |  c
-----+-----+-----
   3 | 103 | QLD
   4 | 104 | VIC
   5 | 105 | ACT
   7 | 107 | NT
   8 | 108 | QLD
   6 | 999 | NSW
 555 | 102 | NSW
   9 | 109 | VIC
(8 rows)
</pre><p>
</p><pre class="programlisting">
test_sub=# SELECT * FROM t1;
  a  |  b  |  c
-----+-----+-----
   6 | 999 | NSW
 555 | 102 | NSW
(2 rows)
</pre><p>
    Les exemples suivants montrent comment le paramètre de publication <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-VIA-PARTITION-ROOT"><code class="literal">publish_via_partition_root</code></a>
    détermine si le filtre de
    ligne de la table parent ou enfant sera utilisé dans le cas de tables
    partitionnées.
   </p><p>
    Créer une table partitionnée sur le publieur.
</p><pre class="programlisting">
test_pub=# CREATE TABLE parent(a int PRIMARY KEY) PARTITION BY RANGE(a);
CREATE TABLE
test_pub=# CREATE TABLE child PARTITION OF parent DEFAULT;
CREATE TABLE
</pre><p>
   Créer les mêmes tables sur l'abonné.
</p><pre class="programlisting">
test_sub=# CREATE TABLE parent(a int PRIMARY KEY) PARTITION BY RANGE(a);
CREATE TABLE
test_sub=# CREATE TABLE child PARTITION OF parent DEFAULT;
CREATE TABLE
</pre><p>
    Créer une publication <code class="literal">p4</code>, puis abonnez-vous à cette
    publication. Le paramètre de publication
    <code class="literal">publish_via_partition_root</code> est configuré à true. Il
    existe des filtres de lignes définis sur la table partitionnée
    (<code class="literal">parent</code>), et sur sa partition (<code class="literal">child</code>).
</p><pre class="programlisting">
test_pub=# CREATE PUBLICATION p4 FOR TABLE parent WHERE (a &lt; 5), child WHERE (a &gt;= 5)
test_pub-# WITH (publish_via_partition_root=true);
CREATE PUBLICATION
</pre><p>
</p><pre class="programlisting">
test_sub=# CREATE SUBSCRIPTION s4
test_sub-# CONNECTION 'host=localhost dbname=test_pub application_name=s4'
test_sub-# PUBLICATION p4;
CREATE SUBSCRIPTION
</pre><p>
    Insérer quelques valeurs directement dans les tables
    <code class="literal">parent</code> et <code class="literal">child</code>. Elles se répliquent
    en utilisant le filtre de lignes de <code class="literal">parent</code> (parce que
    <code class="literal">publish_via_partition_root</code> vaut true).
</p><pre class="programlisting">
test_pub=# INSERT INTO parent VALUES (2), (4), (6);
INSERT 0 3
test_pub=# INSERT INTO child VALUES (3), (5), (7);
INSERT 0 3

test_pub=# SELECT * FROM parent ORDER BY a;
 a
---
 2
 3
 4
 5
 6
 7
(6 rows)
</pre><p>
</p><pre class="programlisting">
test_sub=# SELECT * FROM parent ORDER BY a;
 a
---
 2
 3
 4
(3 rows)
</pre><p>
    Répéter le même test, mais avec une valeur différent pour
    <code class="literal">publish_via_partition_root</code>. Le paramètre de publication
    <code class="literal">publish_via_partition_root</code> est configuré à false. Un
    filtre de lignes est défini sur la partition (<code class="literal">child</code>).
</p><pre class="programlisting">
test_pub=# DROP PUBLICATION p4;
DROP PUBLICATION
test_pub=# CREATE PUBLICATION p4 FOR TABLE parent, child WHERE (a &gt;= 5)
test_pub-# WITH (publish_via_partition_root=false);
CREATE PUBLICATION
</pre><p>
</p><pre class="programlisting">
test_sub=# ALTER SUBSCRIPTION s4 REFRESH PUBLICATION;
ALTER SUBSCRIPTION
</pre><p>
    Faire les insertions sur le publieur de la même façon qu'avant. Elles se
    répliquent en utilisant le filtre de lignes de <code class="literal">child</code>
    (parce que <code class="literal">publish_via_partition_root</code> vaut false).
</p><pre class="programlisting">
test_pub=# TRUNCATE parent;
TRUNCATE TABLE
test_pub=# INSERT INTO parent VALUES (2), (4), (6);
INSERT 0 3
test_pub=# INSERT INTO child VALUES (3), (5), (7);
INSERT 0 3

test_pub=# SELECT * FROM parent ORDER BY a;
 a
---
 2
 3
 4
 5
 6
 7
(6 rows)
</pre><p>
</p><pre class="programlisting">
test_sub=# SELECT * FROM child ORDER BY a;
 a
---
 5
 6
 7
(3 rows)
</pre><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication-failover.html" title="29.3. Failover en réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.3. Failover en réplication logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/logical-replication-row-filter.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes">29.5. Listes de colonnes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/logical-replication-row-filter.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
