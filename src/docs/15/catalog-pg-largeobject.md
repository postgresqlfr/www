---
title: "53.30. pg_largeobject"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_largeobject</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-largeobject.html">18</a> / <a href="../17/catalog-pg-largeobject.html">17</a> / <a href="../16/catalog-pg-largeobject.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-language.html" title="53.29. pg_language"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.29. pg_language</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-largeobject.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata">53.31. pg_largeobject_metadata <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.30\. <code class="structname">pg\_largeobject</code> { id="CATALOG-PG-LARGEOBJECT" }

<div class="pgContent"><a id="id-1.10.4.32.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_largeobject</code> contient les données
   qui décrivent les <span class="quote">« <span class="quote">Large Objects</span> »</span>
   (<span class="foreignphrase"><em class="foreignphrase">large objects</em></span>). Un Large Object
   est identifié par un OID qui lui est affecté lors de sa création.
   Chaque Large Object est coupé en segments ou <span class="quote">« <span class="quote">pages</span> »</span>
   suffisamment petits pour être facilement stockés dans des lignes de
   <code class="structname">pg_largeobject</code>.
   La taille de données par page est définie par <code class="symbol">LOBLKSIZE</code>, qui vaut
   actuellement <code class="literal">BLCKSZ/4</code>, soit habituellement 2 ko).
  </p><p>
   Avant <span class="productname">PostgreSQL</span> 9.0, il n'existait pas de
   droits associés aux « Large Objects ». Du coup,
   <code class="structname">pg_largeobject</code> était lisible par tout le monde et
   pouvait être utilisé pour obtenir les OID (et le contenu) de tous les
   « Large Objects » du système. Ce n'est plus le cas ;
   utilisez <a class="link" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata"><code class="structname">pg_largeobject_metadata</code></a>
   pour obtenir une liste des OID des « Large Objects ».
  </p><div class="table" id="id-1.10.4.32.5"><p class="title"><strong>Tableau 53.30. Colonnes de <code class="structname">pg_largeobject</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_largeobject" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">loid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata"><code class="structname">pg_largeobject_metadata</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Identifiant du Large Object qui contient la page
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pageno</code> <code class="type">int4</code>
       </p>
       <p>
        Numéro de la page au sein du Large Object, en partant
        de 0
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data</code> <code class="type">bytea</code>
       </p>
       <p>
        Données effectivement stockées dans le Large Object. Il ne fait
        jamais plus de <code class="symbol">LOBLKSIZE</code> mais peut faire moins.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Chaque ligne de <code class="structname">pg_largeobject</code> contient les données
   d'une page du Large Object, en commençant au décalage d'octet
   (<code class="literal">pageno * LOBLKSIZE</code>) dans l'objet. Ceci permet un stockage
   diffus : des pages peuvent manquer, d'autres faire moins de
   <code class="literal">LOBLKSIZE</code> octets même s'il ne s'agit pas de la dernière de
   l'objet. Les parties manquantes sont considérées comme des suites de zéro.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-language.html" title="53.29. pg_language"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.29. pg_language</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-largeobject.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata">53.31. pg_largeobject_metadata <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/catalog-pg-largeobject.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
