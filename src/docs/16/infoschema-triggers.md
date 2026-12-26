<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.57. triggers</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-triggered-update-columns.html" title="37.56. triggered_update_columns" /><link rel="next" href="infoschema-udt-privileges.html" title="37.58. udt_privileges" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">triggers</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-triggered-update-columns.html" title="37.56. triggered_update_columns">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-udt-privileges.html" title="37.58. udt_privileges">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.56. <code class="literal">triggered_update_columns</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.58. <code class="literal">udt_privileges</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-TRIGGERS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.57. <code class="literal">triggers</code> <a href="#INFOSCHEMA-TRIGGERS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">triggers</code> contient tous les triggers définis dans
   la base de données actuelles sur les tables et vues que l'utilisateur actuel
   possède ou sur lesquels il a d'autres droits que le <code class="literal">SELECT</code>.
  </p><div class="table" id="id-1.7.6.61.3"><p class="title"><strong>Tableau 37.55. Colonnes de <code class="structname">triggers</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de triggers" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le trigger (toujours la base de
        données actuelle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_manipulation</code> <code class="type">character_data</code>
       </p>
       <p>
        Événement qui déclenche le trigger (<code class="literal">INSERT</code>,
        <code class="literal">UPDATE</code> ou <code class="literal">DELETE</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant la table où le trigger est défini (toujours
        la base de données actuelle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la table où le trigger est défini
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table où le trigger est défini
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_order</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Déclencher parmi les triggers sur la même table qui ont les mêmes
        <code class="literal">event_manipulation</code>, <code class="literal">action_timing</code>
        et <code class="literal">action_orientation</code>. Dans
        <span class="productname">PostgreSQL</span>, les triggers sont déclenchés
        dans l'ordre des noms, et cette colonne reflète cela.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_condition</code> <code class="type">character_data</code>
       </p>
       <p>
        La condition <code class="literal">WHEN</code> du trigger, NULL si aucun
        (NULL aussi si la table n'appartient pas à un rôle actuellement activé)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_statement</code> <code class="type">character_data</code>
       </p>
       <p>
        Instruction exécutée par le trigger (actuellement toujours
        <code class="literal">EXECUTE FUNCTION
         <em class="replaceable"><code>fonction</code></em>(...)</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_orientation</code> <code class="type">character_data</code>
       </p>
       <p>
        Indique si le trigger est exécuté une fois par ligne
        traitée ou une fois par instruction (<code class="literal">ROW</code> ou
        <code class="literal">STATEMENT</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_timing</code> <code class="type">character_data</code>
       </p>
       <p>
        Moment où le trigger se déclenche (<code class="literal">BEFORE</code>,
        <code class="literal">AFTER</code> ou <code class="literal">INSTEAD OF</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_old_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table de transition <span class="quote">« <span class="quote">old</span> »</span>, ou NULL sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_new_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table de transition <span class="quote">« <span class="quote">new</span> »</span>, ou NULL sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_old_row</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_new_row</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">created</code> <code class="type">time_stamp</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les triggers dans <span class="productname">PostgreSQL</span> ont deux
   incompatibilités avec le standard SQL qui affectent leur représentation dans le
   schéma d'information.
  </p><p>
   Premièrement, les noms des triggers sont locaux à chaque
   table sous <span class="productname">PostgreSQL</span>, et ne sont pas des objets
   du schéma indépendants. De ce fait, il peut exister des triggers de même
   noms au sein d'un schéma, pour peu qu'ils s'occupent de tables différentes.
   (<code class="literal">trigger_catalog</code> et <code class="literal">trigger_schema</code> sont
   les champs qui décrivent effectivement la table sur laquelle est défini le
   trigger.)
  </p><p>
   Deuxièmement, les triggers peuvent être définis pour
   s'exécuter sur plusieurs événements sous
   <span class="productname">PostgreSQL</span> (c'est-à-dire <code class="literal">ON INSERT OR
    UPDATE</code>) alors que le standard SQL n'en autorise qu'un. Si un
   trigger est défini pour s'exécuter sur plusieurs événements, il est
   représenté sur plusieurs lignes dans le schéma d'information, une pour chaque
   type d'événement.
  </p><p>
   En conséquence, la clé primaire de la vue <code class="literal">triggers</code> est en fait
   <code class="literal">(trigger_catalog, trigger_schema, event_object_table,
    trigger_name, event_manipulation)</code> et non <code class="literal">(trigger_catalog,
    trigger_schema, trigger_name)</code> comme le spécifie le standard SQL.
   Néanmoins, si les triggers sont définis de manière conforme au
   standard SQL (des noms de triggers uniques dans le schéma et un seul
   type d'événement par trigger), il n'y a pas lieu de se préoccuper de ces
   deux incompatibilités.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Avant <span class="productname">PostgreSQL</span> 9.1, les colonnes
    <code class="structfield">action_timing</code>,
    <code class="structfield">action_reference_old_table</code>,
    <code class="structfield">action_reference_new_table</code>,
    <code class="structfield">action_reference_old_row</code> et
    <code class="structfield">action_reference_new_row</code> de cette vue
    étaient nommées respectivement
    <code class="structfield">condition_timing</code>,
    <code class="structfield">condition_reference_old_table</code>,
    <code class="structfield">condition_reference_new_table</code>,
    <code class="structfield">condition_reference_old_row</code> et
    <code class="structfield">condition_reference_new_row</code>. Cela
    reflétaient leur nommage dans le standard SQL:1999. Le nouveau
    nommage est conforme à SQL:2003 et les versions ultérieures.
   </p></div></div></div></body></html>