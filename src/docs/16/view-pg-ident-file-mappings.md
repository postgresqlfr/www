<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.10. pg_ident_file_mappings</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-hba-file-rules.html" title="54.9. pg_hba_file_rules" /><link rel="next" href="view-pg-indexes.html" title="54.11. pg_indexes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_ident_file_mappings</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-hba-file-rules.html" title="54.9. pg_hba_file_rules">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-indexes.html" title="54.11. pg_indexes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.9. <code class="structname">pg_hba_file_rules</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.11. <code class="structname">pg_indexes</code></td></tr></table></div><div class="sect1" id="VIEW-PG-IDENT-FILE-MAPPINGS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.10. <code class="structname">pg_ident_file_mappings</code> <a href="#VIEW-PG-IDENT-FILE-MAPPINGS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.14.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_ident_file_mappings</code> fournit un résumé du
   contenu du fichier de configuration des correspondances des noms
   d'utilisateur, <a class="link" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs"><code class="filename">pg_ident.conf</code></a>. Une
   ligne apparaît dans cette vue pour chaque ligne du fichier qui n'est ni vide
   ni un commentaire, avec des annotations indiquant si la carte peut être
   appliquée avec succès.
  </p><p>
   Cette vue peut être utile pour vérifier si les modifications prévues dans le
   fichier de configuration des authentifications fonctionneront ou pour
   diagnostique un échec précédent. Notez que cette vue donne des informations
   sur le contenu <span class="emphasis"><em>actuel</em></span> du fichier, et non pas sur ce qui
   a été chargé en dernier par le serveur.
  </p><p>
   Par défaut, la vue <code class="structname">pg_ident_file_mappings</code> peut seulement
   être lue par les superutilisateurs.
  </p><div class="table" id="id-1.10.5.14.6"><p class="title"><strong>Tableau 54.10. Colonnes de <code class="structname">pg_ident_file_mappings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_ident_file_mappings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">map_number</code> <code class="type">int4</code>
      </p>
      <p>
       Numéro de cette carte, par ordre de priorité, si valide,
       sinon <code class="literal">NULL</code>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">file_name</code> <code class="type">text</code>
      </p>
      <p>
       Nom du fichier contenant cette carte
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">line_number</code> <code class="type">int4</code>
      </p>
      <p>
       Numéro de ligne de cette carte dans <code class="filename">file_name</code>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">map_name</code> <code class="type">text</code>
      </p>
      <p>
       Nom de la carte
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">sys_name</code> <code class="type">text</code>
      </p>
      <p>
       Nom d'utilisateur détectée du client
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">pg_username</code> <code class="type">text</code>
      </p>
      <p>
       Nom d'utilisateur PostgreSQL démandé
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">error</code> <code class="type">text</code>
      </p>
      <p>
       Si non <code class="literal">NULL</code>, message d'erreur indiquant pourquoi
       cette ligne n'a pas été traitée
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Habituellement, une ligne reflétant un enregistrement incorrect aura des
   valeurs uniquement pour les champs <code class="structfield">line_number</code> et
   <code class="structfield">error</code>.
  </p><p>
   Voir <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a> pour plus d'informations sur la
   configuration de l'authentification des clients.
  </p></div></div></body></html>