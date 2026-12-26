<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE STATISTICS</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createserver.html" title="CREATE SERVER" /><link rel="next" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE STATISTICS</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createserver.html" title="CREATE SERVER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE SERVER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE SUBSCRIPTION</td></tr></table></div><div class="refentry" id="SQL-CREATESTATISTICS"><div class="titlepage"></div><a id="id-1.9.3.83.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE STATISTICS</span></h2><p>CREATE STATISTICS — définit des statistiques étendues</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE STATISTICS [ [ IF NOT EXISTS ] <em class="replaceable"><code>nom_statistique</code></em> ]
    ON ( <em class="replaceable"><code>expression</code></em> )
    FROM <em class="replaceable"><code>nom_table</code></em>

CREATE STATISTICS [ [ IF NOT EXISTS ] <em class="replaceable"><code>nom_statistique</code></em> ]
    [ ( <em class="replaceable"><code>type_statistique</code></em> [, ... ] ) ]
    ON <em class="replaceable"><code>nom_colonne</code></em>, <em class="replaceable"><code>nom_colonne</code></em> [, ...]
    FROM <em class="replaceable"><code>nom_table</code></em>
  </pre></div><div class="refsect1" id="SQL-CREATESTATISTICS-DESCRIPTION"><h2>Description</h2><p>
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
   schéma spécifié. Autrement, il sera crée dans le schéma courant. Si indiqué,
   le nom de
   l'objet statistiques doit être différent du nom de tous les autres objets
   statistiques dans le même schéma.
  </p></div><div class="refsect1" id="id-1.9.3.83.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si un objet statistiques de même nom existe déjà.
      Une note est affichée dans ce cas. Veuiller noter que seul le nom de
      l'objet statistiques est pris en compte ici, et non pas le détail de sa
      définition.
      Le nom de la statistique est requis quand <code class="literal">IF NOT EXISTS</code>
      est précisé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_statistiques</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de l'objet statistiques
      devant être créé.
      Si le nom est omis, <span class="productname">PostgreSQL</span> choisit un nom
      convenable basé sur le nom de la table parent et sur les noms des colonnes
      ou expressions.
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
      et <a class="xref" href="multivariate-statistics-examples.html" title="76.2. Exemples de statistiques multivariées">Section 76.2</a>.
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
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.83.7"><h2>Notes</h2><p>
   Vous devez être le propriétaire de la table pour créer un objet statistiques
   lisant ses données. Une fois celui-ci créé, le propriétaire de l'objet
   statistiques est indépendant de la ou les tables sous-jacentes.
  </p><p>
   Les statistiques d'expression sont par expression et sont similaires à
   créer un index sur l'expression, sauf qu'elles évitent le surcoût de
   maintenance de l'index. Les statistiques d'expression sont construites
   automatiquement pour chaque expression dans la définition de l'objet
   statistique.
  </p></div><div class="refsect1" id="SQL-CREATESTATISTICS-EXAMPLES"><h2>Exemples</h2><p>
   Créer une table <code class="structname">t1</code> avec deux colonnes
   fonctionnellement dépendantes, c'est-à-dire que la connaissance de la valeur
   de la première colonne est suffisante pour déterminer la valeur de l'autre
   colonne. Ensuite des statistiques de dépendances fonctionnelles sont
   construites sur ces colonnes :

   </p><pre class="programlisting">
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
   </pre><p>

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

   </p><pre class="programlisting">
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
   </pre><p>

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

</p><pre class="programlisting">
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
</pre><p>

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
  </p></div><div class="refsect1" id="id-1.9.3.83.9"><h2>Compatibilité</h2><p>
   Il n'y a pas de commande <code class="command">CREATE STATISTICS</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.83.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterstatistics.html" title="ALTER STATISTICS"><span class="refentrytitle">ALTER STATISTICS</span></a>, <a class="xref" href="sql-dropstatistics.html" title="DROP STATISTICS"><span class="refentrytitle">DROP STATISTICS</span></a></span></div></div></div></body></html>