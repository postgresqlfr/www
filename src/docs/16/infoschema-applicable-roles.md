<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.5. applicable_roles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-administrable-role-authorizations.html" title="37.4. administrable_role_authorizations" /><link rel="next" href="infoschema-attributes.html" title="37.6. attributes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">applicable_roles</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-administrable-role-authorizations.html" title="37.4. administrable_role_authorizations">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-attributes.html" title="37.6. attributes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.4. <code class="literal">administrable_role_authorizations</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.6. <code class="literal">attributes</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-APPLICABLE-ROLES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.5. <code class="literal">applicable_roles</code> <a href="#INFOSCHEMA-APPLICABLE-ROLES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">applicable_roles</code> identifie tous les rôles dont
   l'utilisateur courant peut utiliser les droits. Cela signifie qu'il y a
   certaines chaînes de délégation des droits de l'utilisateur courant au
   rôle en question. L'utilisateur lui-même est un rôle applicable.
   L'ensemble de rôles applicables est habituellement utilisé pour la
   vérification des droits.
   <a id="id-1.7.6.9.2.2" class="indexterm"></a>
   <a id="id-1.7.6.9.2.3" class="indexterm"></a>
  </p><div class="table" id="id-1.7.6.9.3"><p class="title"><strong>Tableau 37.3. Colonnes de <code class="structname">applicable_roles</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de applicable_roles" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle à qui cette appartenance a été donnée (peut être
        l'utilisateur courant ou un rôle différent dans le cas d'appartenances
        de rôles imbriquées)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">role_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom d'un rôle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le bénéficiaire a l'option ADMIN sur le rôle,
        <code class="literal">NO</code> dans le cas contraire
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>