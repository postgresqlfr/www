<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.11. collation_character_set_applicability</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-collations.html" title="37.10. collations" /><link rel="next" href="infoschema-column-column-usage.html" title="37.12. column_column_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">collation_character_set_applicability</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-collations.html" title="37.10. collations">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-column-column-usage.html" title="37.12. column_column_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.10. <code class="literal">collations</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.12. <code class="literal">column_column_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-COLLATION-CHARACTER-SET-APPLICAB"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.11. <code class="literal">collation_character_set_applicability</code> <a href="#INFOSCHEMA-COLLATION-CHARACTER-SET-APPLICAB" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">collation_character_set_applicability</code>
   identifie les jeux de caractères applicables aux collationnements
   disponibles. Avec PostgreSQL, il n'existe qu'un jeu de caractères
   par base de données (voir les explications dans <a class="xref" href="infoschema-character-sets.html" title="37.7. character_sets">Section 37.7</a>), donc cette vue ne fournit
   pas beaucoup d'informations utiles.
  </p><div class="table" id="id-1.7.6.15.3"><p class="title"><strong>Tableau 37.9. Colonnes de <code class="structname">collation_character_set_applicability</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de collation_character_set_applicability" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le collationnement
        (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du collationnement par défaut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Les jeux de caractères ne sont pas actuellement implémentés
        comme des objets du schéma, donc cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Les jeux de caractères ne sont pas actuellement implémentés
        comme des objets du schéma, donc cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du jeu de caractères
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>