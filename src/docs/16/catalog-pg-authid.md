<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.8. pg_authid</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-attribute.html" title="53.7. pg_attribute" /><link rel="next" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_authid</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-attribute.html" title="53.7. pg_attribute">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.7. <code class="structname">pg_attribute</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.9. <code class="structname">pg_auth_members</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-AUTHID"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.8. <code class="structname">pg_authid</code> <a href="#CATALOG-PG-AUTHID" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.10.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_authid</code> contient les informations
   concernant les identifiants pour les autorisations d'accès aux bases de données
   (rôles). Un rôle englobe les concepts d'<span class="quote">« <span class="quote">utilisateur</span> »</span> et de
   <span class="quote">« <span class="quote">groupe</span> »</span>. Un utilisateur est essentiellement un rôle qui a
   l'attribut de connexion (<code class="structfield">rolcanlogin</code>). Tout rôle (avec ou
   sans <code class="structfield">rolcanlogin</code>) peut avoir d'autres rôles comme
   membres ; voir
   <a class="link" href="catalog-pg-auth-members.html" title="53.9. pg_auth_members"><code class="structname">pg_auth_members</code></a>.
  </p><p>
   Comme ce catalogue contient les mots de passe, il ne doit pas être lisible par
   tout le monde.
   <a class="link" href="view-pg-roles.html" title="54.20. pg_roles"><code class="structname">pg_roles</code></a>
   est une vue, lisible par tout le monde, de
   <code class="structname">pg_authid</code> qui masque le champ du mot de passe.
  </p><p>
   <a class="xref" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Chapitre 22</a> contient des informations détaillées sur les
   utilisateurs et sur la gestion des droits.
  </p><p>
   Comme l'identité des utilisateurs est identique pour tout le cluster de bases
   de données, <code class="structname">pg_authid</code> est partagé par toutes les
   bases du cluster ; il n'existe qu'une seule copie de
   <code class="structname">pg_authid</code> par cluster, non une par base de
   données.
  </p><div class="table" id="id-1.10.4.10.7"><p class="title"><strong>Tableau 53.8. Colonnes de <code class="structname">pg_authid</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_authid" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">rolname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du rôle
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolsuper</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle est superutilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolinherit</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle hérite automatiquement des droits des rôles dont il est
        membre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolcreaterole</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle peut créer d'autres rôles
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolcreatedb</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle peut créer des bases de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolcanlogin</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle peut se connecter, c'est-à-dire qu'il peut être donné
        comme identifiant d'autorisation de session.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolreplication</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle est un rôle de réplication. Ce type de rôle peut initier des
        connexions de réplication et créer/supprimer des slots de réplication.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolbypassrls</code> <code class="type">bool</code>
       </p>
       <p>
        Le rôle contourne chaque politique de sécurité niveau ligne. Voir
        <a class="xref" href="ddl-rowsecurity.html" title="5.8. Politiques de sécurité niveau ligne">Section 5.8</a> pour plus d'informations.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolconnlimit</code> <code class="type">int4</code>
       </p>
       <p>
        Pour les rôles qui peuvent se connecter, indique le nombre maximum
        de connexions concurrentes que le rôle peut initier. -1 signifie qu'il
        n'y a pas de limite, -2 indique que la base de données est invalide.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolpassword</code> <code class="type">text</code>
       </p>
       <p>
        Mot de passe chiffré ; NULL si aucun.
        Le format dépend de la forme de chiffrement utilisé.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">rolvaliduntil</code> <code class="type">timestamptz</code>
       </p>
       <p>
        Date d'expiration du mot de passe (utilisée uniquement pour
        l'authentification par mot de passe) ; NULL si indéfiniment
        valable
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour un mot de passe chiffré en MD5, la colonne
   <code class="structfield">rolpassword</code> commencera avec la chaîne
   <code class="literal">md5</code> suivi d'un hachage MD5 hexadécimal sur 32
   caractères. Le hachage MD5 sera à partir du mot de passe de l'utilisateur
   concaténé au nom de l'utilisateur. Par exemple, si l'utilisateur
   <code class="literal">joe</code> a pour mot de passe <code class="literal">xyzzy</code>,
   <span class="productname">PostgreSQL</span> enregistrera le hachage MD5 de
   <code class="literal">xyzzyjoe</code>.
  </p><p>
   Si le mot de passe est chiffré avec SCRAM-SHA-256, il a le format :
   </p><pre class="synopsis">
SCRAM-SHA-256$<em class="replaceable"><code>&lt;nombre d'itération&gt;</code></em>:<em class="replaceable"><code>&lt;sel&gt;</code></em>$<em class="replaceable"><code>&lt;CléEnregistrée&gt;</code></em>:<em class="replaceable"><code>&lt;CléServeur&gt;</code></em>
   </pre><p>
   où <em class="replaceable"><code>sel</code></em>, <em class="replaceable"><code>CléEnregistré</code></em>
   et <em class="replaceable"><code>CléServeur</code></em> sont dans un format Base64. Ce
   format est le même que celui spécifié par la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc5803" target="_top">RFC 5803</a>.
  </p></div></div></body></html>