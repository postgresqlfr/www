<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.4. pg_amop</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-am.html" title="53.3. pg_am" /><link rel="next" href="catalog-pg-amproc.html" title="53.5. pg_amproc" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_amop</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-am.html" title="53.3. pg_am">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-amproc.html" title="53.5. pg_amproc">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.3. <code class="structname">pg_am</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.5. <code class="structname">pg_amproc</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-AMOP"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.4. <code class="structname">pg_amop</code> <a href="#CATALOG-PG-AMOP" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.6.2" class="indexterm"></a><p> Le catalogue <code class="structname">pg_amop</code> stocke les
   informations concernant les opérateurs associés aux familles
   d'opérateurs des méthodes d'accès aux index. Il y a une ligne pour
   chaque opérateur membre d'une famille. Un membre d'une famille peut
   être soit un opérateur de <em class="firstterm">recherche</em> soit un
   opérateur de <em class="firstterm">tri</em>. Un opérateur peut apparaître
   dans plus d'une famille, mais ne peut pas apparaître dans plus d'une
   position à l'intérieur d'une famille.
  </p><div class="table" id="id-1.10.4.6.4"><p class="title"><strong>Tableau 53.4. Colonnes de <code class="structname">pg_amop</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_amop" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">amopfamily</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amoplefttype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données en entrée, côté gauche, de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amoprighttype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données en entrée, côté droit, de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopstrategy</code> <code class="type">int2</code>
       </p>
       <p>
        Numéro de stratégie d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amoppurpose</code> <code class="type">char</code>
       </p>
       <p>
        But de l'opérateur, soit <code class="literal">s</code> pour
        recherche soit <code class="literal">o</code> pour tri
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopopr</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopmethod</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-am.html" title="53.3. pg_am"><code class="structname">pg_am</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Méthode d'accès à l'index pour cette famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopsortfamily</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La famille d'opérateur B-tree utilisée par cette entrée pour
        trier s'il s'agit d'un opérateur de tri ; zéro s'il s'agit
        d'un opérateur de recherche
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Un opérateur de <span class="quote">« <span class="quote">recherche</span> »</span> indique qu'un index de cet
   opérateur peut être utilisé pour rechercher toutes les lignes
   satisfaisant une clause <code class="literal">WHERE</code>
   <em class="replaceable"><code>colonne_indexée</code></em>
   <em class="replaceable"><code>opérateur</code></em>
   <em class="replaceable"><code>constante</code></em>. Cet opérateur doit évidemment
   renvoyer un booléen et le type de l'entrée gauche doit correspondre
   au type de données de la colonne de l'index.
  </p><p>
   Un opérateur de <span class="quote">« <span class="quote">tri</span> »</span> indique qu'un index de cette
   famille d'opérateur peut être parcouru pour renvoyer les lignes dans
   l'ordre représenté par une clause
   <code class="literal">ORDER BY</code>
   <em class="replaceable"><code>colonne_indexée</code></em>
   <em class="replaceable"><code>opérateur</code></em>
   <em class="replaceable"><code>constante</code></em>. Cet opérateur peut renvoyer
   tout type de données triable, bien que le type de l'entrée gauche doit
   correspondre au type de données de la colonne de l'index. La
   sémantique exacte de la clause <code class="literal">ORDER BY</code> est
   spécifié par la colonne <code class="structfield">amopsortfamily</code> qui
   doit référencer une famille d'opérateur B-tree pour le type de
   résultat de l'opérateur.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Actuellement, il est supposé que l'ordre de tri pour un opérateur de
    tri est celui par défaut de la famille d'opérateur référencée,
    c'est-à-dire <code class="literal">ASC NULLS LAST</code>. Ceci pourrait changer
    en ajoutant des colonnes supplémentaires pour y indiquer explicitement
    les options de tri.
   </p></div><p>
   Une entrée dans <code class="structfield">amopmethod</code> doit correspondre
   au <code class="structfield">opfmethod</code> de sa famille d'opérateur parent
   (l'inclusion de <code class="structfield">amopmethod</code> à ce niveau est une dénormalisation
   intentionnelle de la structure du catalogue pour des raisons de performance).
   De plus, <code class="structfield">amoplefttype</code> et
   <code class="structfield">amoprighttype</code> doivent correspondre aux champs
   <code class="structfield">oprleft</code> et <code class="structfield">oprright</code>
   de l'entrée <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>
   référencée.
  </p></div></div></body></html>