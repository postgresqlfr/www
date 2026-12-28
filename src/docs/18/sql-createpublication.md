---
title: "CREATE PUBLICATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE PUBLICATION</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createpublication.html">17</a> / <a href="../16/sql-createpublication.html">16</a> / <a href="../15/sql-createpublication.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE PROCEDURE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createpublication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createrole.html" title="CREATE ROLE">CREATE ROLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEPUBLICATION"></a><div class="titlepage"></div><a id="id-1.9.3.77.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE PUBLICATION</span>

<div class="pgContent"><p>CREATE PUBLICATION — définir une nouvelle publication</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE PUBLICATION <em class="replaceable"><code>nom</code></em>
    [ FOR ALL TABLES
      | FOR <em class="replaceable"><code>objet_publication</code></em> [, ... ] ]
    [ WITH ( <em class="replaceable"><code>paramètre_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]

<span class="phrase">où <em class="replaceable"><code>objet_publication</code></em> est parmi ;:</span>

    TABLE <em class="replaceable"><code>table_et_colonnes</code></em> [, ... ]
    TABLES IN SCHEMA { <em class="replaceable"><code>nom_schéma</code></em> | CURRENT_SCHEMA } [, ... ]

<span class="phrase">et <em class="replaceable"><code>table_et_colonnes</code></em> vaut :</span>

    [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] [ WHERE ( <em class="replaceable"><code>expression</code></em> ) ]
  </pre></div>

## Description { id="id-1.9.3.77.5" }

<div class="pgContent"><p>
   <code class="command">CREATE PUBLICATION</code> ajoute une nouvelle publication dans
   la base courante.  Le nom de la publication doit être différent du nom de
   toutes les autres publications existante au sein de la base courante.
  </p><p>
   Une publication est essentiellement un groupe de table dont les changement
   de données sont destinés à être répliqué grâce à la réplication logique.
   Voir <a class="xref" href="logical-replication-publication.html" title="29.1. Publication">Section 29.1</a> pour les détails de
   comment les publications participent à la mise en place de la réplication
   logique.
  </p></div>

## Paramètres { id="id-1.9.3.77.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="SQL-CREATEPUBLICATION-PARAMS-NAME"><span class="term"><em class="replaceable"><code>nom</code></em></span> <a href="#SQL-CREATEPUBLICATION-PARAMS-NAME" class="id_link">#</a></dt><dd><p>
      Le nom de la nouvelle publication.
     </p></dd><dt id="SQL-CREATEPUBLICATION-PARAMS-FOR-TABLE"><span class="term"><code class="literal">FOR TABLE</code></span> <a href="#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLE" class="id_link">#</a></dt><dd><p>
      Spécifie une liste de tables à ajouter à la publication.  Si
      <code class="literal">ONLY</code> est spécifié avant le nom de la table, seul
      cette table est ajoutée à la publication.  Si <code class="literal">ONLY</code>
      n'est pas spécifié, la table ainsi que toutes les tables descendantes
      (s'il y en a) est ajoutées.  De manière facultative,
      <code class="literal">*</code> peut être spécifié après le nom de la table pour
      indiquer explicitement que les tables descendantes doivent être
      incluses. Néanmoins, ceci ne s'applique pas à une table partitionnée.
      Les partitions d'une table sont toujours considérées implicitement comme
      faisant partie de la publication, donc elles ne sont jamais ajoutées
      explicitement à la publication.
     </p><p>
      Si la clause <code class="literal">WHERE</code> optionnelle est indiquée, elle
      définit une expression de <em class="firstterm">filtre de lignes</em>. Les
      lignes pour lesquelles l'<em class="replaceable"><code>expression</code></em> vaut false ou NULL ne seront
      pas publiées. Notez que les parenthèses sont requises autour de
      l'expression. Cette clause n'a pas d'effet sur les commandes
      <code class="literal">TRUNCATE</code>.
     </p><p>
      Quand une liste de colonnes est indiquée, seules les colonnes nommées sont
      répliquées. La liste de colonnes peut aussi contenir des colonnes générées
      stockées. Si la liste de colonnes est omise, la publication répliquera
      par défaut toutes les colonnes non générées (incluant celles ajoutées dans
      le futur). Les colonnes générées stockées peuvent aussi être répliquées
      si <code class="literal">publish_generated_columns</code> est configuré à
      <code class="literal">stored</code>. Indiquer une liste de colonnes n'a pas d'effet
      sur les commandes <code class="literal">TRUNCATE</code>. Voir <a class="xref" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes">Section 29.5</a> pour plus de détails sur les
      listes de colonnes.
     </p><p>
      Seules les tables persistantes et les tables partitionnées peuvent faire
      partie d'une publication. Les tables temporaires, tables non
      journalisées, tables distantes, vues matérialisées et vues standard ne
      peuvent pas faire partie d'une publication. Pour répliquer une table
      partitionnée, il faut ajouter chaque partition individuellement à la
      publication.
     </p><p>
      Indiquer une liste de colonnes quand la publication publie aussi
      <code class="literal">FOR TABLES IN SCHEMA</code> n'est pas autorisé.
     </p><p>
      Quand une table partitionnée est ajoutée à une publication, toutes les
      partitions existantes et futures seront considérées implicitement comme
      faisant partie de la publication. Donc, même les opérations réalisées
      directement sur une partition seront publiées via les publications dont
      fait partie la table partitionnée.
     </p></dd><dt id="SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES"><span class="term"><code class="literal">FOR ALL TABLES</code></span> <a href="#SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES" class="id_link">#</a></dt><dd><p>
      Marque la publication comme publication qui réplique les changement pour
      toutes les tables de la base, en incluant les tables qui seront crées
      dans le futur.
     </p></dd><dt id="SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA"><span class="term"><code class="literal">FOR TABLES IN SCHEMA</code></span> <a href="#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA" class="id_link">#</a></dt><dd><p>
      Marque la publication comme répliquant les changements de toutes les
      tables de la liste de schémas indiquée, incluant les tables créées
      plus tard.
     </p><p>
      Indiquer un schéma quand la publication publie aussi une table avec
      une liste de colonnes n'est pas supporté.
     </p><p>
      Seules les tables persistantes et les tables partitionnées présentes dans
      le schéma seront inclus dans la publication. Les tables temporaires, les
      tables non journalisées, les tables distantes, les vues matérialisées et
      les vues standards du schéma ne feront pas partie de la publication.
     </p><p>
      Quand une table partitionnée est publiée via la publication au niveau
      schéma, toutes les partitions existantes et futures sont implicitement
      considérées comme faisant partie de la publication, qu'elles soient dans
      le schéma de publication ou pas. Donc, même les opérations réalisées
      directement sur une partition sont aussi publiées via les publications
      auxquelles ont fait partie ses ancêtres.
     </p></dd><dt id="SQL-CREATEPUBLICATION-PARAMS-WITH"><span class="term"><code class="literal">WITH ( <em class="replaceable"><code>parametre_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span> <a href="#SQL-CREATEPUBLICATION-PARAMS-WITH" class="id_link">#</a></dt><dd><p>
      Cette clause spécifique les paramètres facultatifs d'une publication.
      Les paramètres suivants sont acceptés :

      </p><div class="variablelist"><dl class="variablelist"><dt id="SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH"><span class="term"><code class="literal">publish</code> (<code class="type">string</code>)</span> <a href="#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH" class="id_link">#</a></dt><dd><p>
          Ce paramètre détermine quelles opération DML seront publiées par la
          nouvelle publication aux souscripteurs.  Le contenu est une liste
          d'opération séparé par des virgules.  Les opérations autorisées sont
          <code class="literal">insert</code>, <code class="literal">update</code>,
          <code class="literal">delete</code> et <code class="literal">truncate</code>.  Par
          défaut toutes les actions sont publiées, et donc la valeur par
          défaut pour cette option est <code class="literal">'insert, update,
           delete, truncate'</code>.
         </p><p>
          Ce paramètre affecte seulement les opérations DML. En particulier, la
          synchronisation initiale des données (voir <a class="xref" href="logical-replication-architecture.html#LOGICAL-REPLICATION-SNAPSHOT" title="29.9.1. Instantané initial">Section 29.9.1</a>) pour la réplication logique
          ne prend pas en compte ce paramètre lors de la copie de données
          existantes de la table.
         </p></dd><dt id="SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-GENERATED-COLUMNS"><span class="term"><code class="literal">publish_generated_columns</code> (<code class="type">enum</code>)</span> <a href="#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-GENERATED-COLUMNS" class="id_link">#</a></dt><dd><p>
          Indique si les colonnes générées présentes dans les tables associées à
          la publication doivent être répliquées. Les valeurs possibles sont
          <code class="literal">none</code> et <code class="literal">stored</code>.
         </p><p>
          La valeur par défaut est <code class="literal">none</code> signifiant que les colonnes
          générées présentes dans les tables associées à la publication ne seront pas
          répliquées.
         </p><p>
          Si configuré à <code class="literal">stored</code>, les colonnes générées stockées
          présentes dans les tables associées avec la publication seront répliquées.
         </p><div class="note"><h3 class="title">Note</h3><p>
           Si l'abonné est d'une version antérieure à la version 18, la synchronisation
           de table initiale ne copiera pas les colonnes générées, même si le paramètre
           <code class="literal">publish_generated_columns</code> vaut <code class="literal">stored</code>
           sur le publieur.
          </p></div><p>
          Voir <a class="xref" href="logical-replication-gencols.html" title="29.6. Réplication d'une colonne générée">Section 29.6</a> pour plu de détails sur la
          réplication logique des colonnes générées.
         </p></dd><dt id="SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-VIA-PARTITION-ROOT"><span class="term"><code class="literal">publish_via_partition_root</code> (<code class="type">boolean</code>)</span> <a href="#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-VIA-PARTITION-ROOT" class="id_link">#</a></dt><dd><p>
          Ce paramètre contrôle comment les changements sur une table
          partitionnée (ou dans ses partitions) sont publiées.
          Quand configuré à <code class="literal">true</code>, les changements sont publiés
          en utilisant l'identité et le schéma de la table racine. Quand configuré
          à <code class="literal">false</code> (valeur par défaut), les changements sont
          publiés en utilisant l'identité et le schéma des partitions
          individuelles où les changements ont réellement survenu. Activer cette
          option permet la réplication des modifications dans une table non
          partitionnée ou dans une table partitionnée dont la structure de la
          partition diffère de celle du publieur.
         </p><p>
          Il peut exister un cas où une souscription combine plusieurs
          publications. Si une table partitionnée est publiée par une publication
          souscrite pour laquelle
          <code class="literal">publish_via_partition_root = true</code>, tout changement
          sur cette table partitionnée (ou ses partitions) sera publié en
          utilisant l'identité et le schéma de la table partitionnée plutôt
          que celles des partitions individuelles.
         </p><p>
          Ce paramètre affecte aussi comment les filtres de lignes et les listes
          de colonnes sont choisis pour les partitions ; voir ci-dessous
          pour les détails.
         </p><p>
          Si ceci est activé, les opérations <code class="literal">TRUNCATE</code>
          réalisées directement sur les partitions ne sont pas répliquées.
         </p></dd></dl></div><p>
     </p></dd></dl></div><p>
   Lors de la spécification d'un paramètre de type <code class="type">boolean</code>, la
   partie <code class="literal">=</code> <em class="replaceable"><code>valeur</code></em>
   peut être omise, ce qui est équivalent à indiquer
   <code class="literal">TRUE</code>.
  </p></div>

## Notes { id="id-1.9.3.77.7" }

<div class="pgContent"><p>
   Si les clauses <code class="literal">FOR TABLE</code>, <code class="literal">FOR ALL
   TABLES</code> ou <code class="literal">FOR TABLES IN SCHEMA</code> ne sont pas
   passées, alors la publication commence avec un ensemble vide de tables. C'est
   utile si les tables ou schémas sont à ajouter ultérieurement.
  </p><p>
   La création d'une publication ne démarre pas la réplication. Cela définit
   uniquement un regroupement ainsi qu'un filtre logique pour les futurs
   souscripteurs.
  </p><p>
   Pour créer une publication, l'utilisateur lançant la commande doit avec le
   droit <code class="literal">CREATE</code> pour la base de données courante.
   (Bien entendu, les superutilisateurs contournent cette vérification.)
  </p><p>
   Pour ajouter une table à une publication, l'utilisateur lançant la commande
   doit avoir les droits de propriétaire de la table. Les clauses <code class="command">FOR
   ALL TABLES</code> et <code class="command">FOR TABLES IN SCHEMA</code>
   nécessitent d'être superutilisateur pour pouvoir les utiliser.
  </p><p>
   Les tables ajoutées à une publication qui publie les opérations
   <code class="command">UPDATE</code> et/ou <code class="command">DELETE</code> doivent avoir
   <code class="literal">REPLICA IDENTITY</code> défini. Autrement ces opérations seront
   interdites sur ces tables.
  </p><p>
   Toute liste de colonnes doit inclure les colonnes <code class="literal">REPLICA
   IDENTITY</code> dans l'ordre pour la publication d'opérations
   <code class="command">UPDATE</code> ou <code class="command">DELETE</code>. Il n'y a pas des
   restrictions de listes de colonnes si la publication publie seulement des
   opérations <code class="command">INSERT</code>.
  </p><p>
   Une expression de filtre par lignes (par exemple la clause
   <code class="literal">WHERE</code>) doit uniquement contenir les colonnes couvertes par
   <code class="literal">REPLICA IDENTITY</code>, pour que les opérations
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> soient publiées.  Pour
   la publication des opérations <code class="command">INSERT</code>, toute colonne peut
   être utilisée dans l'expression <code class="literal">WHERE</code>. Le filtre de lignes
   autorise des expressions simples qui n'ont pas de fonctions définies par
   l'utilisateur, d'opérateurs définis par l'utilisateur, de types définis par
   l'utilisateur, de collations définis par l'utilisateur, de fonctions internes
   non immutables, ou de références à des colonnes systèmes.
  </p><p>
   Les colonnes générées qui font partie d'un <code class="literal">REPLICA
   IDENTITY</code> doivent être publiées explicitement soit en les listant
   dans la liste de colonnes soit en activant l'option
   <code class="literal">publish_generated_columns</code>, pour que les opérations
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> soient publiées.
  </p><p>
   Le filtre de lignes sur une table devient redondant si <code class="literal">FOR TABLES IN
   SCHEMA</code> est indiqué et que la table appartient au schéma référencé.
  </p><p>
   Pour les tables partitionnées publiées, le filtre de lignes pour que
   partition est pris de la table partitionnée publiée si le paramètre de
   publication <code class="literal">publish_via_partition_root</code> vaut true ou à
   partir de la partition elle-même s'il vaut false (valeur par défaut).  Voir
   <a class="xref" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">Section 29.4</a> pour les détails sur les
   filtres de lignes. De façon similaire, pour les tables partitionnées
   publiées, la liste de colonnes pour chaque partition est prise de la table
   partitionnée publiée si le paramètre de publication
   <code class="literal">publish_via_partition_root</code> vaut true, ou à partir de la
   partition elle-même si le paramètre vaut false.
  </p><p>
   Pour une commande <code class="command">INSERT ... ON CONFLICT</code>, la publication
   publiera l'opération qui résulte de la commande. Ainsi, en fonction du
   résultat, cela pourrait être publiée comme un <code class="command">INSERT</code> ou un
   <code class="command">UPDATE</code>, ou cela pourrait ne pas être publié du tout.
  </p><p>
   Pour une commande <code class="command">MERGE</code>, la publication publiera un
   <code class="command">INSERT</code>, <code class="command">UPDATE</code> ou <code class="command">DELETE</code>
   pour chaque ligne insérée, mise à jour ou supprimée.
  </p><p>
   <code class="command">ATTACH</code>-er une table dans un arbre de partition dont la
   racine est publiée en utilisant une publication ayant
   <code class="literal">publish_via_partition_root</code> configuré to
   <code class="literal">true</code> ne résulte pas en la réplication du contenu existant
   de la table.
  </p><p>
   Les commandes <code class="command">COPY ... FROM</code> sont publiées comme des
   opérations <code class="command">INSERT</code>.
  </p><p>
   Les opérations <acronym class="acronym">DDL</acronym> ne sont pas publiées.
  </p><p>
   L'expression de la clause <code class="literal">WHERE</code> est exécutée avec le rôle
   utilisé pour la connexion de réplication.
  </p></div>

## Exemples { id="id-1.9.3.77.8" }

<div class="pgContent"><p>
   Créer une publication qui publie tous les changements sur deux tables :
   </p></div>

```sql
CREATE PUBLICATION mypublication FOR TABLE users, departments;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une publication qui publie tous les changements des départements
   actifs :
</p></div>

```sql
CREATE PUBLICATION active_departments FOR TABLE departments WHERE (active IS TRUE);
```

<div class="pgContent"><p>
  </p><p>
   Créer une publication qui publie tous les changements sur toutes les tables :
   </p></div>

```sql
CREATE PUBLICATION alltables FOR ALL TABLES;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une publication qui ne publie que les opérations
   d'<code class="command">INSERT</code> sur une table :
   </p></div>

```sql
CREATE PUBLICATION insert_only FOR TABLE mydata
    WITH (publish = 'insert');
```

<div class="pgContent"><p>
  </p><p>
   Créer une publication qui publie tous les changements des tables
   <code class="structname">users</code>, <code class="structname">departments</code> et tous
   les changements pour toutes les tables présentes dans le schéma
   <code class="structname">production</code> :
</p></div>

```sql
CREATE PUBLICATION production_publication FOR TABLE users, departments, TABLES IN SCHEMA production;
```

<div class="pgContent"><p>
  </p><p>
   Créer une publication qui publie tous les changements pour toutes les tables
   présentes dans les schémas <code class="structname">marketing</code> et
   <code class="structname">sales</code> :
</p></div>

```sql
CREATE PUBLICATION sales_publication FOR TABLES IN SCHEMA marketing, sales;
```

<div class="pgContent"><p>
   Créer une publication qui publie tous les changements pour la table
   <code class="structname">users</code>, mais réplique uniquement les colonnes
   <code class="structname">user_id</code> et
   <code class="structname">firstname</code> :
</p></div>

```sql
CREATE PUBLICATION users_filtered FOR TABLE users (user_id, firstname);
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.77.9" }

<div class="pgContent"><p>
   <code class="command">CREATE PUBLICATION</code> est une extension
   <span class="productname">PostgreSQL</span> au langage SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.77.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterpublication.html" title="ALTER PUBLICATION"><span class="refentrytitle">ALTER PUBLICATION</span></a>, <a class="xref" href="sql-droppublication.html" title="DROP PUBLICATION"><span class="refentrytitle">DROP PUBLICATION</span></a>, <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>, <a class="xref" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="refentrytitle">ALTER SUBSCRIPTION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE PROCEDURE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createpublication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createrole.html" title="CREATE ROLE">CREATE ROLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createpublication.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_publication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
