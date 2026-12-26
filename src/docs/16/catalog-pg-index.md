<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.26. pg_index</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-foreign-table.html" title="53.25. pg_foreign_table" /><link rel="next" href="catalog-pg-inherits.html" title="53.27. pg_inherits" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_index</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-foreign-table.html" title="53.25. pg_foreign_table">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-inherits.html" title="53.27. pg_inherits">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.25. <code class="structname">pg_foreign_table</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.27. <code class="structname">pg_inherits</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-INDEX"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.26. <code class="structname">pg_index</code> <a href="#CATALOG-PG-INDEX" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.28.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_index</code> contient une partie des
   informations concernant les index. Le reste se trouve pour l'essentiel dans
   <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.
  </p><div class="table" id="id-1.10.4.28.4"><p class="title"><strong>Tableau 53.26. Colonnes de <code class="structname">pg_index</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_index" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indexrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée dans
        <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>
        pour l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée dans <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a> de la table sur
        laquelle porte l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indnatts</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre total de colonnes dans l'index (duplique
        <code class="literal">pg_class.relnatts</code>). Ce nombre inclut les attributs
        clé et supplémentaires.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indnkeyatts</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre de <em class="firstterm">colonnes clés</em> dans l'index,
        sans compter les <em class="firstterm">colonnes supplémentaires</em>, qui
        sont simplement enregistrés et ne participent pas à la sémantique de
        l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisunique</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit d'un index d'unicité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">indnullsnotdistinct</code> <code class="type">bool</code>
      </p>
      <p>
       Cette valeur est seulement utilisée pour les index d'unicité. Si sa
       valeur est false, cet index d'unicité considérera les valeurs NULL comme
       distinctes les unes des autres (donc l'index peut contenir plusieurs
       valeurs NULL dans une colonne, ce qui correspond au comportement par
       défaut de PostgreSQL). Si sa valeur est true, il considérera les valeurs
       NULL comme égales (donc l'index peut seulement contenir une valeur NULL
       dans une colonne).
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisprimary</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit de l'index de clé primaire de la table
        (<code class="structfield">indisunique</code> doit toujours être vrai quand
        ce champ l'est.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisexclusion</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit de l'index supportant une contrainte
        d'exclusion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indimmediate</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, la vérification de l'unicité est forcée immédiatement
        lors de l'insertion (inutile si <code class="structfield">indisunique</code>
        ne vaut pas true)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisclustered</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la table a été réorganisée en fonction de l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisvalid</code> <code class="type">bool</code>
       </p>
       <p>
        Si ce drapeau est vrai, l'index est valide pour les requêtes.
        Faux signifie
        que l'index peut être incomplet : les opérations
        <a class="link" href="sql-insert.html" title="INSERT"><code class="command">INSERT</code></a> /
        <a class="link" href="sql-update.html" title="UPDATE"><code class="command">UPDATE</code></a>
        peuvent toujours l'utiliser, mais il ne peut pas être utilisé
        sans risque pour les requêtes, et, dans le cas d'un index d'unicité,
        cette propriété n'est plus garantie.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indcheckxmin</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, les requêtes ne doivent pas utiliser l'index tant que le
        <code class="structfield">xmin</code> de cette ligne de
        <code class="structname">pg_index</code> est en-dessous de leur horizon
        d'événements <code class="symbol">TransactionXmin</code>, car la table peut
        contenir des <a class="link" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">chaînes HOT</a>
        cassées avec des lignes incompatibles qu'elles peuvent voir.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisready</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, l'index est actuellement prêt pour les insertions. Faux indique
        que l'index doit être ignoré par les opérations
        <a class="link" href="sql-insert.html" title="INSERT"><code class="command">INSERT</code></a> /
        <a class="link" href="sql-update.html" title="UPDATE"><code class="command">UPDATE</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indislive</code> <code class="type">bool</code>
       </p>
       <p>
        Si faux, l'index est en cours de suppression et devrait être complètement
        ignoré (y compris pour les décisions sur la sûreté de HOT)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisreplident</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, cet index a été choisi comme <span class="quote">« <span class="quote">identité de réplication</span> »</span>
        en utilisant <a class="link" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="command">ALTER
        TABLE ... REPLICA IDENTITY USING INDEX ...</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indkey</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        C'est un tableau de valeurs <code class="structfield">indnatts</code> qui
        indique les colonnes de la table indexées. Par exemple, une valeur
        <code class="literal">1 3</code> signifie que la première et la troisième colonne
        de la table composent la clé de l'index. Les colonnes clés viennent
        avant les colonnes supplémentaires, non clés. Un 0 dans ce tableau
        indique que l'attribut de l'index correspondant est une expression sur
        les colonnes de la table plutôt qu'une simple référence de colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indcollation</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour chaque colonne dans la clé de l'index (<code class="structfield">indnkeyatts</code> values), cette colonne contient
        l'OID du collationnement à utiliser pour l'index, ou zéro si la colonne
        n'est pas d'un type de données collationnable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indclass</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour chaque colonne de la clé d'indexation (<code class="structfield">indnkeyatts</code> values), contient l'OID de la
        classe d'opérateurs à utiliser. Voir
        <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>
        pour plus de détails.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indoption</code> <code class="type">int2vector</code>
       </p>
       <p>
        C'est un tableau de valeurs <code class="structfield">indnkeyatts</code> qui
        enregistrent des drapeaux d'information par colonne. La signification
        de ces drapeaux est définie par la méthode d'accès à l'index.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indexprs</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbres d'expression (en représentation
        <code class="function">nodeToString()</code>)
        pour les attributs d'index qui ne sont pas de simples références de
        colonnes. Il s'agit d'une liste qui contient un élément par entrée à
        0 dans <code class="structfield">indkey</code>. Nul si tous les attributs d'index sont
        de simples références.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indpred</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbre d'expression (en représentation
        <code class="function">nodeToString()</code>) pour les prédicats d'index partiels.
        Nul s'il ne s'agit pas d'un index partiel.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>