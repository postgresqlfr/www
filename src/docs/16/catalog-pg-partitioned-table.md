<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.37. pg_partitioned_table</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-parameter-acl.html" title="53.36. pg_parameter_acl" /><link rel="next" href="catalog-pg-policy.html" title="53.38. pg_policy" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_partitioned_table</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-parameter-acl.html" title="53.36. pg_parameter_acl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-policy.html" title="53.38. pg_policy">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.36. <code class="structname">pg_parameter_acl</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.38. <code class="structname">pg_policy</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-PARTITIONED-TABLE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.37. <code class="structname">pg_partitioned_table</code> <a href="#CATALOG-PG-PARTITIONED-TABLE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.39.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_partitioned_table</code> enregistre des
   informations sur la façon dont les tables sont partitionnées.
  </p><div class="table" id="id-1.10.4.39.4"><p class="title"><strong>Tableau 53.37. Colonnes de <code class="structname">pg_partitioned_table</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_partitioned_table" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de la table partitionnée, référencé dans <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partstrat</code> <code class="type">char</code>
       </p>
       <p>
        Stratégie de partitionnement ; <code class="literal">h</code> = partitionnement par hachage,
        <code class="literal">l</code> = partitionnement par liste,
        <code class="literal">r</code> = partitionnement par intervalles
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partnatts</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre de colonnes de la clé de partitionnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partdefid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de l'enregistrement dans <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a> pour
        la partition par défaut de cette table partitionnée ou zéro si cette
        table partitionnée n'a pas de partition par défaut.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partattrs</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        Tableau de <code class="structfield">partnatts</code> valeurs indiquant les
        colonnes de la table faisant partie de la clé de partitionnement. Par
        exemple, une valeur <code class="literal">1 3</code> signifierait que les
        première et troisième colonnes de la table forment la clé de
        partitionnement. Un zéro dans ce tableau indique que la colonne
        correspondante dans la clé partitionnement est une expression, plutôt
        qu'une simple référence de colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partclass</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour chaque colonne de la clé de partitionnement, ceci contient l'OID
        de la classe d'opérateurs à utiliser. Voir <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>
        pour les détails.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partcollation</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour chaque colonne de la clé de partitionnement, ceci contient l'OID
        du collationnement à utiliser pour le partitionnement, ou zéro si la
        colonne n'est pas d'un type de données collationnable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">partexprs</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbres d'expression (dans une représentation
        <code class="function">nodeToString()</code>) pour les colonnes de la clé de
        partitionnement qui ne sont pas des simples références de colonne.
        C'est une liste avec un élément pour chaque élément 0 dans
        <code class="structfield">partattrs</code>. NULL si tous les colonnes de la
        clé de partitionnement sont des références simples.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>