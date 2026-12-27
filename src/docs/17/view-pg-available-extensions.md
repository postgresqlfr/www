---
title: "52.2. pg_available_extensions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_available_extensions</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-available-extensions.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-available-extensions.html">16</a> / <a href="../15/view-pg-available-extensions.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="views-overview.html" title="52.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 52. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-available-extension-versions.html" title="52.3. pg_available_extension_versions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.3. <code class="structname">pg_available_extension_versions</code></td></tr></table></div></div>

## 52\.2\. <code class="structname">pg\_available\_extensions</code> { id="VIEW-PG-AVAILABLE-EXTENSIONS" }

<div class="pgContent"><a id="id-1.10.5.6.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_available_extensions</code> liste les
   extensions disponibles pour cette installation. Voir aussi le
   catalogue <a class="link" href="catalog-pg-extension.html" title="51.22. pg_extension"><code class="structname">pg_extension</code></a>
   qui affiche les extensions actuellement installées.
  </p><div class="table" id="id-1.10.5.6.4"><p class="title"><strong>Tableau 52.2. Colonnes de <code class="structname">pg_available_extensions</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_available_extensions" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th><td class="auto-generated"> </td><td class="auto-generated"> </td></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'extension
       </p></td><td class="auto-generated"> </td><td class="auto-generated"> </td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_version</code> <code class="type">text</code>
       </p>
       <p>
        Nom de la version par défaut, ou <code class="literal">NULL</code> si
        aucune version n'est indiquée
       </p></td><td class="auto-generated"> </td><td class="auto-generated"> </td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">installed_version</code> <code class="type">text</code>
       </p>
       <p>
        Version actuellement installée pour cette extension, ou
        <code class="literal">NULL</code> si elle n'est pas installée
       </p></td><td class="auto-generated"> </td><td class="auto-generated"> </td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">comment</code> <code class="type">text</code>
       </p>
       <p>
        Chaîne de commentaire à partir du fichier de contrôle de
        l'extension
       </p></td><td class="auto-generated"> </td><td class="auto-generated"> </td></tr></tbody></table></div></div><br class="table-break" /><p>
   La vue <code class="structname">pg_available_extensions</code> est en lecture
   seule.
  </p></div>
