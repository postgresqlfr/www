<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.48. pg_shdepend</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-sequence.html" title="53.47. pg_sequence" /><link rel="next" href="catalog-pg-shdescription.html" title="53.49. pg_shdescription" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_shdepend</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-sequence.html" title="53.47. pg_sequence">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-shdescription.html" title="53.49. pg_shdescription">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.47. <code class="structname">pg_sequence</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.49. <code class="structname">pg_shdescription</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-SHDEPEND"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.48. <code class="structname">pg_shdepend</code> <a href="#CATALOG-PG-SHDEPEND" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.50.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_shdepend</code> enregistre les relations
   de dépendance entre les objets de la base de données et les objets partagés,
   comme les rôles. Cette information permet à
   <span class="productname">PostgreSQL</span> de s'assurer que tous ces objets sont
   déréférencés avant toute tentative de suppression.
  </p><p>
   Voir aussi
   <a class="link" href="catalog-pg-depend.html" title="53.18. pg_depend"><code class="structname">pg_depend</code></a>, qui
   réalise une fonction similaire pour les dépendances impliquant les objets
   contenus dans une seule base de données.
  </p><p>
   Contrairement à la plupart des catalogues système,
   <code class="structname">pg_shdepend</code> est partagé par toutes les bases de
   données d'un cluster : il n'existe qu'une seule copie de
   <code class="structname">pg_shdepend</code> par cluster, pas une par base de
   données.
  </p><div class="table" id="id-1.10.4.50.6"><p class="title"><strong>Tableau 53.48. Colonnes de <code class="structname">pg_shdepend</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_shdepend" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dbid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-database.html" title="53.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de la base de données dont fait partie l'objet dépendant.
        ou 0 pour un objet partagé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système dont fait partie l'objet dépendant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet dépendant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour une colonne de table, c'est le numéro de colonne (les
        <code class="structfield">objid</code> et <code class="structfield">classid</code>
        font référence à la table elle-même). Pour tous les autres types d'objets,
        cette colonne vaut zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refclassid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système dont fait partie l'objet référencé
        (doit être un catalogue partagé)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refobjid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet référencé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">deptype</code> <code class="type">char</code>
       </p>
       <p>
        Un code définissant les sémantiques spécifiques des relations de cette
        dépendance ; voir le texte.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Dans tous les cas, une entrée <code class="structname">pg_shdepend</code> indique
   que l'objet référencé ne peut pas être supprimé sans supprimer aussi
   l'objet dépendant. Néanmoins, il existe quelques différences identifiées
   par le <code class="structfield">deptype</code> :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_OWNER</code> (<code class="literal">o</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est le propriétaire de
       l'objet dépendant.
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_ACL</code> (<code class="literal">a</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est mentionné dans la liste
       de contrôle des accès (<acronym class="acronym">ACL</acronym>, acronyme de
       <span class="foreignphrase"><em class="foreignphrase">access control list</em></span>) de l'objet
       dépendant. (Une entrée <code class="symbol">SHARED_DEPENDENCY_ACL</code> n'est
       pas créée
       pour le propriétaire de l'objet car ce dernier a toujours une
       entrée <code class="symbol">SHARED_DEPENDENCY_OWNER</code>.)
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_POLICY</code> (<code class="literal">r</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est mentionné
       comme la cible d'un objet de politique de sécurité dépendant.
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_TABLESPACE</code> (<code class="literal">t</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un tablespace) est mentionné comme le
       tablespace pour une relation qui n'a pas de stockage.
      </p></dd></dl></div><p>

   D'autres types de dépendances peuvent s'avérer nécessaires dans le futur.
   La définition actuelle ne supporte que les rôles et les tablespaces comme
   objets référencés.
  </p><p>
   Comme dans le catalogue <code class="structname">pg_depend</code>, la plupart des
   objets créés pendant <span class="application">initdb</span> sont considérés
   <span class="quote">« <span class="quote">fixes</span> »</span>. Aucun enregistrement n'est fait dans
   <code class="structname">pg_shdepend</code> pour des objets fixés soit en tant
   qu'objet référencée soit en tant qu'objet dépendant.
  </p></div></div></body></html>