---
title: "51.61. pg_ts_dict"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_ts_dict</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-ts-dict.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-ts-dict.html">16</a> / <a href="../15/catalog-pg-ts-dict.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-ts-config-map.html" title="51.60. pg_ts_config_map">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-ts-parser.html" title="51.62. pg_ts_parser">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.60. <code class="structname">pg_ts_config_map</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.62. <code class="structname">pg_ts_parser</code></td></tr></table></div></div>

## 51\.61\. <code class="structname">pg\_ts\_dict</code> { id="CATALOG-PG-TS-DICT" }

<div class="pgContent"><a id="id-1.10.4.63.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_ts_dict</code> contient des entrées
   définissant les dictionnaires de recherche plein texte. Un dictionnaire
   dépend d'un modèle de recherche plein texte qui spécifie toutes les
   fonctions d'implantation nécessaires ; le dictionnaire lui-même
   fournit des valeurs pour les paramètres utilisateur
   supportés par le modèle. Cette division du travail permet la création
   de dictionnaires par des utilisateurs non privilégiés. Les paramètres sont
   indiqués par une chaîne, <code class="structfield">dictinitoption</code>,
   dont le format et la signification dépendent du modèle.
  </p><p>
   Les fonctionnalités de la recherche plein texte de
   <span class="productname">PostgreSQL</span> sont expliquées en détail dans
   <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a>.
  </p><div class="table" id="id-1.10.4.63.5"><p class="title"><strong>Tableau 51.61. Colonnes de <code class="structname">pg_ts_dict</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_ts_dict" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">dictname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du dictionnaire de recherche plein texte
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dictnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> contenant le dictionnaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dictowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du dictionnaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dicttemplate</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-ts-template.html" title="51.63. pg_ts_template"><code class="structname">pg_ts_template</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du modèle de recherche plein texte du dictionnaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dictinitoption</code> <code class="type">text</code>
       </p>
       <p>
        Chaîne d'options d'initialisation du modèle
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
