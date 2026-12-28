---
title: "51.15. pg_database"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_database</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-database.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-database.html">16</a> / <a href="../15/catalog-pg-database.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-conversion.html" title="51.14. pg_conversion"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.14. pg_conversion</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-database.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-db-role-setting.html" title="51.16. pg_db_role_setting">51.16. pg_db_role_setting <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
       </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-conversion.html" title="51.14. pg_conversion"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.14. pg_conversion</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-database.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-db-role-setting.html" title="51.16. pg_db_role_setting">51.16. pg_db_role_setting <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/catalog-pg-database.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
