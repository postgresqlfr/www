---
title: "53.4. pg_amop"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_amop</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-amop.html">18</a> / <a href="../17/catalog-pg-amop.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-amop.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-am.html" title="53.3. pg_am"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.3. pg_am</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-amop.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-amproc.html" title="53.5. pg_amproc">53.5. pg_amproc <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.4\. <code class="structname">pg\_amop</code> { id="CATALOG-PG-AMOP" }

<div class="pgContent"><a id="id-1.10.4.6.2" class="indexterm"></a><p> Le catalogue <code class="structname">pg_amop</code> stocke les
   informations concernant les opérateurs associés aux familles
   d'opérateurs des méthodes d'accès aux index. Il y a une ligne pour
   chaque opérateur membre d'une famille. Un membre d'une famille peut
   être soit un opérateur de <em class="firstterm">recherche</em> soit un
   opérateur de <em class="firstterm">tri</em>. Un opérateur peut apparaître
   dans plus d'une famille, mais ne peut pas apparaître dans plus d'une
   position à l'intérieur d'une famille.
  </p><div class="table" id="id-1.10.4.6.4"><p class="title"><strong>Tableau 53.4. Colonnes de <code class="structname">pg_amop</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_amop" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">amopfamily</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amoplefttype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données en entrée, côté gauche, de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amoprighttype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données en entrée, côté droit, de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopstrategy</code> <code class="type">int2</code>
       </p>
       <p>
        Numéro de stratégie d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amoppurpose</code> <code class="type">char</code>
       </p>
       <p>
        But de l'opérateur, soit <code class="literal">s</code> pour
        recherche soit <code class="literal">o</code> pour tri
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopopr</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopmethod</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-am.html" title="53.3. pg_am"><code class="structname">pg_am</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Méthode d'accès à l'index pour cette famille d'opérateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">amopsortfamily</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La famille d'opérateur B-tree utilisée par cette entrée pour
        trier s'il s'agit d'un opérateur de tri ; zéro s'il s'agit
        d'un opérateur de recherche
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Un opérateur de <span class="quote">« <span class="quote">recherche</span> »</span> indique qu'un index de cet
   opérateur peut être utilisé pour rechercher toutes les lignes
   satisfaisant une clause <code class="literal">WHERE</code>
   <em class="replaceable"><code>colonne_indexée</code></em>
   <em class="replaceable"><code>opérateur</code></em>
   <em class="replaceable"><code>constante</code></em>. Cet opérateur doit évidemment
   renvoyer un booléen et le type de l'entrée gauche doit correspondre
   au type de données de la colonne de l'index.
  </p><p>
   Un opérateur de <span class="quote">« <span class="quote">tri</span> »</span> indique qu'un index de cette
   famille d'opérateur peut être parcouru pour renvoyer les lignes dans
   l'ordre représenté par une clause
   <code class="literal">ORDER BY</code>
   <em class="replaceable"><code>colonne_indexée</code></em>
   <em class="replaceable"><code>opérateur</code></em>
   <em class="replaceable"><code>constante</code></em>. Cet opérateur peut renvoyer
   tout type de données triable, bien que le type de l'entrée gauche doit
   correspondre au type de données de la colonne de l'index. La
   sémantique exacte de la clause <code class="literal">ORDER BY</code> est
   spécifié par la colonne <code class="structfield">amopsortfamily</code> qui
   doit référencer une famille d'opérateur B-tree pour le type de
   résultat de l'opérateur.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Actuellement, il est supposé que l'ordre de tri pour un opérateur de
    tri est celui par défaut de la famille d'opérateur référencée,
    c'est-à-dire <code class="literal">ASC NULLS LAST</code>. Ceci pourrait changer
    en ajoutant des colonnes supplémentaires pour y indiquer explicitement
    les options de tri.
   </p></div><p>
   Une entrée dans <code class="structfield">amopmethod</code> doit correspondre
   au <code class="structfield">opfmethod</code> de sa famille d'opérateur parent
   (l'inclusion de <code class="structfield">amopmethod</code> à ce niveau est une dénormalisation
   intentionnelle de la structure du catalogue pour des raisons de performance).
   De plus, <code class="structfield">amoplefttype</code> et
   <code class="structfield">amoprighttype</code> doivent correspondre aux champs
   <code class="structfield">oprleft</code> et <code class="structfield">oprright</code>
   de l'entrée <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>
   référencée.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-am.html" title="53.3. pg_am"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.3. pg_am</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-amop.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-amproc.html" title="53.5. pg_amproc">53.5. pg_amproc <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/catalog-pg-amop.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
