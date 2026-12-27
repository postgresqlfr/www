---
title: "53.38. pg_wait_events"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_wait_events</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-wait-events.html">17</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-views.html" title="53.37. pg_views">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="protocol.html" title="Chapitre 54. Protocole Frontend/Backend">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.37. <code class="structname">pg_views</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 54. Protocole Frontend/Backend</td></tr></table></div></div>

## 53\.38\. <code class="structname">pg\_wait\_events</code> { id="VIEW-PG-WAIT-EVENTS" }

<div class="pgContent"><a id="id-1.10.5.42.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_wait_events</code> fournit une description
   des différents événements d'attente.
  </p><div class="table" id="id-1.10.5.42.4"><p class="title"><strong>Tableau 53.38. Colonnes de <code class="structname">pg_wait_events</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_wait_events" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de la colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">type</code> <code class="type">text</code>
      </p>
      <p>
       Type de l'événement d'attente
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">name</code> <code class="type">text</code>
      </p>
      <p>
       Nom de l'événement d'attente
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">description</code> <code class="type">text</code>
      </p>
      <p>
       Description de l'événement d'attente
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
