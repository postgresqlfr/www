<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.12. pg_collation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-class.html" title="53.11. pg_class" /><link rel="next" href="catalog-pg-constraint.html" title="53.13. pg_constraint" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_collation</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-class.html" title="53.11. pg_class">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-constraint.html" title="53.13. pg_constraint">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.11. <code class="structname">pg_class</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.13. <code class="structname">pg_constraint</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-COLLATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.12. <code class="structname">pg_collation</code> <a href="#CATALOG-PG-COLLATION" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.14.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_collation</code> décrit les
   collationnements disponibles, qui sont essentiellement des
   correspondances entre un nom SQL et des catégories de locales du
   système d'exploitation. Voir <a class="xref" href="collation.html" title="24.2. Support des collations">Section 24.2</a> pour plus
   d'informations.
  </p><div class="table" id="id-1.10.4.14.4"><p class="title"><strong>Tableau 53.12. Colonnes de <code class="structname">pg_collation</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_collation" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">collname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du collationnement (unique par schéma et encodage)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du schéma contenant ce collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collprovider</code> <code class="type">char</code>
       </p>
       <p>
        Fournisseur du collationnement : <code class="literal">d</code> = le
        défaut de la base de données, <code class="literal">c</code> = libc,
        <code class="literal">i</code> = icu
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collisdeterministic</code> <code class="type">bool</code>
       </p>
       <p>
        Est-ce que le collationnement est déterministe ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collencoding</code> <code class="type">int4</code>
       </p>
       <p>
        Encodage pour lequel le collationnement est disponible. -1
        s'il fonctionne pour tous les encodages
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collcollate</code> <code class="type">text</code>
       </p>
       <p>
        <code class="symbol">LC_COLLATE</code> pour ce collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collctype</code> <code class="type">text</code>
       </p>
       <p>
        <code class="symbol">LC_CTYPE</code> pour ce collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">colliculocale</code> <code class="type">text</code>
      </p>
      <p>
       Identifiant de la locale ICU pour cette collation
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">collicurules</code> <code class="type">text</code>
      </p>
      <p>
       règles de collation ICU pour cette collation
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collversion</code> <code class="type">text</code>
       </p>
       <p>
        Version spécifique au fournisseur du collationnement. C'est enregistré
        quand le collationnement est créé, puis vérifié quand il est utilisé,
        pour détecter les changements dans la définition du collationnement qui
        pourraient amener une corruption des données.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Notez que la clé unique de ce catalogue est (<code class="structfield">collname</code>,
   <code class="structfield">collencoding</code>, <code class="structfield">collnamespace</code>)
   et non pas seulement
   (<code class="structfield">collname</code>, <code class="structfield">collnamespace</code>).
   <span class="productname">PostgreSQL</span> ignore habituellement tous les
   collationnement qui n'ont pas de colonne
   <code class="structfield">collencoding</code> égale soit à l'encodage de
   la base de données en cours ou -1. La création de nouvelles entrées
   de même nom qu'une autre entrée dont
   <code class="structfield">collencoding</code> vaut -1 est interdite. Du
   coup, il suffit d'utiliser un nom SQL qualifié du schéma
   (<em class="replaceable"><code>schéma</code></em>.<em class="replaceable"><code>nom</code></em>)
   pour identifier un collationnement bien que cela ne soit pas unique
   d'après la définition du catalogue. Ce catalogue a été défini ainsi
   car <span class="application">initdb</span> le remplit au moment de
   l'initialisation de l'instance avec les entrées pour toutes les locales
   disponibles sur le système, donc il doit être capable de contenir les
   entrées de tous les encodages qui pourraient être utilisés dans
   l'instance.
  </p><p>
   Dans la base de données <code class="literal">template0</code>, il pourrait
   être utile de créer les collationnement dont l'encodage ne correspond
   pas à l'encodage de la base de données car ils pourraient correspondre
   aux encodages de bases de données créées par la suite à partir de ce
   modèle de base de données. Cela doit être fait manuellement
   actuellement.
  </p></div></div></body></html>