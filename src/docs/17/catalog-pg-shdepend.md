---
title: "51.48. pg_shdepend"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_shdepend</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-shdepend.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-shdepend.html">16</a> / <a href="../15/catalog-pg-shdepend.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-sequence.html" title="51.47. pg_sequence"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.47. pg_sequence</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-shdepend.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-shdescription.html" title="51.49. pg_shdescription">51.49. pg_shdescription <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 51\.48\. <code class="structname">pg\_shdepend</code> { id="CATALOG-PG-SHDEPEND" }

<div class="pgContent"><a id="id-1.10.4.50.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_shdepend</code> enregistre les relations
   de dépendance entre les objets de la base de données et les objets partagés,
   comme les rôles. Cette information permet à
   <span class="productname">PostgreSQL</span> de s'assurer que tous ces objets sont
   déréférencés avant toute tentative de suppression.
  </p><p>
   Voir aussi
   <a class="link" href="catalog-pg-depend.html" title="51.18. pg_depend"><code class="structname">pg_depend</code></a>, qui
   réalise une fonction similaire pour les dépendances impliquant les objets
   contenus dans une seule base de données.
  </p><p>
   Contrairement à la plupart des catalogues système,
   <code class="structname">pg_shdepend</code> est partagé par toutes les bases de
   données d'un cluster : il n'existe qu'une seule copie de
   <code class="structname">pg_shdepend</code> par cluster, pas une par base de
   données.
  </p><div class="table" id="id-1.10.4.50.6"><p class="title"><strong>Tableau 51.48. Colonnes de <code class="structname">pg_shdepend</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_shdepend" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dbid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-database.html" title="51.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID de la base de données dont fait partie l'objet dépendant.
        ou 0 pour un objet partagé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système dont fait partie l'objet dépendant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet dépendant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour une colonne de table, c'est le numéro de colonne (les
        <code class="structfield">objid</code> et <code class="structfield">classid</code>
        font référence à la table elle-même). Pour tous les autres types d'objets,
        cette colonne vaut zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refclassid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du catalogue système dont fait partie l'objet référencé
        (doit être un catalogue partagé)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refobjid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        L'OID de l'objet référencé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">deptype</code> <code class="type">char</code>
       </p>
       <p>
        Un code définissant les sémantiques spécifiques des relations de cette
        dépendance ; voir le texte.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Dans tous les cas, une entrée <code class="structname">pg_shdepend</code> indique
   que l'objet référencé ne peut pas être supprimé sans supprimer aussi
   l'objet dépendant. Néanmoins, il existe quelques différences identifiées
   par le <code class="structfield">deptype</code> :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_OWNER</code> (<code class="literal">o</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est le propriétaire de
       l'objet dépendant.
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_ACL</code> (<code class="literal">a</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est mentionné dans la liste
       de contrôle des accès (<acronym class="acronym">ACL</acronym>, acronyme de
       <span class="foreignphrase"><em class="foreignphrase">access control list</em></span>) de l'objet
       dépendant. (Une entrée <code class="symbol">SHARED_DEPENDENCY_ACL</code> n'est
       pas créée
       pour le propriétaire de l'objet car ce dernier a toujours une
       entrée <code class="symbol">SHARED_DEPENDENCY_OWNER</code>.)
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_INITACL</code> (<code class="literal">i</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est mentionné dans une
       entrée
       <a class="link" href="catalog-pg-init-privs.html" title="51.28. pg_init_privs"><code class="structname">pg_init_privs</code></a>
       pour l'objet dépendant.
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_POLICY</code> (<code class="literal">r</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un rôle) est mentionné
       comme la cible d'un objet de politique de sécurité dépendant.
      </p></dd><dt><span class="term"><code class="symbol">SHARED_DEPENDENCY_TABLESPACE</code> (<code class="literal">t</code>)</span></dt><dd><p>
       L'objet référencé (qui doit être un tablespace) est mentionné comme le
       tablespace pour une relation qui n'a pas de stockage.
      </p></dd></dl></div><p>

   D'autres types de dépendances peuvent s'avérer nécessaires dans le futur.
   La définition actuelle ne supporte que les rôles et les tablespaces comme
   objets référencés.
  </p><p>
   Comme dans le catalogue <code class="structname">pg_depend</code>, la plupart des
   objets créés pendant <span class="application">initdb</span> sont considérés
   <span class="quote">« <span class="quote">fixes</span> »</span>. Aucun enregistrement n'est fait dans
   <code class="structname">pg_shdepend</code> pour des objets fixés soit en tant
   qu'objet référencée soit en tant qu'objet dépendant.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-sequence.html" title="51.47. pg_sequence"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.47. pg_sequence</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-shdepend.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-shdescription.html" title="51.49. pg_shdescription">51.49. pg_shdescription <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/catalog-pg-shdepend.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
