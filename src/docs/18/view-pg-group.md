---
title: "53.9. pg_group"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_group</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-group.html">17</a> / <a href="../16/view-pg-group.html">16</a> / <a href="../15/view-pg-group.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-file-settings.html" title="53.8. pg_file_settings">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-hba-file-rules.html" title="53.10. pg_hba_file_rules">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.8. <code class="structname">pg_file_settings</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.10. <code class="structname">pg_hba_file_rules</code></td></tr></table></div></div>

## 53\.9\. <code class="structname">pg\_group</code> { id="VIEW-PG-GROUP" }

<div class="pgContent"><a id="id-1.10.5.13.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_group</code> existe pour des raisons de
   compatibilité ascendante : elle émule un catalogue qui a existé avant
   la version 8.1 de <span class="productname">PostgreSQL</span>. Elle affiche les
   noms et membres de tous les rôles dont l'attribut
   <code class="structfield">rolcanlogin</code> est dévalidé, ce qui est une
   approximation des rôles utilisés comme groupes.
  </p><div class="table" id="id-1.10.5.13.4"><p class="title"><strong>Tableau 53.9. Colonnes de <code class="structname">pg_group</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_group" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">groname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">rolname</code>)
       </p>
       <p>
        Nom du groupe
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grosysid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant du groupe
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grolist</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Un tableau contenant les identifiants des rôles du
        groupe
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
