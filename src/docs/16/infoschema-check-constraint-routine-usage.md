<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.8. check_constraint_routine_usage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-character-sets.html" title="37.7. character_sets" /><link rel="next" href="infoschema-check-constraints.html" title="37.9. check_constraints" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">check_constraint_routine_usage</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-character-sets.html" title="37.7. character_sets">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-check-constraints.html" title="37.9. check_constraints">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.7. <code class="literal">character_sets</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.9. <code class="literal">check_constraints</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-CHECK-CONSTRAINT-ROUTINE-USAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.8. <code class="literal">check_constraint_routine_usage</code> <a href="#INFOSCHEMA-CHECK-CONSTRAINT-ROUTINE-USAGE" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">check_constraint_routine_usage</code> identifie les
   routines (fonctions et procédures) utilisées par une contrainte de
   vérification. Seules sont présentées les routines qui appartiennent à un rôle
   couramment actif.
  </p><div class="table" id="id-1.7.6.12.3"><p class="title"><strong>Tableau 37.6. Colonnes de <code class="structname">check_constraint_routine_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de check_constraint_routine_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant la contrainte (toujours la base courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">constraint_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la contrainte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant la fonction (toujours la base courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">specific_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction. Voir <a class="xref" href="infoschema-routines.html" title="37.45. routines">Section 37.45</a> pour plus d'informations.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>