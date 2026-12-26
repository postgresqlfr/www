<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.30. pg_largeobject</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-language.html" title="53.29. pg_language" /><link rel="next" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_largeobject</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-language.html" title="53.29. pg_language">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.29. <code class="structname">pg_language</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.31. <code class="structname">pg_largeobject_metadata</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-LARGEOBJECT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.30. <code class="structname">pg_largeobject</code> <a href="#CATALOG-PG-LARGEOBJECT" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.32.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_largeobject</code> contient les données
   qui décrivent les <span class="quote">« <span class="quote">Large Objects</span> »</span>
   (<span class="foreignphrase"><em class="foreignphrase">large objects</em></span>). Un Large Object
   est identifié par un OID qui lui est affecté lors de sa création.
   Chaque Large Object est coupé en segments ou <span class="quote">« <span class="quote">pages</span> »</span>
   suffisamment petits pour être facilement stockés dans des lignes de
   <code class="structname">pg_largeobject</code>.
   La taille de données par page est définie par <code class="symbol">LOBLKSIZE</code>, qui vaut
   actuellement <code class="literal">BLCKSZ/4</code>, soit habituellement 2 ko).
  </p><p>
   Avant <span class="productname">PostgreSQL</span> 9.0, il n'existait pas de
   droits associés aux « Large Objects ». Du coup,
   <code class="structname">pg_largeobject</code> était lisible par tout le monde et
   pouvait être utilisé pour obtenir les OID (et le contenu) de tous les
   « Large Objects » du système. Ce n'est plus le cas ;
   utilisez <a class="link" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata"><code class="structname">pg_largeobject_metadata</code></a>
   pour obtenir une liste des OID des « Large Objects ».
  </p><div class="table" id="id-1.10.4.32.5"><p class="title"><strong>Tableau 53.30. Colonnes de <code class="structname">pg_largeobject</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_largeobject" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">loid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata"><code class="structname">pg_largeobject_metadata</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant du Large Object qui contient la page
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pageno</code> <code class="type">int4</code>
       </p>
       <p>
        Numéro de la page au sein du Large Object, en partant
        de 0
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data</code> <code class="type">bytea</code>
       </p>
       <p>
        Données effectivement stockées dans le Large Object. Il ne fait
        jamais plus de <code class="symbol">LOBLKSIZE</code> mais peut faire moins.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Chaque ligne de <code class="structname">pg_largeobject</code> contient les données
   d'une page du Large Object, en commençant au décalage d'octet
   (<code class="literal">pageno * LOBLKSIZE</code>) dans l'objet. Ceci permet un stockage
   diffus : des pages peuvent manquer, d'autres faire moins de
   <code class="literal">LOBLKSIZE</code> octets même s'il ne s'agit pas de la dernière de
   l'objet. Les parties manquantes sont considérées comme des suites de zéro.
  </p></div></div></body></html>