---
title: "53.56. pg_tablespace"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_tablespace</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-tablespace.html">18</a> / <a href="../17/catalog-pg-tablespace.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-tablespace.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-subscription-rel.html" title="53.55. pg_subscription_rel">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-transform.html" title="53.57. pg_transform">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.55. <code class="structname">pg_subscription_rel</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.57. <code class="structname">pg_transform</code></td></tr></table></div></div>

## 53\.56\. <code class="structname">pg\_tablespace</code> { id="CATALOG-PG-TABLESPACE" }

<div class="pgContent"><a id="id-1.10.4.58.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_tablespace</code> enregistre les
   informations des <span class="foreignphrase"><em class="foreignphrase">tablespaces</em></span> disponibles.
   Les tables peuvent être placées dans des
   <span class="foreignphrase"><em class="foreignphrase">tablespaces</em></span> particuliers pour faciliter
   l'administration des espaces de stockage.
  </p><p>
   Contrairement à la plupart des catalogues système,
   <code class="structname">pg_tablespace</code> est partagée par toutes les bases
   de données du cluster : il n'y a donc qu'une copie de
   <code class="structname">pg_tablespace</code> par cluster, et non une par
   base.
  </p><div class="table" id="id-1.10.4.58.5"><p class="title"><strong>Tableau 53.56. Colonnes de <code class="structname">pg_tablespace</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_tablespace" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">spcname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du <span class="foreignphrase"><em class="foreignphrase">tablespace</em></span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">spcowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du <span class="foreignphrase"><em class="foreignphrase">tablespace</em></span>,
        habituellement l'utilisateur qui l'a créé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">spcacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir
        <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a> pour les
        détails.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">spcoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options au niveau tablespace, sous la forme de chaînes
        <span class="quote">« <span class="quote">motclé=valeur</span> »</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
