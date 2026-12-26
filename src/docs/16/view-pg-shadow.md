<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.25. pg_shadow</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-settings.html" title="54.24. pg_settings" /><link rel="next" href="view-pg-shmem-allocations.html" title="54.26. pg_shmem_allocations" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_shadow</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-settings.html" title="54.24. pg_settings">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-shmem-allocations.html" title="54.26. pg_shmem_allocations">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.24. <code class="structname">pg_settings</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.26. <code class="structname">pg_shmem_allocations</code></td></tr></table></div><div class="sect1" id="VIEW-PG-SHADOW"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.25. <code class="structname">pg_shadow</code> <a href="#VIEW-PG-SHADOW" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.29.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_shadow</code> existe pour des raisons de
   compatibilité ascendante : elle émule un catalogue qui a existé avant
   la version 8.1 de <span class="productname">PostgreSQL</span>. Elle affiche les
   propriétés de tous les rôles marqués <code class="structfield">rolcanlogin</code>
   dans <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.
  </p><p>
   Cette table tire son nom de la nécessité de ne pas être publiquement
   lisible, car elle contient les mots de passe.
   <a class="link" href="view-pg-user.html" title="54.33. pg_user"><code class="structname">pg_user</code></a>
   est une vue sur <code class="structname">pg_shadow</code>, publiquement
   accessible, car elle masque le contenu du champ de mot de passe.
  </p><div class="table" id="id-1.10.5.29.5"><p class="title"><strong>Tableau 54.25. Colonnes de <code class="structname">pg_shadow</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_shadow" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Nom de l'utilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usesysid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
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
        Mot de passe chiffré ; NULL si aucun. Voir
        <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>
        pour des détails sur le stockage des mots de passe chiffrés.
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
        Valeurs de session par défaut des variables de configuration
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>