<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.3. pg_available_extension_versions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-available-extensions.html" title="54.2. pg_available_extensions" /><link rel="next" href="view-pg-backend-memory-contexts.html" title="54.4. pg_backend_memory_contexts" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_available_extension_versions</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-available-extensions.html" title="54.2. pg_available_extensions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-backend-memory-contexts.html" title="54.4. pg_backend_memory_contexts">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.2. <code class="structname">pg_available_extensions</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.4. <code class="structname">pg_backend_memory_contexts</code></td></tr></table></div><div class="sect1" id="VIEW-PG-AVAILABLE-EXTENSION-VERSIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.3. <code class="structname">pg_available_extension_versions</code> <a href="#VIEW-PG-AVAILABLE-EXTENSION-VERSIONS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.7.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_available_extension_versions</code> liste
   les versions spécifiques des extensions disponibles sur cette
   installation. Voir aussi le catalogue <a class="link" href="catalog-pg-extension.html" title="53.22. pg_extension"><code class="structname">pg_extension</code></a>
   qui affiche les extensions actuellement installées.
  </p><div class="table" id="id-1.10.5.7.4"><p class="title"><strong>Tableau 54.3. Colonnes de <code class="structname">pg_available_extension_versions</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_available_extension_versions" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'extension
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">version</code> <code class="type">text</code>
       </p>
       <p>
        Nom de la version
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">installed</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si cette version de l'extension est actuellement
        installée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">superuser</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si seuls les superutilisateurs sont autorisés à
        installer cette extension
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trusted</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si l'extension peut être installé par des utilisateurs
        n'ayant pas l'attribut <code class="literal">SUPERUSER</code> avec les
        droits appropriés
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relocatable</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si l'extension peut être déplacée dans un autre
        schéma
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schema</code> <code class="type">name</code>
       </p>
       <p>
        Nom du schéma dans lequel l'extension doit être installée
        ou <code class="literal">NULL</code> si elle est déplaçable partiellement
        ou complètement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">requires</code> <code class="type">name[]</code>
       </p>
       <p>
        Noms des extensions requises, ou <code class="literal">NULL</code> si
        aucune extension supplémentaire n'est nécessaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">comment</code> <code class="type">text</code>
       </p>
       <p>
        Chaîne de commentaire provenant du fichier de contrôle de
        l'extension
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La vue <code class="structname">pg_available_extension_versions</code> est
   en lecture seule.
  </p></div></div></body></html>