---
title: "dblink_build_sql_insert"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_build_sql_insert</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-build-sql-insert.html">18</a> / <a href="../17/contrib-dblink-build-sql-insert.html">17</a> / <strong>16</strong> / <a href="../15/contrib-dblink-build-sql-insert.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-get-pkey.html" title="dblink_get_pkey">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-build-sql-delete.html" title="dblink_build_sql_delete">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_get_pkey </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_build_sql_delete</td></tr></table></div><a id="CONTRIB-DBLINK-BUILD-SQL-INSERT"></a><div class="titlepage"></div><a id="id-1.11.7.23.21.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_build\_sql\_insert</span>

<div class="pgContent"><p>dblink_build_sql_insert — 
    construit une instruction d'insertion en utilisant un tuple local,
    remplaçant les valeurs des champs de la clé primaire
    avec les valeurs fournies
   </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_build_sql_insert(text relname,
                            int2vector primary_key_attnums,
                            integer num_primary_key_atts,
                            text[] src_pk_att_vals_array,
                            text[] tgt_pk_att_vals_array) returns text
   </pre></div>

## Description { id="id-1.11.7.23.21.5" }

<div class="pgContent"><p>
    <code class="function">dblink_build_sql_insert</code> peut être utile pour réaliser
    une réplication sélective d'une table locale vers une base distante.
    Elle sélectionne une ligne de la table locale sur la base de la clé primaire
    et construit une commande SQL <code class="command">INSERT</code> qui duplique
    cette ligne, mais avec pour valeurs de clé primaire celles
    du dernier argument. (Pour réaliser une copie exacte de la ligne,
    il suffit d'indiquer les mêmes valeurs pour les deux derniers arguments.)
   </p></div>

## Arguments { id="id-1.11.7.23.21.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>relname</code></em></span></dt><dd><p>
       Le nom d'une relation locale, par exemple <code class="literal">foo</code> ou
       <code class="literal">monschema.matable</code>. Ajouter des guillemets doubles
       si le nom est en casse mixte ou contient des
       caractères spéciaux, par exemple <code class="literal">"FooBar"</code> ;
       sans guillemets, la chaîne est forcée en minuscule.
      </p></dd><dt><span class="term"><em class="parameter"><code>primary_key_attnums</code></em></span></dt><dd><p>
       Les numéros des attributs (commençant à 1) des champs de la clé primaire,
       par exemple <code class="literal">1 2</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>num_primary_key_atts</code></em></span></dt><dd><p>
       Le nombre de champs de la clé primaire.
      </p></dd><dt><span class="term"><em class="parameter"><code>src_pk_att_vals_array</code></em></span></dt><dd><p>
       Les valeurs des champs de la clé primaire à utiliser pour identifier
       le tuple local. Chaque champ est représenté dans sa forme textuelle. Une
       erreur est renvoyée s'il n'y a pas de lignes locales avec ces valeurs
       de clé primaire.
      </p></dd><dt><span class="term"><em class="parameter"><code>tgt_pk_att_vals_array</code></em></span></dt><dd><p>
       Les valeurs des champs de la clé primaire à placer dans la commande
       <code class="command">INSERT</code> résultante. Chaque champ est représenté dans
       sa forme textuelle.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.23.21.7" }

<div class="pgContent"><p>Renvoie l'instruction SQL demandée en tant que texte.</p></div>

## Notes { id="id-1.11.7.23.21.8" }

<div class="pgContent"><p>
    À partir de <span class="productname">PostgreSQL</span> 9.0, les numéros des
    attributs dans <em class="parameter"><code>primary_key_attnums</code></em> sont interprétés
    comme des numéros logiques de colonnes correspondant à la position de la
    colonne dans <code class="literal">SELECT * FROM relation</code>. Les versions
    précédentes interprétaient les numéros comme des positions physiques de
    colonnes. Une différence existe si une des colonnes à gauche de la colonne
    indiquée a été supprimé de la table.
   </p></div>

## Exemple { id="id-1.11.7.23.21.9" }

<div class="pgContent"><pre class="screen">
SELECT dblink_build_sql_insert('foo', '1 2', 2, '{"1", "a"}', '{"1", "b''a"}');
             dblink_build_sql_insert
--------------------------------------------------
 INSERT INTO foo(f1,f2,f3) VALUES('1','b''a','1')
(1 row)
   </pre></div>
