---
title: "29.5. Listes de colonnes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Listes de colonnes</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-col-lists.html">17</a> / <a href="../16/logical-replication-col-lists.html">16</a> / <a href="../15/logical-replication-col-lists.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-gencols.html" title="29.6. Réplication d'une colonne générée">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.4. Filtres de lignes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.6. Réplication d'une colonne générée</td></tr></table></div></div>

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
</p><pre class="programlisting">
/* pub # */ CREATE TABLE t1(id int, a text, b text, c text, d text, e text, PRIMARY KEY(id));
</pre><p>
    Créer une publication <code class="literal">p1</code>. Une liste de colonnes est
    définie pour la table <code class="literal">t1</code> pour réduire le nombre de
    colonnes qui seront répliquées. Notez que l'ordre des noms de colonnes dans
    la liste de colonnes n'a pas d'importance.
</p><pre class="programlisting">
/* pub # */ CREATE PUBLICATION p1 FOR TABLE t1 (id, b, a, d);
</pre><p>
     <code class="literal">psql</code> peut être utilisé pour afficher les listes de
     colonnes (si définies) pour chaque publication.
</p><pre class="programlisting">
/* pub # */ \dRp+
                                         Publication p1
  Owner   | All tables | Inserts | Updates | Deletes | Truncates | Generated columns | Via root
----------+------------+---------+---------+---------+-----------+-------------------+----------
 postgres | f          | t       | t       | t       | t         | none              | f
Tables:
    "public.t1" (id, a, b, d)
</pre><p>
     <code class="literal">psql</code> peut être utilisé pour afficher les listes de
     colonnes (si définies) pour chaque table.
</p><pre class="programlisting">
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
</pre><p>
     Sur le nœud abonné, créer une table <code class="literal">t1</code> qui maintenant a
     seulement besoin d'un sous-ensemble des colonnes qui sont sur la table côté
     publieur <code class="literal">t1</code>, et crée aussi l'abonnement
     <code class="literal">s1</code> qui cible la publication <code class="literal">p1</code>.
</p><pre class="programlisting">
/* sub # */ CREATE TABLE t1(id int, b text, a text, d text, PRIMARY KEY(id));
/* sub # */ CREATE SUBSCRIPTION s1
/* sub - */ CONNECTION 'host=localhost dbname=test_pub application_name=s1'
/* sub - */ PUBLICATION p1;
</pre><p>
     Sur le nœud publieur, insérer quelques lignes dans la table
     <code class="literal">t1</code>.
</p><pre class="programlisting">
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
</pre><p>
     Seules les données de la liste de colonnes de la publication
     <code class="literal">p1</code> sont répliquées.
</p><pre class="programlisting">
/* sub # */ SELECT * FROM t1 ORDER BY id;
 id |  b  |  a  |  d
----+-----+-----+-----
  1 | b-1 | a-1 | d-1
  2 | b-2 | a-2 | d-2
  3 | b-3 | a-3 | d-3
(3 rows)
</pre></div>
