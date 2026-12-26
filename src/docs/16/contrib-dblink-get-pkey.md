<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dblink_get_pkey</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-cancel-query.html" title="dblink_cancel_query" /><link rel="next" href="contrib-dblink-build-sql-insert.html" title="dblink_build_sql_insert" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_get_pkey</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-cancel-query.html" title="dblink_cancel_query">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-build-sql-insert.html" title="dblink_build_sql_insert">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_cancel_query </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_build_sql_insert</td></tr></table></div><div class="refentry" id="CONTRIB-DBLINK-GET-PKEY"><div class="titlepage"></div><a id="id-1.11.7.23.20.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">dblink_get_pkey</span></h2><p>dblink_get_pkey — renvoie la position et le nom des champs de clé primaire
    d'une relation
   </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
    dblink_get_pkey(text relname) returns setof dblink_pkey_results
   </pre></div><div class="refsect1" id="id-1.11.7.23.20.5"><h2>Description</h2><p>
    <code class="function">dblink_get_pkey</code> fournit des informations sur la clé
    primaire d'une relation de la base de données locale. Il est parfois
    utile de produire des requêtes à transmettre à des bases distantes.
   </p></div><div class="refsect1" id="id-1.11.7.23.20.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>relname</code></em></span></dt><dd><p>
       Le nom d'une relation locale, par exemple <code class="literal">foo</code> ou
       <code class="literal">monschema.matable</code>. Ajouter des guillemets doubles
       si le nom a une casse mixte, ou contient des
       caractères spéciaux, par exemple <code class="literal">"FooBar"</code> ;
       sans guillemets, la chaîne est forcée en minuscule.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.11.7.23.20.7"><h2>Valeur de retour</h2><p>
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
   </p></div><div class="refsect1" id="id-1.11.7.23.20.8"><h2>Exemple</h2><pre class="screen">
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
   </pre></div></div></div></body></html>