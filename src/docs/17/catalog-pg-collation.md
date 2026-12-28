---
title: "51.12. pg_collation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_collation</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-collation.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-collation.html">16</a> / <a href="../15/catalog-pg-collation.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-class.html" title="51.11. pg_class"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.11. pg_class</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-collation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-constraint.html" title="51.13. pg_constraint">51.13. pg_constraint <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 51\.12\. <code class="structname">pg\_collation</code> { id="CATALOG-PG-COLLATION" }

<div class="pgContent"><a id="id-1.10.4.14.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_collation</code> décrit les
   collationnements disponibles, qui sont essentiellement des
   correspondances entre un nom SQL et des catégories de locales du
   système d'exploitation. Voir <a class="xref" href="collation.html" title="23.2. Support des collations">Section 23.2</a> pour plus
   d'informations.
  </p><div class="table" id="id-1.10.4.14.4"><p class="title"><strong>Tableau 51.12. Colonnes de <code class="structname">pg_collation</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_collation" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">collname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du collationnement (unique par schéma et encodage)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du schéma contenant ce collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collprovider</code> <code class="type">char</code>
       </p>
       <p>
        Fournisseur du collationnement : <code class="literal">d</code> = le
        défaut de la base de données, <code class="literal">b</code> = interne,
        <code class="literal">c</code> = libc,
        <code class="literal">i</code> = icu
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collisdeterministic</code> <code class="type">bool</code>
       </p>
       <p>
        Est-ce que le collationnement est déterministe ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collencoding</code> <code class="type">int4</code>
       </p>
       <p>
        Encodage pour lequel le collationnement est disponible. -1
        s'il fonctionne pour tous les encodages
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collcollate</code> <code class="type">text</code>
       </p>
       <p>
        <code class="symbol">LC_COLLATE</code> pour ce collationnement
        Si le fournisseur n'est pas <code class="literal">libc</code>,
        <code class="structfield">collcollate</code> vaut
        <code class="literal">NULL</code> et <code class="structfield">colllocale</code> est
        utilisé à la place.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collctype</code> <code class="type">text</code>
       </p>
       <p>
        <code class="symbol">LC_CTYPE</code> pour ce collationnement
        Si le fournisseur n'est pas <code class="literal">libc</code>,
        <code class="structfield">collctype</code> vaut
        <code class="literal">NULL</code> et <code class="structfield">colllocale</code> est
        utilisé à la place.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">colllocale</code> <code class="type">text</code>
      </p>
      <p>
       Nom de la locale du fournisseur de la collation pour cet objet.
       Si le fournisseur est <code class="literal">libc</code>,
       <code class="structfield">colllocale</code> vaut
       <code class="literal">NULL</code> ;
       <code class="structfield">collcollate</code> et
       <code class="structfield">collctype</code> sont utilisés à la place.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">collicurules</code> <code class="type">text</code>
      </p>
      <p>
       Règles de collation ICU pour cette collation
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collversion</code> <code class="type">text</code>
       </p>
       <p>
        Version spécifique au fournisseur du collationnement. C'est enregistré
        quand le collationnement est créé, puis vérifié quand il est utilisé,
        pour détecter les changements dans la définition du collationnement qui
        pourraient amener une corruption des données.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Notez que la clé unique de ce catalogue est (<code class="structfield">collname</code>,
   <code class="structfield">collencoding</code>, <code class="structfield">collnamespace</code>)
   et non pas seulement
   (<code class="structfield">collname</code>, <code class="structfield">collnamespace</code>).
   <span class="productname">PostgreSQL</span> ignore habituellement tous les
   collationnement qui n'ont pas de colonne
   <code class="structfield">collencoding</code> égale soit à l'encodage de
   la base de données en cours ou -1. La création de nouvelles entrées
   de même nom qu'une autre entrée dont
   <code class="structfield">collencoding</code> vaut -1 est interdite. Du
   coup, il suffit d'utiliser un nom SQL qualifié du schéma
   (<em class="replaceable"><code>schéma</code></em>.<em class="replaceable"><code>nom</code></em>)
   pour identifier un collationnement bien que cela ne soit pas unique
   d'après la définition du catalogue. Ce catalogue a été défini ainsi
   car <span class="application">initdb</span> le remplit au moment de
   l'initialisation de l'instance avec les entrées pour toutes les locales
   disponibles sur le système, donc il doit être capable de contenir les
   entrées de tous les encodages qui pourraient être utilisés dans
   l'instance.
  </p><p>
   Dans la base de données <code class="literal">template0</code>, il pourrait
   être utile de créer les collationnement dont l'encodage ne correspond
   pas à l'encodage de la base de données car ils pourraient correspondre
   aux encodages de bases de données créées par la suite à partir de ce
   modèle de base de données. Cela doit être fait manuellement
   actuellement.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-class.html" title="51.11. pg_class"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.11. pg_class</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-collation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-constraint.html" title="51.13. pg_constraint">51.13. pg_constraint <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/catalog-pg-collation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
