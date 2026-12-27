---
title: "51.9. pg_auth_members"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_auth_members</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-auth-members.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-auth-members.html">16</a> / <a href="../15/catalog-pg-auth-members.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-authid.html" title="51.8. pg_authid">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-cast.html" title="51.10. pg_cast">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.8. <code class="structname">pg_authid</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.10. <code class="structname">pg_cast</code></td></tr></table></div></div>

## 51\.9\. <code class="structname">pg\_auth\_members</code> { id="CATALOG-PG-AUTH-MEMBERS" }

<div class="pgContent"><a id="id-1.10.4.11.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_auth_members</code> contient les relations
   d'appartenance entre les rôles. Tout ensemble non circulaire d'appartenances est
   autorisé.
  </p><p>
   Parce que les identités de l'utilisateur sont valables sur l'ensemble du
   cluster, <code class="structname">pg_auth_members</code> est partagé par toutes les bases
   de données d'un cluster : il n'existe qu'une seule copie de
   <code class="structname">pg_auth_members</code> par cluster, pas une par base de
   données.
  </p><div class="table" id="id-1.10.4.11.5"><p class="title"><strong>Tableau 51.9. Colonnes de <code class="structname">pg_auth_members</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_auth_members" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">oid</code> <code class="type">oid</code>
      </p>
      <p>
       Identifiant de la ligne
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">roleid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant d'un rôle qui a un membre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">member</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant d'un rôle qui est membre d'un
        <code class="structfield">roleid</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant du rôle qui a autorisé cette appartenance
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">admin_option</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si <code class="structfield">member</code> peut donner
        l'appartenance à <code class="structfield">roleid</code> aux autres
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">inherit_option</code> <code class="type">bool</code>
      </p>
      <p>
       Vrai si le membre hérite automatiquement des droits du rôle cible
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">set_option</code> <code class="type">bool</code>
      </p>
      <p>
       Vrai si le membre peut utiliser
       <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET ROLE</code></a>
       vers le rôle cible
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
