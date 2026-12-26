<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.31. pg_timezone_abbrevs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-tables.html" title="54.30. pg_tables" /><link rel="next" href="view-pg-timezone-names.html" title="54.32. pg_timezone_names" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_timezone_abbrevs</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-tables.html" title="54.30. pg_tables">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-timezone-names.html" title="54.32. pg_timezone_names">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.30. <code class="structname">pg_tables</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.32. <code class="structname">pg_timezone_names</code></td></tr></table></div><div class="sect1" id="VIEW-PG-TIMEZONE-ABBREVS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.31. <code class="structname">pg_timezone_abbrevs</code> <a href="#VIEW-PG-TIMEZONE-ABBREVS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.35.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_timezone_abbrevs</code> fournit la liste des
   abréviations de fuseaux horaires actuellement reconnues par les routines
   de saisie date/heure. Le contenu de cette vue change avec la modification
   du paramètre d'exécution <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE-ABBREVIATIONS">timezone_abbreviations</a>.
  </p><div class="table" id="id-1.10.5.35.4"><p class="title"><strong>Tableau 54.31. Colonnes de <code class="structname">pg_timezone_abbrevs</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_timezone_abbrevs" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">abbrev</code> <code class="type">text</code>
       </p>
       <p>
        Abréviation du fuseau horaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">utc_offset</code> <code class="type">interval</code>
       </p>
       <p>
        Décalage de l'UTC (positif signifiant à l'est de Greenwich)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_dst</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> s'il s'agit d'une abréviation de fuseau
        horaire soumis aux changements d'heure hiver/été
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Bien que la plupart des abréviations de fuseau horaire représentent des
   décalages fixes d'UTC, certains décalages ont variés dans l'histoire (voir
   <a class="xref" href="datetime-config-files.html" title="B.4. Fichiers de configuration date/heure">Section B.4</a> pour plus d'informations). Pour ces
   cas, cette vue présente leur signification actuelle.
  </p></div></div></body></html>