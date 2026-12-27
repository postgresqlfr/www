---
title: "dblink_get_pkey"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_get_pkey</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-get-pkey.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-get-pkey.html">16</a> / <a href="../15/contrib-dblink-get-pkey.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-cancel-query.html" title="dblink_cancel_query">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-build-sql-insert.html" title="dblink_build_sql_insert">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_cancel_query </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_build_sql_insert</td></tr></table></div><a id="CONTRIB-DBLINK-GET-PKEY"></a><div class="titlepage"></div><a id="id-1.11.7.22.22.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_get\_pkey</span>

<div class="pgContent"><p>dblink_get_pkey — renvoie la position et le nom des champs de clé primaire
    d'une relation
   </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_get_pkey(text relname) returns setof dblink_pkey_results
   </pre></div>

## Description { id="id-1.11.7.22.22.5" }

<div class="pgContent"><p>
    <code class="function">dblink_get_pkey</code> fournit des informations sur la clé
    primaire d'une relation de la base de données locale. Il est parfois
    utile de produire des requêtes à transmettre à des bases distantes.
   </p></div>

## Arguments { id="id-1.11.7.22.22.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>relname</code></em></span></dt><dd><p>
       Le nom d'une relation locale, par exemple <code class="literal">foo</code> ou
       <code class="literal">monschema.matable</code>. Ajouter des guillemets doubles
       si le nom a une casse mixte, ou contient des
       caractères spéciaux, par exemple <code class="literal">"FooBar"</code> ;
       sans guillemets, la chaîne est forcée en minuscule.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.22.7" }

<div class="pgContent"><p>
    Renvoie une ligne pour chaque champ de clé primaire, ou aucune ligne
    si la relation n'a pas de clé primaire. Le type de ligne résultante
    est défini ainsi :

    </p><pre class="programlisting">
CREATE TYPE dblink_pkey_results AS (position int, colname text);
    </pre><p>

    La colonne <code class="literal">position</code> comme à 1 et va jusqu'à
    <em class="replaceable"><code>N</code></em> ; elle correspond au numéro du champ
    dans la clé primaire, pas au numéro de colonne dans la liste des colonnes
    de la table.
   </p></div>

## Exemple { id="id-1.11.7.22.22.8" }

<div class="pgContent"><pre class="screen">
CREATE TABLE foobar (
    f1 int,
    f2 int,
    f3 int,
    PRIMARY KEY (f1, f2, f3)
);
CREATE TABLE

SELECT * FROM dblink_get_pkey('foobar');
 position | colname
----------+---------
        1 | f1
        2 | f2
        3 | f3
(3 rows)
   </pre></div>
