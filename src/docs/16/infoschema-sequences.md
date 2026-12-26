<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.47. sequences</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-schemata.html" title="37.46. schemata" /><link rel="next" href="infoschema-sql-features.html" title="37.48. sql_features" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">sequences</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-schemata.html" title="37.46. schemata">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-sql-features.html" title="37.48. sql_features">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.46. <code class="literal">schemata</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.48. <code class="literal">sql_features</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-SEQUENCES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.47. <code class="literal">sequences</code> <a href="#INFOSCHEMA-SEQUENCES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">sequences</code> contient toutes les séquences définies
   dans la base courante. Seules sont affichées les séquences auxquelles
   l'utilisateur courant a accès (qu'il en soit le propriétaire ou dispose de
   privilèges).
  </p><div class="table" id="id-1.7.6.51.3"><p class="title"><strong>Tableau 37.45. Colonnes de <code class="structname">sequences</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de sequences" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sequence_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base qui contient la séquence (toujours la base en cours)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sequence_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sequence_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type de données de la séquence.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Cette colonne contient la précision (déclarée ou implicite) du type de
        données de la séquence (voir ci-dessus). La précision indique le
        nombre de chiffres significatifs. Elle peut être exprimée en décimal
        (base 10) ou en binaire (base 2), suivant ce qui est indiqué dans la
        colonne <code class="literal">numeric_precision_radix</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision_radix</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Cette colonne indique dans quelle base les valeurs de la colonne
        <code class="literal">numeric_precision</code> et <code class="literal">numeric_scale</code>
        sont exprimées, 2 ou 10.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_scale</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Cette colonne contient l'échelle (déclarée ou implicite) du type de
        données de la séquence (voir ci-dessus). L'échelle indique le nombre
        de chiffres significatifs à droite du point décimale. Elle peut être
        exprimée en décimal (base 10) ou en binaire (base 2), suivant ce qui
        est indiqué dans la
        colonne <code class="literal">numeric_precision_radix</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">start_value</code> <code class="type">character_data</code>
       </p>
       <p>
        La valeur de démarrage de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">minimum_value</code> <code class="type">character_data</code>
       </p>
       <p>
        La valeur minimale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">maximum_value</code> <code class="type">character_data</code>
       </p>
       <p>
        La valeur maximale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">increment</code> <code class="type">character_data</code>
       </p>
       <p>
        L'incrément de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">cycle_option</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la séquence est cyclique,
        <code class="literal">NO</code> dans le cas contraire
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Notez qu'en accord avec le standard SQL, les valeurs de démarrage,
   minimale, maximale et d'incrément sont renvoyées en tant que chaînes
   de caractères.
  </p></div></div></body></html>