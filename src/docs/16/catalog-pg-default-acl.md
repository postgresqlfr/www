<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.17. pg_default_acl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-db-role-setting.html" title="53.16. pg_db_role_setting" /><link rel="next" href="catalog-pg-depend.html" title="53.18. pg_depend" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_default_acl</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-db-role-setting.html" title="53.16. pg_db_role_setting">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-depend.html" title="53.18. pg_depend">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.16. <code class="structname">pg_db_role_setting</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.18. <code class="structname">pg_depend</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-DEFAULT-ACL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.17. <code class="structname">pg_default_acl</code> <a href="#CATALOG-PG-DEFAULT-ACL" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.19.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_default_acl</code> enregistre les droits
   initiaux à affecter aux nouveaux objets créés.
  </p><div class="table" id="id-1.10.4.19.4"><p class="title"><strong>Tableau 53.17. Colonnes de <code class="structname">pg_default_acl</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_default_acl" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">defaclrole</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du rôle associé à cette entrée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">defaclnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du schéma associé à cette entrée, zéro si aucun
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">defaclobjtype</code> <code class="type">char</code>
       </p>
       <p>
        Type de l'objet pour cette entrée :
        <code class="literal">r</code> = relation (table, vue),
        <code class="literal">S</code> = séquence,
        <code class="literal">f</code> = fonction,
        <code class="literal">T</code> = type,
        <code class="literal">n</code> = schéma
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">defaclacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès qu'auront les nouveaux objets de ce type
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Une entrée <code class="structname">pg_default_acl</code> affiche les droits
   initiaux affectés à un objet appartenant à l'utilisateur indiqué. Il existe
   actuellement deux types d'entrées : des entrées <span class="quote">« <span class="quote">globales</span> »</span>
   avec <code class="structfield">defaclnamespace</code> = zéro, et des entrées
   <span class="quote">« <span class="quote">par schéma</span> »</span> qui référencent un schéma. Si une entrée globale
   est présente, alors elle <span class="emphasis"><em>surcharge</em></span> les droits par
   défaut codés en dur pour le type de l'objet. Une entrée par schéma, si
   présente, représente les droits à <span class="emphasis"><em>ajouter</em></span> aux droits
   par défaut globaux ou aux droits codés en dur.
  </p><p>
   Notez que quand une entrée de droits (ACL) dans un autre catalogue est NULL,
   cela veut dire que les droits par défaut codés en dur sont utilisés pour
   cet objet, et <span class="emphasis"><em>non pas</em></span> ce qui pourrait être dans
   <code class="structname">pg_default_acl</code> à ce moment.
   <code class="structname">pg_default_acl</code> est seulement consulté durant la
   création de l'objet.
  </p></div></div></body></html>