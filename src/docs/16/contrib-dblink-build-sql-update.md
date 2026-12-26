<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dblink_build_sql_update</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-build-sql-delete.html" title="dblink_build_sql_delete" /><link rel="next" href="dict-int.html" title="F.13. dict_int" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_build_sql_update</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-build-sql-delete.html" title="dblink_build_sql_delete">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dict-int.html" title="F.13. dict_int">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_build_sql_delete </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.13. dict_int</td></tr></table></div><div class="refentry" id="CONTRIB-DBLINK-BUILD-SQL-UPDATE"><div class="titlepage"></div><a id="id-1.11.7.23.23.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">dblink_build_sql_update</span></h2><p>dblink_build_sql_update — construit une instruction de mise à jour à partir d'un tuple
    local, en remplaçant les valeurs des champs de la clé primaire par celles
    fournies
   </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
    dblink_build_sql_update(text relname,
                            int2vector primary_key_attnums,
                            integer num_primary_key_atts,
                            text[] src_pk_att_vals_array,
                            text[] tgt_pk_att_vals_array) returns text
   </pre></div><div class="refsect1" id="id-1.11.7.23.23.5"><h2>Description</h2><p>
    <code class="function">dblink_build_sql_update</code> peut être utile pour réaliser
    une réplication sélective d'une table locale vers une base de données
    distante. Elle sélectionne une ligne à partir de la table locale en se
    basant sur la clé primaire, puis construit une commande SQL
    <code class="command">UPDATE</code> qui duplique cette ligne, mais avec pour valeurs
    de clé primaire celles du dernier argument.
    (Pour faire une copie exacte de la ligne, on indique les mêmes valeurs
    pour les deux derniers arguments.) La commande <code class="command">UPDATE</code>
    affecte toujours tous les champs de la ligne  --  la différence
    principale entre cette instruction et <code class="function">dblink_build_sql_insert</code> est
    l'hypothèse de l'existence de la ligne cible dans la table distante.
   </p></div><div class="refsect1" id="id-1.11.7.23.23.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>relname</code></em></span></dt><dd><p>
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
       Les valeurs des champs de la clé primaire à utiliser pour identifier le
       tuple local. Chaque champ est représenté dans sa forme textuelle. Une
       erreur est renvoyée s'il n'y a pas de lignes locales avec ces valeurs
       de clé primaire.
      </p></dd><dt><span class="term"><em class="parameter"><code>tgt_pk_att_vals_array</code></em></span></dt><dd><p>
       Les valeurs des champs de la clé primaire à placer dans la commande
       <code class="command">UPDATE</code> résultante. Chaque champ est représenté dans
       sa forme textuelle.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.11.7.23.23.7"><h2>Valeur de retour</h2><p>Renvoie l'instruction SQL demandée en tant que texte.</p></div><div class="refsect1" id="id-1.11.7.23.23.8"><h2>Notes</h2><p>
    À partir de <span class="productname">PostgreSQL</span> 9.0, les numéros des
    attributs dans <em class="parameter"><code>primary_key_attnums</code></em> sont interprétés
    comme des numéros logiques de colonnes correspondant à la position de la
    colonne dans <code class="literal">SELECT * FROM relation</code>. Les versions
    précédentes interprétaient les numéros comme des positions physiques de
    colonnes. Une différence existe si une des colonnes à gauche de la colonne
    indiquée a été supprimé de la table.
   </p></div><div class="refsect1" id="id-1.11.7.23.23.9"><h2>Exemple</h2><pre class="screen">
SELECT dblink_build_sql_update('foo', '1 2', 2, '{"1", "a"}', '{"1", "b"}');
                   dblink_build_sql_update
-------------------------------------------------------------
 UPDATE foo SET f1='1',f2='b',f3='1' WHERE f1='1' AND f2='b'
(1 row)
   </pre></div></div></div></body></html>