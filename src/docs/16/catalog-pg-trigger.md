<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.58. pg_trigger</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-transform.html" title="53.57. pg_transform" /><link rel="next" href="catalog-pg-ts-config.html" title="53.59. pg_ts_config" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_trigger</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-transform.html" title="53.57. pg_transform">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-ts-config.html" title="53.59. pg_ts_config">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.57. <code class="structname">pg_transform</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.59. <code class="structname">pg_ts_config</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-TRIGGER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.58. <code class="structname">pg_trigger</code> <a href="#CATALOG-PG-TRIGGER" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.60.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_trigger</code> stocke les informations
   concernant les triggers des tables et des vues. Voir la commande
   <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>
   pour plus d'informations.
  </p><div class="table" id="id-1.10.4.60.4"><p class="title"><strong>Tableau 53.58. Colonnes de <code class="structname">pg_trigger</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_trigger" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">tgrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table sur laquelle porte le trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgparentid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-trigger.html" title="53.58. pg_trigger"><code class="structname">pg_trigger</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Trigger parent à partir duquel ce trigger est cloné (ceci survient
        quand les partitions sont créées ou attachées à une table
        partitionnée), zéro si ce n'est pas un clone.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du trigger (doit être unique parmi les triggers
        d'une table)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgfoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction à appeler
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgtype</code> <code class="type">int2</code>
       </p>
       <p>
        Masque de bits identifiant les conditions de déclenchement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgenabled</code> <code class="type">char</code>
       </p>
       <p>
        Contrôle l'exécution du trigger suivant le mode <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a>.
        <code class="literal">O</code> = le trigger se déclenche dans les modes
        <span class="quote">« <span class="quote">origin</span> »</span> et <span class="quote">« <span class="quote">local</span> »</span>,
        <code class="literal">D</code> = le trigger est désactivé,
        <code class="literal">R</code> = le trigger s'exécute en mode <span class="quote">« <span class="quote">replica</span> »</span>,
        <code class="literal">A</code> = le trigger s'exécute à chaque fois.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgisinternal</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le trigger est généré en interne (habituellement pour
        forcer la contrainte identifiée par
        <code class="structfield">tgconstraint</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgconstrrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La table référencée par une contrainte d'intégrité référentielle
        (zéro si le trigger n'a pas pour but une contrainte d'intégrité
        référentielle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgconstrindid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'index supportant une contrainte unique, clé primaire, clé
        d'intégrité référentielle, contrainte d'exclusion (zéro si le trigger
        ne concerne pas un de ces types de contrainte)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgconstraint</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-constraint.html" title="53.13. pg_constraint"><code class="structname">pg_constraint</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'entrée <code class="structname">pg_constraint</code> associé au trigger,
        si elle existe
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgdeferrable</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le trigger contrainte est retardable
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tginitdeferred</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le trigger de contrainte est initialement retardé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgnargs</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre de chaînes d'arguments passées à la fonction du
        trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgattr</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        numéros de colonne, si le trigger est spécifique à la colonne ;
        sinon un tableau vide
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgargs</code> <code class="type">bytea</code>
       </p>
       <p>
        Chaînes d'arguments à passer au trigger, chacune terminée par un
        NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgqual</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbre d'expression (d'après la représentation de
        <code class="function">nodeToString()</code> pour la condition
        <code class="literal">WHEN</code> du trigger, ou NULL si aucune
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgoldtable</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la clause <code class="literal">REFERENCING</code> pour <code class="literal">OLD TABLE</code>,
        ou NULL si aucun
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgnewtable</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la clause <code class="literal">REFERENCING</code> pour <code class="literal">NEW TABLE</code>,
        ou NULL si aucun
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Actuellement, les triggers spécifiques par colonne sont supportés seulement
   pour les événements <code class="literal">UPDATE</code> et, du coup,
   <code class="structfield">tgattr</code> est valable seulement pour ce type
   d'événements. <code class="structfield">tgtype</code> pourrait contenir des
   informations pour d'autres types d'événement mais ils sont supposés valides
   pour la table complète, quel que soit le contenu de
   <code class="structfield">tgattr</code>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Quand <code class="structfield">tgconstraint</code> est différent de zéro,
    <code class="structfield">tgconstrrelid</code>,
    <code class="structfield">tgconstrindid</code>,
    <code class="structfield">tgdeferrable</code> et
    <code class="structfield">tginitdeferred</code> sont grandement redondants avec
    l'entrée référencée de <a class="link" href="catalog-pg-constraint.html" title="53.13. pg_constraint"><code class="structname">pg_constraint</code></a>.
    Néanmoins, il
    est possible qu'un trigger non déferrable soit associé à une contrainte
    déferrable : les contraintes de clé étrangère peuvent avoir quelques
    triggers déferrables et quelques triggers non déferrables.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">pg_class.relhastriggers</code> doit valoir true si la relation
    possède au moins un trigger dans ce catalogue.
   </p></div></div></div></body></html>