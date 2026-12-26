<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.23. pg_foreign_data_wrapper</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-extension.html" title="53.22. pg_extension" /><link rel="next" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_foreign_data_wrapper</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-extension.html" title="53.22. pg_extension">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.22. <code class="structname">pg_extension</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.24. <code class="structname">pg_foreign_server</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-FOREIGN-DATA-WRAPPER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.23. <code class="structname">pg_foreign_data_wrapper</code> <a href="#CATALOG-PG-FOREIGN-DATA-WRAPPER" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.25.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_foreign_data_wrapper</code> stocke les
   définitions des wrappers de données distantes. Un wrapper de données distantes
   est le mécanisme par lequel des données externes, stockées sur des serveurs
   distants, sont accédées.
  </p><div class="table" id="id-1.10.4.25.4"><p class="title"><strong>Tableau 53.23. Colonnes de <code class="structname">pg_foreign_data_wrapper</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_foreign_data_wrapper" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">fdwname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du wrapper de données distantes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">fdwowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du wrapper de données distantes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">fdwhandler</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Référence une fonction de gestion responsable de la fourniture
        de routines d'exécution pour le wrapper de données distantes.
        Zéro si aucune fonction n'est fournie.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">fdwvalidator</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Référence le validateur de fonction qui est responsable de vérifier la
        validité des options passées au wrapper de données distantes,
        ainsi que les options des serveurs distants et les correspondances
        utilisateurs du wrapper de données distantes. Zéro si aucun validateur n'est fourni.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">fdwacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>
        pour plus de détails
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">fdwoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options spécifiques pour un wrapper de données distantes, sous la forme de chaînes
        <span class="quote">« <span class="quote">motclé=valeur</span> »</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>