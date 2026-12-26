<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.34. pg_operator</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-opclass.html" title="53.33. pg_opclass" /><link rel="next" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_operator</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-opclass.html" title="53.33. pg_opclass">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.33. <code class="structname">pg_opclass</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.35. <code class="structname">pg_opfamily</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-OPERATOR"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.34. <code class="structname">pg_operator</code> <a href="#CATALOG-PG-OPERATOR" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.36.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_operator</code> stocke les informations
   concernant les opérateurs. Voir la commande <a class="xref" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="refentrytitle">CREATE OPERATOR</span></a> et la <a class="xref" href="xoper.html" title="38.14. Opérateurs définis par l'utilisateur">Section 38.14</a> pour plus
   d'informations.
  </p><div class="table" id="id-1.10.4.36.4"><p class="title"><strong>Tableau 53.34. Colonnes de <code class="structname">pg_operator</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_operator" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprname</code> <code class="type">name</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprkind</code> <code class="type">char</code>
       </p>
       <p>
        <code class="literal">b</code> = opérateur infix (<span class="quote">« <span class="quote">les deux</span> »</span>) ou
        <code class="literal">l</code> = opérateur préfixe (<span class="quote">« <span class="quote">gauche</span> »</span>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprcanmerge</code> <code class="type">bool</code>
       </p>
       <p>
        L'opérateur supporte les jointures de fusion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprcanhash</code> <code class="type">bool</code>
       </p>
       <p>
        L'opérateur supporte les jointures par découpage
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprleft</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de l'opérande de gauche (zéro si opérateur préfixe)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprright</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de l'opérande de droite
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprresult</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type du résultat
        (zéro pour un opérateur <span class="quote">« <span class="quote">shell</span> »</span> pas encore défini)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprcom</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Commutateur de l'opérateur, s'il existe (zéro sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprnegate</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Négateur de l'opérateur, s'il existe (zéro sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprcode</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction codant l'opérateur
        (zéro pour un opérateur <span class="quote">« <span class="quote">shell</span> »</span> pas encore défini)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprrest</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction d'estimation de la sélectivité de restriction de
        l'opérateur (zéro sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oprjoin</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction d'estimation de la sélectivité de jointure de
        l'opérateur (zéro sinon)
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>