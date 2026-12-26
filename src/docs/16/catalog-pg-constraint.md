<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.13. pg_constraint</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-collation.html" title="53.12. pg_collation" /><link rel="next" href="catalog-pg-conversion.html" title="53.14. pg_conversion" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_constraint</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-collation.html" title="53.12. pg_collation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-conversion.html" title="53.14. pg_conversion">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.12. <code class="structname">pg_collation</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.14. <code class="structname">pg_conversion</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-CONSTRAINT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.13. <code class="structname">pg_constraint</code> <a href="#CATALOG-PG-CONSTRAINT" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.15.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_constraint</code> stocke les vérifications,
   clés primaires, clés uniques, étrangères et d'exclusion des tables. (Les
   contraintes de
   colonnes ne sont pas traitées de manière particulière. Elles sont
   équivalentes à des contraintes de tables.) Les contraintes NOT NULL sont
   représentées dans le catalogue
   <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>,
   pas ici.
  </p><p>
   Les triggers de contraintes définies par des utilisateurs (créés avec
   <a class="link" href="sql-createtrigger.html" title="CREATE TRIGGER"> <code class="command">CREATE CONSTRAINT
   TRIGGER</code></a>) ont aussi une entrée dans cette table.
  </p><p>
   Les contraintes de vérification de domaine sont également stockées dans
   ce catalogue.
  </p><div class="table" id="id-1.10.4.15.6"><p class="title"><strong>Tableau 53.13. Colonnes de <code class="structname">pg_constraint</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_constraint" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">conname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la contrainte (pas nécessairement unique !)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">connamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient la contrainte.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">contype</code> <code class="type">char</code>
       </p>
       <p>
        <code class="literal">c</code> = contrainte de vérification,
        <code class="literal">f</code> = contrainte de clé étrangère,
        <code class="literal">p</code> = contrainte de clé primaire,
        <code class="literal">u</code> = contrainte d'unicité,
        <code class="literal">t</code> = contrainte trigger,
        <code class="literal">x</code> = contrainte d'exclusion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">condeferrable</code> <code class="type">bool</code>
       </p>
       <p>
        La contrainte peut-elle être retardée
        (<span class="foreignphrase"><em class="foreignphrase">deferable</em></span>) ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">condeferred</code> <code class="type">bool</code>
       </p>
       <p>
        La contrainte est-elle retardée par défaut ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">convalidated</code> <code class="type">bool</code>
       </p>
       <p>
        La contrainte a-t-elle été validée ? actuellement,
        peut seulement valoir false pour les clés étrangères et les contraintes
        CHECK
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table à laquelle appartient la contrainte ; zéro si ce n'est pas
        une contrainte de table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">contypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Domaine auquel appartient la contrainte ; zéro si ce n'est pas
        une contrainte de domaine.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conindid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'index qui force cette contrainte (unique, clé primaire, clé
        étrangère, d'exclusion) ; sinon zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conparentid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-constraint.html" title="53.13. pg_constraint"><code class="structname">pg_constraint</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La contrainte correspondante dans la table partitionnée parent si
        c'est une contrainte dans une partition ; sinon zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Si c'est une clé étrangère, la table référencée ; sinon zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confupdtype</code> <code class="type">char</code>
       </p>
       <p>
        Code de l'action de mise à jour de la clé étrangère :
        <code class="literal">a</code> = no action,
        <code class="literal">r</code> = restrict,
        <code class="literal">c</code> = cascade,
        <code class="literal">n</code> = set null,
        <code class="literal">d</code> = set default
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confdeltype</code> <code class="type">char</code>
       </p>
       <p>
        Code de l'action de suppression de clé étrangère :
        <code class="literal">a</code> = no action,
        <code class="literal">r</code> = restrict,
        <code class="literal">c</code> = cascade,
        <code class="literal">n</code> = set null,
        <code class="literal">d</code> = set default
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confmatchtype</code> <code class="type">char</code>
       </p>
       <p>
        Type de concordance de la clé étrangère :
        <code class="literal">f</code> = full,
        <code class="literal">p</code> = partial,
        <code class="literal">s</code> = simple
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conislocal</code> <code class="type">bool</code>
       </p>
       <p>
        Cette contrainte est définie localement dans la relation. Notez qu'une
        contrainte peut être définie localement et héritée simultanément
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">coninhcount</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre d'ancêtres d'héritage directs que cette contraite possède. Une contrainte
        avec un nombre non nul d'ancêtres ne peut être ni supprimée ni renommée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">connoinherit</code> <code class="type">bool</code>
       </p>
       <p>
        Cette contrainte est définie localement pour la relation. C'est une
        contrainte non héritable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conkey</code> <code class="type">int2[]</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        S'il s'agit d'une contrainte de table (incluant les clés
        étrangères mais pas les triggers de contraintes),
        liste des colonnes contraintes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confkey</code> <code class="type">int2[]</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des colonnes référencées
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conpfeqop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des opérateurs d'égalité pour
        les comparaisons clé primaire/clé étrangère
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conppeqop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des opérateurs d'égalité pour les
        comparaisons clé primaire/clé primaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conffeqop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des opérateurs d'égalité pour les
        comparaisons clé étrangère/clé étrangère
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">confdelsetcols</code> <code class="type">int2[]</code>
       (references <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
      </p>
      <p>
       S'il s'agit d'une clé étrangère avec une action <code class="literal">SET
       NULL</code> ou <code class="literal">SET DEFAULT</code> pour une suppression de
       ligne, liste des colonnes qui seront mises à jour.  Si null, toutes les
       colonnes référençantes seront mises à jour.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conexclop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Si une contrainte d'exclusion, liste les opérateurs d'exclusion
        par colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conbin</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Si c'est une contrainte CHECK, représentation interne de l'expression.
        (Il est recommandé d'utiliser <code class="function">pg_get_constraintdef()</code>
        pour extraire la définition d'une contrainte CHECK.)
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Dans le cas d'une contrainte d'exclusion, <code class="structfield">conkey</code>
   est seulement utile pour les éléments contraints qui sont de simples
   références de colonnes. Dans les autres cas, un zéro apparaît dans
   <code class="structfield">conkey</code> et l'index associé doit être consulté
   pour découvrir l'expression contrainte. (du coup,
   <code class="structfield">conkey</code> a le même contenu que
   <a class="link" href="catalog-pg-index.html" title="53.26. pg_index"><code class="structname">pg_index</code></a>.<code class="structfield">indkey</code>
   pour l'index.)
  </p><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">pg_class.relchecks</code> doit accepter le même nombre de
    contraintes de vérification pour chaque relation.
   </p></div></div></div></body></html>