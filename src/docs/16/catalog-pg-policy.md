<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.38. pg_policy</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-partitioned-table.html" title="53.37. pg_partitioned_table" /><link rel="next" href="catalog-pg-proc.html" title="53.39. pg_proc" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_policy</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-partitioned-table.html" title="53.37. pg_partitioned_table">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-proc.html" title="53.39. pg_proc">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.37. <code class="structname">pg_partitioned_table</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.39. <code class="structname">pg_proc</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-POLICY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.38. <code class="structname">pg_policy</code> <a href="#CATALOG-PG-POLICY" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.40.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_policy</code> stocke les politiques
   de sécurité niveau ligne pour les tables. Une politique inclue le
   type de commandes auquel elle s'applique (éventuellement toutes les
   commandes), les rôles auxquels elle s'applique, l'expression à ajouter
   comme barrière de sécurité aux requêtes qui incluent la table,
   et l'expression à ajouter comme option <code class="literal">WITH CHECK</code>
   aux requêtes qui tentent d'ajouter de nouvelles lignes à la table.
  </p><div class="table" id="id-1.10.4.40.4"><p class="title"><strong>Tableau 53.38. Colonnes de <code class="structname">pg_policy</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_policy" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">polname</code> <code class="type">name</code>
       </p>
       <p>
        Le nom de la politique de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">polrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La table à laquelle s'applique la politique de sécurité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">polcmd</code> <code class="type">char</code>
       </p>
       <p>
        Le type de commande auquel est appliqué la politique de sécurité :
        <code class="literal">r</code> pour <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>,
        <code class="literal">a</code> pour <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>,
        <code class="literal">w</code> pour <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a>,
        <code class="literal">d</code> pour <a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a>
        ou <code class="literal">*</code> pour tous
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">polpermissive</code> <code class="type">bool</code>
       </p>
       <p>
        La politique est-elle permissive ou restrictive ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">polroles</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Les rôles à qui est appliquée la politique de sécurité ;
        zéro signifie <code class="literal">PUBLIC</code>
        (et apparaît normalement seule dans le tableau)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">polqual</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        L'arbre de l'expression à ajouter aux barrières de sécurité pour les
        requêtes qui utilisent la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">polwithcheck</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        L'arbre de l'expression à ajouter aux qualifications WITH CHECK pour
        les requêtes qui tentent d'ajouter des lignes à la table
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    Les politiques de sécurité stockées dans
    <code class="structname">pg_policy</code> sont seulement appliquées lorsque
    <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relrowsecurity</code>
    est positionné pour leur table.
   </p></div></div></div></body></html>