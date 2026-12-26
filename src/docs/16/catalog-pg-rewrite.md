<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.45. pg_rewrite</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin" /><link rel="next" href="catalog-pg-seclabel.html" title="53.46. pg_seclabel" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_rewrite</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-seclabel.html" title="53.46. pg_seclabel">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.44. <code class="structname">pg_replication_origin</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.46. <code class="structname">pg_seclabel</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-REWRITE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.45. <code class="structname">pg_rewrite</code> <a href="#CATALOG-PG-REWRITE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.47.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_rewrite</code> stocke les règles de
   réécriture pour les tables et les vues.
  </p><div class="table" id="id-1.10.4.47.4"><p class="title"><strong>Tableau 53.45. Colonnes de <code class="structname">pg_rewrite</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_rewrite" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rulename</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la règle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ev_class</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table sur laquelle porte la règle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ev_type</code> <code class="type">char</code>
       </p>
       <p>
        Type d'événement associé à la règle :
        1 = <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>,
        2 = <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a>,
        3 = <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>,
        4 = <a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ev_enabled</code> <code class="type">char</code>
       </p>
       <p>
        Contrôle l'exécution de la règle suivant le mode <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a>.
        <code class="literal">O</code> = la règle se déclenche dans les modes
        <span class="quote">« <span class="quote">origin</span> »</span> et <span class="quote">« <span class="quote">local</span> »</span>,
        <code class="literal">D</code> = la règle est désactivée,
        <code class="literal">R</code> = la règle s'exécute en mode <span class="quote">« <span class="quote">replica</span> »</span>,
        <code class="literal">A</code> = la règle s'exécute à chaque fois.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_instead</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit d'une règle <code class="literal">INSTEAD</code>
        (à la place de).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ev_qual</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbre d'expression (sous la forme d'une représentation
        <code class="function">nodeToString()</code>) pour la condition qualifiant la
        règle.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ev_action</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbre de requête (sous la forme d'une représentation
        <code class="function">nodeToString()</code>) pour l'action de la règle.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">pg_class.relhasrules</code>
    doit être vrai si une table possède une règle dans ce catalogue.
   </p></div></div></div></body></html>