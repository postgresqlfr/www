<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.32. pg_timezone_names</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-timezone-abbrevs.html" title="54.31. pg_timezone_abbrevs" /><link rel="next" href="view-pg-user.html" title="54.33. pg_user" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_timezone_names</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-timezone-abbrevs.html" title="54.31. pg_timezone_abbrevs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-user.html" title="54.33. pg_user">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.31. <code class="structname">pg_timezone_abbrevs</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.33. <code class="structname">pg_user</code></td></tr></table></div><div class="sect1" id="VIEW-PG-TIMEZONE-NAMES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.32. <code class="structname">pg_timezone_names</code> <a href="#VIEW-PG-TIMEZONE-NAMES" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.36.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_timezone_names</code> fournit la liste des
   noms de fuseaux horaires reconnus par <code class="command">SET TIMEZONE</code>,
   avec les abréviations acceptées, les décalages UTC, et l'état du changement
   d'heure. (Techniquement, <span class="productname">PostgreSQL</span> n'utilise
   pas UTC car les secondes intercalaires
   ne sont pas gérées.) Contrairement aux abréviations indiquées dans
   <a class="link" href="view-pg-timezone-abbrevs.html" title="54.31. pg_timezone_abbrevs"><code class="structname">pg_timezone_abbrevs</code></a>,
   la majorité des noms impliquent des règles concernant les dates de
   changement d'heure. De ce fait, l'information associée change en fonction
   des frontières de changement d'heure locales.
   L'information affichée est calculée suivant la valeur
   courante de <code class="function">CURRENT_TIMESTAMP</code>.
  </p><div class="table" id="id-1.10.5.36.4"><p class="title"><strong>Tableau 54.32. Colonnes de <code class="structname">pg_timezone_names</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_timezone_names" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Nom du fuseau horaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">abbrev</code> <code class="type">text</code>
       </p>
       <p>
        Abréviation du fuseau horaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">utc_offset</code> <code class="type">interval</code>
       </p>
       <p>
        Décalage à partir d'UTC (positif signifiant à l'est de Greenwich)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_dst</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> si les changements d'heure hiver/été
        sont suivis
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>