---
title: "52.5. pg_config"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_config</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-config.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-config.html">16</a> / <a href="../15/view-pg-config.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-backend-memory-contexts.html" title="52.4. pg_backend_memory_contexts">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 52. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-cursors.html" title="52.6. pg_cursors">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.4. <code class="structname">pg_backend_memory_contexts</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.6. <code class="structname">pg_cursors</code></td></tr></table></div></div>

## 52\.5\. <code class="structname">pg\_config</code> { id="VIEW-PG-CONFIG" }

<div class="pgContent"><a id="id-1.10.5.9.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_config</code> décrit les paramètres de
   configuration au moment de la compilation, pour la version actuellement
   installée de  <span class="productname">PostgreSQL</span>. Elle a pour but d'être
   utilisé par les paquets logiciels souhaitant une interface vers
   <span class="productname">PostgreSQL</span> pour faciliter la recherche des
   fichiers d'en-tête et bibliothèques. Elle fournit les mêmes informations
   basiques que l'outil client <a class="xref" href="app-pgconfig.html" title="pg_config"><span class="refentrytitle"><span class="application">pg_config</span></span></a> de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Par défaut, la vue <code class="structname">pg_config</code> peut seulement être
   lue par des superutilisateurs.
  </p><div class="table" id="id-1.10.5.9.5"><p class="title"><strong>Tableau 52.5. Colonnes de <code class="structname">pg_config</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_config" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Le nom du paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setting</code> <code class="type">text</code>
       </p>
       <p>
        La valeur du paramètre
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
