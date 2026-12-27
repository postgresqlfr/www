---
title: "52.17. pg_default_acl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_default_acl</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/catalog-pg-default-acl.html">17</a> / <a href="../16/catalog-pg-default-acl.html">16</a> / <a href="../15/catalog-pg-default-acl.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-db-role-setting.html" title="52.16. pg_db_role_setting">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 52. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-depend.html" title="52.18. pg_depend">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.16. <code class="structname">pg_db_role_setting</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.18. <code class="structname">pg_depend</code></td></tr></table></div></div>

## 52\.17\. <code class="structname">pg\_default\_acl</code> { id="CATALOG-PG-DEFAULT-ACL" }

<div class="pgContent"><a id="id-1.10.4.19.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_default_acl</code> enregistre les droits
   initiaux à affecter aux nouveaux objets créés.
  </p><div class="table" id="id-1.10.4.19.4"><p class="title"><strong>Tableau 52.17. Colonnes de <code class="structname">pg_default_acl</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_default_acl" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">defaclrole</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du rôle associé à cette entrée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">defaclnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="52.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du schéma associé à cette entrée, zéro si aucun
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">defaclobjtype</code> <code class="type">char</code>
       </p>
       <p>
        Type de l'objet pour cette entrée :
        <code class="literal">r</code> = relation (table, vue),
        <code class="literal">S</code> = séquence,
        <code class="literal">f</code> = fonction,
        <code class="literal">T</code> = type,
        <code class="literal">n</code> = schéma,
        <code class="literal">L</code> = large object
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">defaclacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès qu'auront les nouveaux objets de ce type
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Une entrée <code class="structname">pg_default_acl</code> affiche les droits
   initiaux affectés à un objet appartenant à l'utilisateur indiqué. Il existe
   actuellement deux types d'entrées : des entrées <span class="quote">« <span class="quote">globales</span> »</span>
   avec <code class="structfield">defaclnamespace</code> = zéro, et des entrées
   <span class="quote">« <span class="quote">par schéma</span> »</span> qui référencent un schéma. Si une entrée globale
   est présente, alors elle <span class="emphasis"><em>surcharge</em></span> les droits par
   défaut codés en dur pour le type de l'objet. Une entrée par schéma, si
   présente, représente les droits à <span class="emphasis"><em>ajouter</em></span> aux droits
   par défaut globaux ou aux droits codés en dur.
  </p><p>
   Notez que quand une entrée de droits (<acronym class="acronym">ACL</acronym>) dans un autre catalogue est NULL,
   cela veut dire que les droits par défaut codés en dur sont utilisés pour
   cet objet, et <span class="emphasis"><em>non pas</em></span> ce qui pourrait être dans
   <code class="structname">pg_default_acl</code> à ce moment.
   <code class="structname">pg_default_acl</code> est seulement consulté durant la
   création de l'objet.
  </p></div>
