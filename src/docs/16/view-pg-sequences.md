<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.23. pg_sequences</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-seclabels.html" title="54.22. pg_seclabels" /><link rel="next" href="view-pg-settings.html" title="54.24. pg_settings" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_sequences</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-seclabels.html" title="54.22. pg_seclabels">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-settings.html" title="54.24. pg_settings">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.22. <code class="structname">pg_seclabels</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.24. <code class="structname">pg_settings</code></td></tr></table></div><div class="sect1" id="VIEW-PG-SEQUENCES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.23. <code class="structname">pg_sequences</code> <a href="#VIEW-PG-SEQUENCES" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.27.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_sequences</code> fournit un accès aux
   informations utiles sur chaque séquence de la base.
  </p><div class="table" id="id-1.10.5.27.4"><p class="title"><strong>Tableau 54.23. Colonnes de <code class="structname">pg_sequences</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_sequences" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">schemaname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">nspname</code>)
       </p>
       <p>
        Nom du schéma contenant la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sequencename</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relname</code>)
       </p>
       <p>
        Nom de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sequenceowner</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Nom du propriétaire de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data_type</code> <code class="type">regtype</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">start_value</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur de démarrage de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">min_value</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur minimale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">max_value</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur maximale de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">increment_by</code> <code class="type">int8</code>
       </p>
       <p>
        Valeur d'incrément de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">cycle</code> <code class="type">bool</code>
       </p>
       <p>
        La séquence fait-elle un cycle ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">cache_size</code> <code class="type">int8</code>
       </p>
       <p>
        Taille du cache de la séquence
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">last_value</code> <code class="type">int8</code>
       </p>
       <p>
        La dernière valeur écrite sur disque de la séquence. Si le cache
        est utilisé, cette valeur peut être supérieure à la dernière valeur
        renvoyée par la séquence.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La colonne <code class="structfield">last_value</code> vaudra NULL si une des
   conditions suivantes est vraie :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      La séquence n'a pas encore été lue.
     </p></li><li class="listitem"><p>
      L'utilisateur actuel n'a pas le droit <code class="literal">USAGE</code> ou
      <code class="literal">SELECT</code> sur la séquence.
     </p></li><li class="listitem"><p>
      La séquence n'est pas journalisée et le server est un secondaire.
     </p></li></ul></div><p>
  </p></div></div></body></html>