<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.16. pg_db_role_setting</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-database.html" title="53.15. pg_database" /><link rel="next" href="catalog-pg-default-acl.html" title="53.17. pg_default_acl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_db_role_setting</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-database.html" title="53.15. pg_database">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-default-acl.html" title="53.17. pg_default_acl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.15. <code class="structname">pg_database</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.17. <code class="structname">pg_default_acl</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-DB-ROLE-SETTING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.16. <code class="structname">pg_db_role_setting</code> <a href="#CATALOG-PG-DB-ROLE-SETTING" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.18.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_db_role_setting</code> enregistre les
   valeurs par défaut qui ont été configurées pour les variables de
   configuration, pour chaque combinaison de rôle et de base.
  </p><p>
   Contrairement à la plupart des catalogues systèmes,
   <code class="structname">pg_db_role_setting</code> est partagé parmi toutes les
   bases de données de l'instance : il n'existe qu'une copie de
   <code class="structname">pg_db_role_setting</code> par instance, pas une par base
   de données.
  </p><div class="table" id="id-1.10.4.18.5"><p class="title"><strong>Tableau 53.16. Colonnes de <code class="structname">pg_db_role_setting</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_db_role_setting" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setdatabase</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-database.html" title="53.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de la base de données pour laquelle la configuration est
        applicable ; zéro si cette configuration n'est pas spécifique à
        une base de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setrole</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du rôle pour laquelle la configuration est applicable ;
        zéro si cette configuration n'est pas spécifique à un rôle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setconfig</code> <code class="type">text[]</code>
       </p>
       <p>
        Valeurs par défaut pour les variables de configuration
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>