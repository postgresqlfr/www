<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.18. pg_replication_origin_status</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-publication-tables.html" title="54.17. pg_publication_tables" /><link rel="next" href="view-pg-replication-slots.html" title="54.19. pg_replication_slots" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_replication_origin_status</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-publication-tables.html" title="54.17. pg_publication_tables">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-replication-slots.html" title="54.19. pg_replication_slots">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.17. <code class="structname">pg_publication_tables</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.19. <code class="structname">pg_replication_slots</code></td></tr></table></div><div class="sect1" id="VIEW-PG-REPLICATION-ORIGIN-STATUS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.18. <code class="structname">pg_replication_origin_status</code> <a href="#VIEW-PG-REPLICATION-ORIGIN-STATUS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.22.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_replication_origin_status</code>
   contient des informations sur l'avancement du rejeu pour une certaine
   origine. Pour plus d'informations sur les origines de réplication,
   voir <a class="xref" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication">Chapitre 50</a>.
  </p><div class="table" id="id-1.10.5.22.4"><p class="title"><strong>Tableau 54.18. Colonnes de <code class="structname">pg_replication_origin_status</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_replication_origin_status" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">local_id</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin"><code class="structname">pg_replication_origin</code></a>.<code class="structfield">roident</code>)
       </p>
       <p>
        identifiant interne du nœud
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">external_id</code> <code class="type">text</code>
        (référence <a class="link" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin"><code class="structname">pg_replication_origin</code></a>.<code class="structfield">roname</code>)
       </p>
       <p>
        identifiant externe du nœud
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">remote_lsn</code> <code class="type">pg_lsn</code>
       </p>
       <p>
        Le LSN du nœud de l'origine jusqu'où les données ont été répliquées
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">local_lsn</code> <code class="type">pg_lsn</code>
       </p>
       <p>
        Le LSN de ce nœud auquel <code class="literal">remote_lsn</code> a été
        répliqué. Utilisé pour vider les enregistrements validés
        avant de sauvegarder les données sur disque lorsque la validation
        asynchrone des transactions est utilisée.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>