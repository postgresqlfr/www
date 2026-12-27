---
title: "51.15. pg_database"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_database</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-database.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-database.html">16</a> / <a href="../15/catalog-pg-database.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-conversion.html" title="51.14. pg_conversion">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-db-role-setting.html" title="51.16. pg_db_role_setting">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.14. <code class="structname">pg_conversion</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.16. <code class="structname">pg_db_role_setting</code></td></tr></table></div></div>

## 51\.15\. <code class="structname">pg\_database</code> { id="CATALOG-PG-DATABASE" }

<div class="pgContent"><a id="id-1.10.4.17.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_database</code> stocke les informations
   concernant
   les bases de données disponibles. Celles-ci sont créées avec la
   commande <a class="link" href="sql-createdatabase.html" title="CREATE DATABASE"><code class="command">CREATE
   DATABASE</code></a>. Consulter le <a class="xref" href="managing-databases.html" title="Chapitre 22. Administration des bases de données">Chapitre 22</a> pour les détails sur la signification de
   certains paramètres.
  </p><p>
   Contrairement à la plupart des catalogues système,
   <code class="structname">pg_database</code> est partagé par toutes les bases de
   données d'un cluster : il n'y a qu'une seule copie de
   <code class="structname">pg_database</code> par cluster, pas une par base.
  </p><div class="table" id="id-1.10.4.17.5"><p class="title"><strong>Tableau 51.15. Colonnes de <code class="structname">pg_database</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_database" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">datname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la base de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datdba</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la base, généralement l'utilisateur qui l'a
        créée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">encoding</code> <code class="type">int4</code>
       </p>
       <p>
        Encodage de la base de données (la fonction <a class="link" href="functions-info.html#PG-ENCODING-TO-CHAR"><code class="function">pg_encoding_to_char()</code></a>
        peut convertir ce nombre en nom de l'encodage)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">datlocprovider</code> <code class="type">char</code>
      </p>
      <p>
       Fournisseur de la locale pour cette base de données :
       <code class="literal">b</code>= interne,
       <code class="literal">c</code> = libc,
       <code class="literal">i</code> = icu
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datistemplate</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, alors cette base de données peut être clonée par tout utilisateur
        ayant l'attribut <code class="literal">CREATEDB</code> ; si faux, seuls les
        superutilisateurs et le propriétaire de la base de données peuvent la
        cloner.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datallowconn</code> <code class="type">bool</code>
       </p>
       <p>
        Si ce champ est faux, alors personne ne peut se connecter à cette
        base de données. Ceci est utilisé pour interdire toute modification de la base
        <code class="literal">template0</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">dathasloginevt</code> <code class="type">bool</code>
      </p>
      <p>
        Indique qu'il existe des triggers sur événement de connexion pour
        cette base de données. Ce drapeau est utilisé pour éviter des
        recherches supplémentaires sur la table
        <code class="structname">pg_event_trigger</code> à chaque lancement d'un
        processus serveur. Cette information est utilisée en interne par
         <span class="productname">PostgreSQL</span> et ne devrait pas être
         modifiée manuellement ou lu par la supervision.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datconnlimit</code> <code class="type">int4</code>
       </p>
       <p>
        Nombre maximum de connexions concurrentes autorisées sur
        la base de données. -1 indique l'absence de limite.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datfrozenxid</code> <code class="type">xid</code>
       </p>
       <p>
        Tous les ID de transaction avant celui-ci ont été remplacés par un ID
        de transaction permanent (<span class="quote">« <span class="quote">frozen</span> »</span>). Ceci est
        utilisé pour déterminer si la table doit être nettoyée (VACUUM) pour
        éviter un bouclage des ID de transaction
        (<span class="foreignphrase"><em class="foreignphrase">ID wraparound</em></span>) ou pour compacter
        <code class="literal">pg_xact</code>.
        C'est la valeur minimale des valeurs par table de
        <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relfrozenxid</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datminmxid</code> <code class="type">xid</code>
       </p>
       <p>
        Tous les identifiants MultiXact avant celui-i ont été remplacés
        par un identifiant de transaction dans cette table. Ceci est utilisé pour
        tracer si la base de données a besoin d'être traitée par le VACUUM pour
        empêcher un bouclage des identifiants MultiXact ou pour
        permettre à <code class="literal">pg_multixact</code> d'être réduit. Il s'agit aussi
        de la valeur minimale des valeurs de
        <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">relminmxid</code>
        pour chaque table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dattablespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-tablespace.html" title="51.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Le <span class="foreignphrase"><em class="foreignphrase">tablespace</em></span> par défaut de la base de données.
        Dans cette base de données, toutes les tables pour lesquelles
        <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">reltablespace</code>
        vaut zéro sont stockées dans celui-ci ; en particulier, tous les catalogues
        système non partagés s'y trouvent.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">datcollate</code> <code class="type">text</code>
      </p>
      <p>
       LC_COLLATE pour cette base de données
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">datctype</code> <code class="type">text</code>
      </p>
      <p>
       LC_CTYPE pour cette base de données
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">datlocale</code> <code class="type">text</code>
      </p>
      <p>
       Nom de la locale du fournisseur de collation pour cette base de
       données. Si le fournisseur est <code class="literal">libc</code>,
       <code class="structfield">datlocale</code> vaut
       <code class="literal">NULL</code> ;
       <code class="structfield">datcollate</code> et
       <code class="structfield">datctype</code> sont utilisés à la place.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">daticurules</code> <code class="type">text</code>
      </p>
      <p>
       Règles de collation ICU pour cette base de données
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">datcollversion</code> <code class="type">text</code>
      </p>
      <p>
       Version spécifique du fournisseur pour cette collation. Cette information
       est enregistrée quand la base de données est créée et est vérifiée à
       chaque utilisation de la base pour détecter les changements de définition
       de la collation, qui pourraient amener à une corruption des données.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a> pour les
        détails.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
