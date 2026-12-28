---
title: "CREATE STATISTICS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE STATISTICS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createstatistics.html">18</a> / <a href="../17/sql-createstatistics.html">17</a> / <a href="../16/sql-createstatistics.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createserver.html" title="CREATE SERVER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SERVER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createstatistics.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION">CREATE SUBSCRIPTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATESTATISTICS"></a><div class="titlepage"></div><a id="id-1.9.3.83.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE STATISTICS</span>

<div class="pgContent"><p>CREATE STATISTICS — définit des statistiques étendues</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE STATISTICS [ IF NOT EXISTS ] <em class="replaceable"><code>statistics_name</code></em>
    ON ( <em class="replaceable"><code>expression</code></em> )
    FROM <em class="replaceable"><code>table_name</code></em>

CREATE STATISTICS [ IF NOT EXISTS ] <em class="replaceable"><code>nom_statistiques</code></em>
    [ ( <em class="replaceable"><code>type_statistique</code></em> [, ... ] ) ]
    ON <em class="replaceable"><code>nom_colonne</code></em>, <em class="replaceable"><code>nom_colonne</code></em> [, ...]
    FROM <em class="replaceable"><code>nom_table</code></em>
  </pre></div>

## Description { id="SQL-CREATESTATISTICS-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE STATISTICS</code> créera un nouvel objet de suivi des
   statistiques étendues sur les données de la table, table distante ou vue
   matérialisée spécifiée. L'objet statistiques sera créé dans la base de
   données courante et son propriétaire sera l'utilisateur exécutant la
   commande.
  </p><p>
   La commande <code class="command">CREATE STATISTICS</code> a deux formes basiques. La
   première forme autorise des statistiques à une variable pour une simple
   expression à récupérer, fournissant des bénéfices similaires à un index
   avec expression sans le surcoût de maintenance de l'index. Cette forme ne
   permet pas d'indiquer le type de statistiques car les différents types de
   statistiques sont uniquement pour les statistiques avec au moins deux
   variables. La seconde forme de la commande permet la récupération de
   statistiques sur plusieurs colonnes et/ou expressions, en indiquant
   optionnellement les types de statistiques à inclure. Cette forme causera
   aussi la récupération de statistiques à une variable sur toute expression
   incluse dans la liste.
  </p><p>
   Si un nom de schéma est donné (par exemple, <code class="literal">CREATE STATISTICS
   monschema.mastat ...</code>) alors l'objet statistiques est crée dans le
   schéma spécifié. Autrement, il sera crée dans le schéma courant. Le nom de
   l'objet statistiques doit être différent du nom de tous les autres objets
   statistiques dans le même schéma.
  </p></div>

## Paramètres { id="id-1.9.3.83.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si un objet statistiques de même nom existe déjà.
      Une note est affichée dans ce cas. Veuiller noter que seul le nom de
      l'objet statistiques est pris en compte ici, et non pas le détail de sa
      définition.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_statistiques</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de l'objet statistiques
      devant être crée ; voir <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle" id="SQL-ANALYZE-TITLE">ANALYZE</span></a> pour une
      explication sur la gestion de l'héritage et des partitions.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_statistique</code></em></span></dt><dd><p>
      Un type de statistique multivarié devant être calculé dans cet objet
      statistiques. Les types actuellement supportés sont
      <code class="literal">ndistinct</code>, qui active des statistiques n-distinct,
      <code class="literal">dependencies</code> qui active des statistiques de
      dépendances fonctionnelles, et <code class="literal">mcv</code> qui active les
      listes des valeurs les plus fréquentes. Si cette clause est omise, tous
      les types statistiques supportés sont inclus dans l'objet statistique.
      Les statistiques d'expression sur une variable sont construits
      automatiquement si la définition des statistiques inclue des
      expressions complexes plutôt que de simples références de colonnes.
      Pour plus d'informations, voir <a class="xref" href="planner-stats.html#PLANNER-STATS-EXTENDED" title="14.2.2. Statistiques étendues">Section 14.2.2</a>
      et <a class="xref" href="multivariate-statistics-examples.html" title="75.2. Exemples de statistiques multivariées">Section 75.2</a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne de la table devant être couverte par les
      statistiques calculées. Ceci est seulement autorisé pour construire des
      statistiques sur plusieurs variables. Au moins deux noms de colonne ou
      expressions doivent être indiqués, mais leur ordre n'est pas
      significatif.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
      Une expression couverte par les statistiques calculées. Ceci pourrait
      être utilisé pour construire des statistiques univariées sur une seule
      expression, ou faire partie d'une liste de plusieurs noms de colonnes
      et/ou expressions pour construire des statistiques multivariées. Dans
      ce dernier cas, les statistiques univariées séparées sont construites
      automatiquement pour chaque expression de la liste.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table contenant
      le(s) colonne(s) sur lesquelles les statistiques sont calculées ;
      voir <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle" id="SQL-ANALYZE-TITLE">ANALYZE</span></a> pour une explication de la gestion de
      l'héritage et des partitions.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.83.7" }

<div class="pgContent"><p>
   Vous devez être le propriétaire de la table pour créer un objet statistiques
   lisant ses données. Une fois celui-ci créé, le propriétaire de l'objet
   statistiques est indépendant de la ou les tables sous-jacentes.
  </p><p>
   Les statistiques d'expression sont par expression et sont similaires à
   créer un index sur l'expression, sauf qu'elles évitent le surcoût de
   maintenance de l'index. Les statistiques d'expression sont construites
   automatiquement pour chaque expression dans la définition de l'objet
   statistique.
  </p><p>
   Les statistiques étendues ne sont actuellement pas utilisées par l'optimiseur
   pour les estimations de sélectivité réalisées pour les jointures de table.
   Cette limitation sera probablement supprimée dans une version future de
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Exemples { id="SQL-CREATESTATISTICS-EXAMPLES" }

<div class="pgContent"><p>
   Créer une table <code class="structname">t1</code> avec deux colonnes
   fonctionnellement dépendantes, c'est-à-dire que la connaissance de la valeur
   de la première colonne est suffisante pour déterminer la valeur de l'autre
   colonne. Ensuite des statistiques de dépendances fonctionnelles sont
   construites sur ces colonnes :

   </p></div>

```sql
CREATE TABLE t1 (
    a   int,
    b   int
);

INSERT INTO t1 SELECT i/100, i/500
                 FROM generate_series(1,1000000) s(i);

ANALYZE t1;

-- le nombre de lignes correspondantes sera drastiquement sous-estimé :
EXPLAIN ANALYZE SELECT * FROM t1 WHERE (a = 1) AND (b = 0);

CREATE STATISTICS s1 (dependencies) ON a, b FROM t1;

ANALYZE t1;

-- à présent le nombre de ligne estimé est plus précis :
EXPLAIN ANALYZE SELECT * FROM t1 WHERE (a = 1) AND (b = 0);
   
```

<div class="pgContent"><p>

   Sans statistiques fonctionnellement dépendantes, l'optimisateur supposera
   que les deux conditions <code class="literal">WHERE</code> sont indépendantes, et
   multiplierait leurs sélectivités pour arriver à une estimation du nombre de
   lignes bien trop basse.
   Avec de telles statistiques, l'optimiseur reconnaît que les conditions
   <code class="literal">WHERE</code> sont redondantes et ne sous-estime plus le nombre
   de lignes.
  </p><p>
   Créer une table <code class="structname">t2</code> avec deux colonnes parfaitement
   corrélées (contenant des données identiques), et une liste MCV sur ces
   colonnes :

   </p></div>

```sql
CREATE TABLE t2 (
    a   int,
    b   int
);

INSERT INTO t2 SELECT mod(i,100), mod(i,100)
                 FROM generate_series(1,1000000) s(i);

CREATE STATISTICS s2 (mcv) ON a, b FROM t2;

ANALYZE t2;

-- valid combination (found in MCV)
EXPLAIN ANALYZE SELECT * FROM t2 WHERE (a = 1) AND (b = 1);

-- invalid combination (not found in MCV)
EXPLAIN ANALYZE SELECT * FROM t2 WHERE (a = 1) AND (b = 2);
   
```

<div class="pgContent"><p>

   La liste MCV donne au planificateur des informations plus détaillées
   à propos des valeurs spécifiques qui apparaissent le plus fréquemment
   dans la table, de même qu'une borne supérieure sur les sélectivités
   des combinaisons de valeurs qui n'apparaissent pas dans la table,
   lui permettant de générer de meilleures estimations dans les deux cas.
  </p><p>
   Créer une table <code class="structname">t3</code> avec une seule colonne de type
   timestamp, et exécuter des requêtes en utilisant des expressions sur cette
   colonne. Sans les statistiques étendues, le planificateur n'a pas
   d'information sur la distribution des données pour les expressions, et
   utilise les estimations par défaut. Le planificateyr ne réalise pas non
   plus que la valeur de la date tronquée au mois est complètement déterminée
   par la valeur de la date tronquée au jour. De ce fait, des statistiques
   sur l'expression et sur ndistinct sont construites sur ces deux
   expressions :

</p></div>

```sql
CREATE TABLE t3 (
    a   timestamp
);

INSERT INTO t3 SELECT i FROM generate_series('2020-01-01'::timestamp,
                                             '2020-12-31'::timestamp,
                                             '1 minute'::interval) s(i);

ANALYZE t3;

-- le nombre de lignes correspondantes va être fortement sous-estimé :
EXPLAIN ANALYZE SELECT * FROM t3
  WHERE date_trunc('month', a) = '2020-01-01'::timestamp;

EXPLAIN ANALYZE SELECT * FROM t3
  WHERE date_trunc('day', a) BETWEEN '2020-01-01'::timestamp
                                 AND '2020-06-30'::timestamp;

EXPLAIN ANALYZE SELECT date_trunc('month', a), date_trunc('day', a)
   FROM t3 GROUP BY 1, 2;

-- construction de statistiques ndistinct sur la paire d'expressions (des statistiques
-- par expression sont construites automatiquement)
CREATE STATISTICS s3 (ndistinct) ON date_trunc('month', a), date_trunc('day', a) FROM t3;

ANALYZE t3;

-- maintenant les estimations de nombre de lignes sont plus précises :
EXPLAIN ANALYZE SELECT * FROM t3
  WHERE date_trunc('month', a) = '2020-01-01'::timestamp;

EXPLAIN ANALYZE SELECT * FROM t3
  WHERE date_trunc('day', a) BETWEEN '2020-01-01'::timestamp
                                 AND '2020-06-30'::timestamp;

EXPLAIN ANALYZE SELECT date_trunc('month', a), date_trunc('day', a)
   FROM t3 GROUP BY 1, 2;
```

<div class="pgContent"><p>

   Sans statistiques sur l'expression et le ndistinct, le planificateur n'a
   pas d'informations sur le nombre de valeurs distinctes pour les
   expressions, et doit se baser sur les estimations par défaut. Les
   conditions d'égalité et d'intervalle sont supposées avoir une sélectivité
   de 0,5%, et le nombre de valeurs distinctes dans l'expression est supposé
   être le même que pour la colonne (i.e. unique). Ceci résulte en une
   sous-estimation significative du nombre de lignes pour les deux premières
   requêtes. De plus, le planificateur ne connaît pas la relation entre les
   expressions, donc il suppose que les deux conditions du
   <code class="literal">WHERE</code> et la condition du <code class="literal">GROUP BY</code>
   sont indépendentes, et multiplie leurs sélectivités ensemble pour arriver
   à une sous-estimation sévère du nombre de groupes dans la requête
   d'agrégat. Ceci est encore plus exacerbé par le manque de statistiques
   précises sur les expressions, forçant le planificateur à utiliser une
   estimation par défaut du ndistinct pour l'expression dérivée du ndistinct
   pour la colonne. Avec de telles statistiques, le planificateur reconnaît
   que les conditions sont corrélées, et arrive à des estimations bien plus
   précises.
  </p></div>

## Compatibilité { id="id-1.9.3.83.9" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">CREATE STATISTICS</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.83.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterstatistics.html" title="ALTER STATISTICS"><span class="refentrytitle">ALTER STATISTICS</span></a>, <a class="xref" href="sql-dropstatistics.html" title="DROP STATISTICS"><span class="refentrytitle">DROP STATISTICS</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createserver.html" title="CREATE SERVER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SERVER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createstatistics.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION">CREATE SUBSCRIPTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-createstatistics.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_statistics.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
