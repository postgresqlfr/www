<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.20. pg_roles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-replication-slots.html" title="54.19. pg_replication_slots" /><link rel="next" href="view-pg-rules.html" title="54.21. pg_rules" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_roles</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-replication-slots.html" title="54.19. pg_replication_slots">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-rules.html" title="54.21. pg_rules">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.19. <code class="structname">pg_replication_slots</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.21. <code class="structname">pg_rules</code></td></tr></table></div><div class="sect1" id="VIEW-PG-ROLES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.20. <code class="structname">pg_roles</code> <a href="#VIEW-PG-ROLES" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.24.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_roles</code> fournit un accès aux informations
   des rôles de base de données. C'est tout simplement une vue accessible
   de <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a> qui
   n'affiche pas le champ du mot de passe.
  </p><div class="table" id="id-1.10.5.24.4"><p class="title"><strong>Tableau 54.20. Colonnes de <code class="structname">pg_roles</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_roles" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du rôle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolsuper</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle est un superutilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolinherit</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle hérite automatiquement des droits des rôles dont il est
        membre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolcreaterole</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle peut créer d'autres rôles
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolcreatedb</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle peut créer des bases de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolcanlogin</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle peut se connecter, c'est-à-dire que ce rôle peut être indiqué
        comme identifiant initial d'autorisation de session.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolreplication</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle est un rôle de réplication. Ce type de rôle peut initier des
        connexions de réplication et créer/supprimer des slots de réplication.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolconnlimit</code> <code class="type">int4</code>
       </p>
       <p>
        Pour les rôles autorisés à se connecter, ceci indique le nombre
        maximum de connexions concurrentes autorisées par rôle. -1
        signifie qu'il n'y a pas de limite.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolpassword</code> <code class="type">text</code>
       </p>
       <p>
        Ce n'est pas le mot de passe (toujours
        <code class="literal">********</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolvaliduntil</code> <code class="type">timestamptz</code>
       </p>
       <p>
        Estampille temporelle d'expiration du mot de passe (utilisée
        uniquement pour l'authentification par mot de passe) ; NULL s'il
        est indéfiniment valable
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolbypassrls</code> <code class="type">bool</code>
       </p>
       <p>
        Contourne toutes les politiques de sécurité niveau ligne. Voir
        <a class="xref" href="ddl-rowsecurity.html" title="5.8. Politiques de sécurité niveau ligne">Section 5.8</a> pour plus d'informations.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolconfig</code> <code class="type">text[]</code>
       </p>
       <p>
        Valeurs par défaut de certaines variables spécifiques pour
        ce rôle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant du rôle
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>