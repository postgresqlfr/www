---
title: "52.11. pg_class"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_class</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/catalog-pg-class.html">17</a> / <a href="../16/catalog-pg-class.html">16</a> / <a href="../15/catalog-pg-class.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-cast.html" title="52.10. pg_cast"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.10. pg_cast</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 52. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/catalog-pg-class.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-collation.html" title="52.12. pg_collation">52.12. pg_collation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.11\. <code class="structname">pg\_class</code> { id="CATALOG-PG-CLASS" }

<div class="pgContent"><a id="id-1.10.4.13.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_class</code> décrit les tables, et
   les autres objets qui contiennent des colonnes ou ressemblent
   à une table. Cela inclut les index (mais il faut aussi aller voir dans <a class="link" href="catalog-pg-index.html" title="52.26. pg_index"><code class="structname">pg_index</code></a>), les
   séquences (mais voir aussi <a class="link" href="catalog-pg-sequence.html" title="52.47. pg_sequence"><code class="structname">pg_sequence</code></a>),
   les vues, les vues matérialisées, les types
   composites et les tables TOAST ; voir
   <code class="structfield">relkind</code>.
   Par la suite, lorsque l'on parle de <span class="quote">« <span class="quote">relation</span> »</span>, on
   sous-entend tous ces types d'objets. Les colonnes de
   <code class="structname">pg_class</code> ne sont pas toutes
   significatives pour tous les types de relations.
  </p><div class="table" id="id-1.10.4.13.4"><p class="title"><strong>Tableau 52.11. Colonnes de <code class="structname">pg_class</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_class" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">relname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la table, vue, index, etc.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="52.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient la relation.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reltype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="52.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du type de données qui correspond au type de ligne de la table,
        s'il y en a un.
        0 pour les index, séquences et tables TOAST qui n'ont pas d'entrée
        dans <code class="structname">pg_type</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reloftype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="52.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour les tables typées, l'OID du type composite sous-jacent. Sinon, 0
        dans tous les autres cas.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="52.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la relation.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relam</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-am.html" title="52.3. pg_am"><code class="structname">pg_am</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La méthode d'accès utilisée pour accéder à cette table ou index.
        Sans intérêt si la relation est une séquence ou n'a pas de fichier
        sur disque, sauf pour les tables partitionnées pour lesquelles,
        si elle est configurée, cette méthode est prioritaire sur
        <code class="varname">default_table_access_method</code> pour déterminer
        la méthode d'accès à utiliser pour les partitions créées quand
        elle n'est pas précisée dans la commande de création.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relfilenode</code> <code class="type">oid</code>
       </p>
       <p>
        Nom du fichier disque de la relation ; zéro signifie que
        c'est une relation <span class="quote">« <span class="quote">mapped</span> »</span> dont le nom de fichier est
        déterminé par un statut de bas niveau.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reltablespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-tablespace.html" title="52.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Le <span class="foreignphrase"><em class="foreignphrase">tablespace</em></span> dans lequel est stocké
        la relation. Si 0, il s'agit du
        <span class="foreignphrase"><em class="foreignphrase">tablespace</em></span> par défaut de la base de
        données. Sans intérêt si la relation n'a pas de fichier sur disque,
        sauf pour les tables partitionnées, où il s'agit du tablespace dans
        lequel les partitions sont créées so aucun tablespace n'est précisé dans
        la commande de création.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relpages</code> <code class="type">int4</code>
       </p>
       <p>
        Taille du fichier disque, exprimée en pages (de taille
        <code class="symbol">BLCKSZ</code>).
        Ce n'est qu'une estimation utilisée par le planificateur. Elle est mise à
        jour par les commandes <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>, <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> et quelques
        commandes DDL comme <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE
        INDEX</code></a>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reltuples</code> <code class="type">float4</code>
       </p>
       <p>
        Nombre de lignes de la table.
        Ce n'est qu'une estimation utilisée par le planificateur. Elle est
        mise à jour par <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>, <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> et quelques
        commandes DDL comme <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE
        INDEX</code></a>. Si la table n'a jamais été traitée par un
        VACUUM ou un ANALYZE, <code class="structfield">reltuples</code> contient
        <code class="literal">-1</code> indiquant que le nombre de lignes est inconnu.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relallvisible</code> <code class="type">int4</code>
       </p>
       <p>
        Nombre de pages marquées entièrement visibles dans la carte de visibilité
        de la table. Ceci n'est qu'une estimation utilisée par le planificateur.
        Elle est mise à jour par <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>, <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> et quelques
        commandes DDL comme <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE
        INDEX</code></a>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">relallfrozen</code> <code class="type">int4</code>
      </p>
      <p>
       Nombre de blocs marqués entièrement gelés dans la carte de visibilité
       de la table. Ceci est uniquement utilisée comme estimation pour
       déclencher un autovacuum. Cela peut aussi être utilisé avec
       <code class="structfield">relallvisible</code> pour planifier des VACUUM
       manuels et pour configurer le <a class="link" href="runtime-config-vacuum.html#RUNTIME-CONFIG-VACUUM-FREEZING" title="19.10.4. Gel">comportement de gel du
       VACUUM</a>.

       Il est mis à jour par les commandes
       <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>,
       <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>,
       et par quelques commandes DDL comme
       <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE INDEX</code></a>.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reltoastrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la table TOAST associée à cette table. Zéro s'il n'y en a pas.
        La table TOAST stocke les attributs de grande taille <span class="quote">« <span class="quote">hors
         ligne</span> »</span> dans une table secondaire.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relhasindex</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si c'est une table et qu'elle possède (ou possédait encore
        récemment) quelque index.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relisshared</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si cette table est partagée par toutes les bases de données
        du cluster. Seuls certains catalogues système (comme
        <a class="link" href="catalog-pg-database.html" title="52.15. pg_database"><code class="structname">pg_database</code></a>)
        sont partagés.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relpersistence</code> <code class="type">char</code>
       </p>
       <p>
        <code class="literal">p</code> = table/séquence permanente, <code class="literal">u</code>
        = table/séquence non journalisée, <code class="literal">t</code> = table/séquence
        temporaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relkind</code> <code class="type">char</code>
       </p>
       <p>
        <code class="literal">r</code> = table,
        <code class="literal">i</code> = index,
        <code class="literal">S</code> = séquence,
        <code class="literal">t</code> = table TOAST,
        <code class="literal">v</code> = vue,
        <code class="literal">m</code> = vue matérialisée,
        <code class="literal">c</code> = type composite,
        <code class="literal">f</code> = table externe,
        <code class="literal">p</code> = table partitionnée
        <code class="literal">I</code> = index partitionné
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relnatts</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre de colonnes utilisateur dans la relation (sans compter les
        colonnes système). Il doit y avoir le même nombre d'entrées dans
        <a class="link" href="catalog-pg-attribute.html" title="52.7. pg_attribute"><code class="structname">pg_attribute</code></a>.
        Voir aussi
        <code class="structname">pg_attribute</code>.<code class="structfield">attnum</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relchecks</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre de contraintes de vérification (<code class="literal">CHECK</code>) sur la table ; voir le
        catalogue <a class="link" href="catalog-pg-constraint.html" title="52.13. pg_constraint"><code class="structname">pg_constraint</code></a>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relhasrules</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la table contient (ou a contenu) des règles ; voir le catalogue
        <a class="link" href="catalog-pg-rewrite.html" title="52.45. pg_rewrite"><code class="structname">pg_rewrite</code></a>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relhastriggers</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la table a (ou a eu) des triggers ; voir le catalogue
        <a class="link" href="catalog-pg-trigger.html" title="52.58. pg_trigger"><code class="structname">pg_trigger</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relhassubclass</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si au moins une table ou un index hérite ou a hérité d'un
        enfant, ou a une partition
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relrowsecurity</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la table a la sécurité niveau ligne activée ; voir
        le catalogue <a class="link" href="catalog-pg-policy.html" title="52.38. pg_policy"><code class="structname">pg_policy</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relforcerowsecurity</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la sécurité niveau ligne (si activée) s'appliquera aussi au propriétaire de la table ; voir
        le catalogue <a class="link" href="catalog-pg-policy.html" title="52.38. pg_policy"><code class="structname">pg_policy</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relispopulated</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la relation est peuplée (ceci est vrai pour toutes les
        relations autres que certaines vues matérialisées)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relreplident</code> <code class="type">char</code>
       </p>
       <p>
        Colonnes utilisées pour former une <span class="quote">« <span class="quote">identité de réplica</span> »</span>
        pour les lignes :
        <code class="literal">d</code> = par défaut (clé primaire, si présente),
        <code class="literal">n</code> = rien,
        <code class="literal">f</code> = toutes les colonnes
        <code class="literal">i</code> = index avec
        <code class="structfield">indisreplident</code> configuré (identique à rien
        si l'index utilisé a été supprimé)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relispartition</code> <code class="type">bool</code>
       </p>
       <p>
        True si la table ou l'index est une partition
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relrewrite</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour les nouvelles relations écrites lors d'une opération DDL qui
        requiert une réécriture de la table, cette colonne contient l'OID de la
        relation originale ; zéro sinon. Cet état est seulement visible en
        interne ; ce champ ne devrait jamais contenir autre chose que zéro
        pour une relation visible par l'utilisateur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relfrozenxid</code> <code class="type">xid</code>
       </p>
       <p>
        Tous les ID de transaction avant celui-ci ont été remplacés par un ID de
        transaction permanent (<span class="quote">« <span class="quote">frozen</span> »</span>). Ceci est utilisé pour
        déterminer si la table doit être nettoyée (VACUUM) pour éviter un
        bouclage des ID de transaction
        (<span class="foreignphrase"><em class="foreignphrase">ID wraparound</em></span>) ou pour compacter
        <code class="literal">pg_xact</code>.
        0 (<code class="symbol">InvalidTransactionId</code>) si la relation n'est pas
        une table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relminmxid</code> <code class="type">xid</code>
       </p>
       <p>
        Tous les identifiants MultiXact avant celui-i ont été remplacés
        par un identifiant de transaction dans cette table. Ceci est utilisé pour
        tracer si la table a besoin d'être traitée par le VACUUM pour empêcher
        un bouclage des identifiants MultiXact ou pour permettre à
        <code class="literal">pg_multixact</code> d'être réduits. Cette colonne vaut zéro
        (<code class="symbol">InvalidTransactionId</code>) si la relation n'est pas une
        table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a>
        pour plus de détails.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reloptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options spécifiques de la méthode d'accès, représentées par des chaînes du type
        <span class="quote">« <span class="quote">motclé=valeur</span> »</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">relpartbound</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Si la table est une partition (voir <code class="structfield">relispartition</code>),
        représentation interne de la limite de la partition
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Plusieurs des drapeaux booléens dans <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a> sont
   maintenus faiblement : la valeur true est garantie s'il s'agit du bon
   état, mais elle pourrait ne pas être remise à false immédiatement quand la
   condition n'est plus vraie. Par exemple,
   <code class="structfield">relhasindex</code> est configurée par
   <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE INDEX</code></a> mais
   n'est jamais remise à false par <a class="link" href="sql-dropindex.html" title="DROP INDEX"><code class="command">DROP
   INDEX</code></a>. C'est <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a> qui le fera
   <code class="structfield">relhasindex</code> s'il découvre que la table n'a pas
   d'index. Cet arrangement évite des fenêtres de vulnérabilité et améliore
   la concurrence.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-cast.html" title="52.10. pg_cast"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.10. pg_cast</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 52. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/catalog-pg-class.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-collation.html" title="52.12. pg_collation">52.12. pg_collation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/catalog-pg-class.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
