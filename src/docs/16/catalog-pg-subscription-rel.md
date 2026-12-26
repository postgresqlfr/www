<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.55. pg_subscription_rel</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-subscription.html" title="53.54. pg_subscription" /><link rel="next" href="catalog-pg-tablespace.html" title="53.56. pg_tablespace" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_subscription_rel</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-subscription.html" title="53.54. pg_subscription">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-tablespace.html" title="53.56. pg_tablespace">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.54. <code class="structname">pg_subscription</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.56. <code class="structname">pg_tablespace</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-SUBSCRIPTION-REL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.55. <code class="structname">pg_subscription_rel</code> <a href="#CATALOG-PG-SUBSCRIPTION-REL" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.57.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_subscription_rel</code> contient l'état
   de chaque relation répliquée dans chaque souscription. C'est une
   correspondance N-N (plusieurs à plusieurs).
  </p><p>
   Ce catalogue contient seulement les tables connues à la souscription après
   exécution de <a class="link" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><code class="command">CREATE
   SUBSCRIPTION</code></a> ou <a class="link" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><code class="command">ALTER SUBSCRIPTION ... REFRESH
   PUBLICATION</code></a>.
  </p><div class="table" id="id-1.10.4.57.5"><p class="title"><strong>Tableau 53.55. Colonnes de <code class="structname">pg_subscription_rel</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_subscription_rel" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srsubid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-subscription.html" title="53.54. pg_subscription"><code class="structname">pg_subscription</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Référence à la souscription
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Référence à la relation
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srsubstate</code> <code class="type">char</code>
       </p>
       <p>
        Code d'état :
        <code class="literal">i</code> = initialisation,
        <code class="literal">d</code> = données en cours de copie,
        <code class="literal">f</code> = copie de la table terminée,
        <code class="literal">s</code> = synchronisée,
        <code class="literal">r</code> = prête (réplication normale)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srsublsn</code> <code class="type">pg_lsn</code>
       </p>
       <p>
        LSN distant du changement d'état utilisé pour la coordination
        de la synchronisation pour les états <code class="literal">s</code> ou
        <code class="literal">r</code>, sinon NULL
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>