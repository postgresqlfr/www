<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.33. pg_user</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-timezone-names.html" title="54.32. pg_timezone_names" /><link rel="next" href="view-pg-user-mappings.html" title="54.34. pg_user_mappings" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_user</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-timezone-names.html" title="54.32. pg_timezone_names">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-user-mappings.html" title="54.34. pg_user_mappings">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.32. <code class="structname">pg_timezone_names</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.34. <code class="structname">pg_user_mappings</code></td></tr></table></div><div class="sect1" id="VIEW-PG-USER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.33. <code class="structname">pg_user</code> <a href="#VIEW-PG-USER" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.37.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_user</code> fournit un accès aux informations
   concernant les utilisateurs de la base de données. C'est une simple vue
   publiquement lisible de
   <a class="link" href="view-pg-shadow.html" title="54.25. pg_shadow"><code class="structname">pg_shadow</code></a>
   qui masque la valeur du champ de mot de passe.
  </p><div class="table" id="id-1.10.5.37.4"><p class="title"><strong>Tableau 54.33. Colonnes de <code class="structname">pg_user</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_user" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usename</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'utilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usesysid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de l'utilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usecreatedb</code> <code class="type">bool</code>
       </p>
       <p>
        L'utilisateur peut créer des bases de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usesuper</code> <code class="type">bool</code>
       </p>
       <p>
        L'utilisateur est un superutilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">userepl</code> <code class="type">bool</code>
       </p>
       <p>
        L'utilisateur peut initier une réplication en flux et peut faire entrer
        le système en mode sauvegarde et l'en faire sortir.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usebypassrls</code> <code class="type">bool</code>
       </p>
       <p>
        L'utilisateur passe outre toutes les politiques de sécurité niveau ligne, voir
        <a class="xref" href="ddl-rowsecurity.html" title="5.8. Politiques de sécurité niveau ligne">Section 5.8</a> pour plus d'informations.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">passwd</code> <code class="type">text</code>
       </p>
       <p>
        Ce n'est pas le mot de passe (toujours <code class="literal">********</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">valuntil</code> <code class="type">timestamptz</code>
       </p>
       <p>
        Estampille temporelle d'expiration du mot de passe (utilisée
        uniquement pour l'authentification par mot de passe)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">useconfig</code> <code class="type">text[]</code>
       </p>
       <p>
        Variables d'exécution par défaut de la session
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>