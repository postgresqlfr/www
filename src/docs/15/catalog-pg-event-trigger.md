---
title: "53.21. pg_event_trigger"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_event_trigger</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-event-trigger.html">18</a> / <a href="../17/catalog-pg-event-trigger.html">17</a> / <a href="../16/catalog-pg-event-trigger.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-enum.html" title="53.20. pg_enum">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-extension.html" title="53.22. pg_extension">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.20. <code class="structname">pg_enum</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.22. <code class="structname">pg_extension</code></td></tr></table></div></div>

## 53\.21\. <code class="structname">pg\_event\_trigger</code> { id="CATALOG-PG-EVENT-TRIGGER" }

<div class="pgContent"><a id="id-1.10.4.23.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_event_trigger</code> enregistre les
   triggers sur événement.
   Voir <a class="xref" href="event-triggers.html" title="Chapitre 40. Triggers sur événement">Chapitre 40</a> pour plus d'informations.
  </p><div class="table" id="id-1.10.4.23.4"><p class="title"><strong>Tableau 53.21. Colonnes de <code class="structname">pg_event_trigger</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_event_trigger" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">evtname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du trigger (doit être unique)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">evtevent</code> <code class="type">name</code>
       </p>
       <p>
        Identifie l'événement pour lequel ce trigger se déclenche
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">evtowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du trigger d'événement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">evtfoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La fonction à appeler
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">evtenabled</code> <code class="type">char</code>
       </p>
       <p>
        Contrôle le mode <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a> dans
        lequel ce trigger d'événement se déclenche.
        <code class="literal">O</code> = le trigger se déclenche dans les modes <span class="quote">« <span class="quote">origin</span> »</span> et <span class="quote">« <span class="quote">local</span> »</span>,
        <code class="literal">D</code> = le trigger est désactivé,
        <code class="literal">R</code> = le trigger se déclenche dans le mode <span class="quote">« <span class="quote">replica</span> »</span>,
        <code class="literal">A</code> = le trigger se déclenche toujours.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">evttags</code> <code class="type">text[]</code>
       </p>
       <p>
        Balises de commande pour lesquelles ce trigger va se déclencher. Si
        NULL, le déclenchement de ce trigger n'est pas restreint sur la base
        de la balise de commande.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
