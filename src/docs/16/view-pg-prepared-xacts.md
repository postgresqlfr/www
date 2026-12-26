<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.16. pg_prepared_xacts</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-prepared-statements.html" title="54.15. pg_prepared_statements" /><link rel="next" href="view-pg-publication-tables.html" title="54.17. pg_publication_tables" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_prepared_xacts</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-prepared-statements.html" title="54.15. pg_prepared_statements">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-publication-tables.html" title="54.17. pg_publication_tables">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.15. <code class="structname">pg_prepared_statements</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.17. <code class="structname">pg_publication_tables</code></td></tr></table></div><div class="sect1" id="VIEW-PG-PREPARED-XACTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.16. <code class="structname">pg_prepared_xacts</code> <a href="#VIEW-PG-PREPARED-XACTS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.20.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_prepared_xacts</code> affiche les informations
   concernant les transactions actuellement préparées pour une validation en deux
   phases (voir
   <a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>
   pour les détails).
  </p><p>
   <code class="structname">pg_prepared_xacts</code> contient une ligne par
   transaction préparée. L'entrée est supprimée quand la transaction est
   validée ou annulée.
  </p><div class="table" id="id-1.10.5.20.5"><p class="title"><strong>Tableau 54.16. Colonnes de <code class="structname">pg_prepared_xacts</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_prepared_xacts" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">transaction</code> <code class="type">xid</code>
       </p>
       <p>
        L'identifiant numérique de la transaction préparée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">gid</code> <code class="type">text</code>
       </p>
       <p>
        L'identifiant global de transaction assigné à la transaction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prepared</code> <code class="type">timestamptz</code>
       </p>
       <p>
        L'heure de préparation de la transaction pour validation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">owner</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Le nom de l'utilisateur qui a exécuté la transaction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">database</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-database.html" title="53.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">datname</code>)
       </p>
       <p>
        Nom de la base de données dans laquelle a été exécutée la transaction
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Lors d'un accès à la vue <code class="structname">pg_prepared_xacts</code>,
   les structures de données du
   gestionnaire interne des transactions sont momentanément verrouillées et
   une copie de la vue est faite pour affichage. Ceci assure que la vue
   produit un ensemble cohérent de résultats tout en ne bloquant pas les
   opérations normales plus longtemps que nécessaire. Néanmoins, si la vue
   est accédée fréquemment, les performances de la base de données peuvent
   être impactées.
  </p></div></div></body></html>