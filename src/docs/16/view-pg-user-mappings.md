<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.34. pg_user_mappings</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-user.html" title="54.33. pg_user" /><link rel="next" href="view-pg-views.html" title="54.35. pg_views" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_user_mappings</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-user.html" title="54.33. pg_user">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-views.html" title="54.35. pg_views">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.33. <code class="structname">pg_user</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.35. <code class="structname">pg_views</code></td></tr></table></div><div class="sect1" id="VIEW-PG-USER-MAPPINGS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.34. <code class="structname">pg_user_mappings</code> <a href="#VIEW-PG-USER-MAPPINGS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.38.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_user_mappings</code> donne accès aux informations
   sur les correspondances d'utilisateurs. C'est essentiellement une vue
   accessible à tous sur
   <a class="link" href="catalog-pg-user-mapping.html" title="53.65. pg_user_mapping"><code class="structname">pg_user_mapping</code></a>
   qui cache le champ d'options si l'utilisateur n'a pas le droit de l'utiliser.
  </p><div class="table" id="id-1.10.5.38.4"><p class="title"><strong>Tableau 54.34. Colonnes de <code class="structname">pg_user_mappings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_user_mappings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">umid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-user-mapping.html" title="53.65. pg_user_mapping"><code class="structname">pg_user_mapping</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la correspondance d'utilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srvid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server"><code class="structname">pg_foreign_server</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du serveur distant qui contient cette correspondance
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srvname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-foreign-server.html" title="53.24. pg_foreign_server"><code class="structname">pg_foreign_server</code></a>.<code class="structfield">srvname</code>)
       </p>
       <p>
        Nom du serveur distant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">umuser</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du rôle local mis en correspondance, zéro si la correspondance
        d'utilisateur est public
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usename</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'utilisateur local à mettre en correspondance
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">umoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options spécifiques à la correspondance d'utilisateurs, sous la forme
        de chaînes <span class="quote">« <span class="quote">motclé=valeur</span> »</span>.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour protéger les mots de passe enregistrés comme option d'une
   correspondance d'utilisateur, la colonne
   <code class="structfield">umoptions</code> sera renvoyée NULL sauf dans les cas
   suivants :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      l'utilisateur courant est l'utilisateur concerné par la correspondance
      et est le propriétaire du serveur ou détient le droit
      <code class="literal">USAGE</code> sur ce serveur ;
     </p></li><li class="listitem"><p>
      l'utilisateur courant est le propriétaire du serveur et la correspondance
      est pour <code class="literal">PUBLIC</code> ;
     </p></li><li class="listitem"><p>
      l'utilisateur courant est un superutilisateur.
     </p></li></ul></div><p>
  </p></div></div></body></html>