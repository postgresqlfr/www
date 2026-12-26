<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.28. pg_init_privs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-inherits.html" title="53.27. pg_inherits" /><link rel="next" href="catalog-pg-language.html" title="53.29. pg_language" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_init_privs</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-inherits.html" title="53.27. pg_inherits">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-language.html" title="53.29. pg_language">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.27. <code class="structname">pg_inherits</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.29. <code class="structname">pg_language</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-INIT-PRIVS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.28. <code class="structname">pg_init_privs</code> <a href="#CATALOG-PG-INIT-PRIVS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.30.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_init_privs</code> enregistre des
   informations sur les droits initiaux des objets dans le système. Il
   existe une entrée pour chaque objet de la base qui n'a pas sa
   configuration initiale des droits.
  </p><p>
   Les objets peuvent avoir des droits initiaux, soit en ayant ces droits
   configurés quand le système est initialisé (par
   <span class="application">initdb</span>) soit quand l'objet est créé lors d'un
   <a class="link" href="sql-createextension.html" title="CREATE EXTENSION"><code class="command">CREATE
   EXTENSION</code></a> et que le script de l'extension configure les
   droits initiaux en utilisant la commande <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a>. Notez
   que le système gère automatiquement l'enregistrement des droits lors de
   l'exécution du script de l'extension et que les auteurs d'extension ont juste
   besoin d'utiliser les commandes <code class="command">GRANT</code> et
   <code class="command">REVOKE</code> dans leur scripts pour que les droits soient
   enregistrés. La colonne <code class="literal">privtype</code> indique si le droit
   initial a été configuré par <span class="application">initdb</span> ou par une
   commande <code class="command">CREATE EXTENSION</code>.
  </p><p>
   Les objects qui ont des droits initiaux configurés par
   <span class="application">initdb</span> auront des entrées où
   <code class="literal">privtype</code> vaut <code class="literal">'i'</code> alors que les
   objets qui ont des droits initiaux configurés par <code class="command">CREATE
    EXTENSION</code> auront des entrées dont <code class="literal">privtype</code>
   vaut <code class="literal">'e'</code>.
  </p><div class="table" id="id-1.10.4.30.6"><p class="title"><strong>Tableau 53.28. Colonnes de <code class="structname">pg_init_privs</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_init_privs" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objoid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet spécifié
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue spécifique où se trouve l'objet
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour une colonne de table, c'est le numéro de la colonne
        (<code class="structfield">objoid</code> et <code class="structfield">classoid</code>
        font référence à la table elle-même). Pour tous les autres types
        d'objet, cette colonne vaut zéro.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privtype</code> <code class="type">char</code>
       </p>
       <p>
        Un code définissant le type de droit initial pour cet objet ;
        voir le texte.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">initprivs</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Les droits d'accès initiaux ; voir <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>
        pour les détails
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>