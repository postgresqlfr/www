---
title: "53.26. pg_index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_index</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-index.html">18</a> / <a href="../17/catalog-pg-index.html">17</a> / <a href="../16/catalog-pg-index.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-foreign-table.html" title="53.25. pg_foreign_table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.25. pg_foreign_table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-index.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-inherits.html" title="53.27. pg_inherits">53.27. pg_inherits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.26\. <code class="structname">pg\_index</code> { id="CATALOG-PG-INDEX" }

<div class="pgContent"><a id="id-1.10.4.28.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_index</code> contient une partie des
   informations concernant les index. Le reste se trouve pour l'essentiel dans
   <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.
  </p><div class="table" id="id-1.10.4.28.4"><p class="title"><strong>Tableau 53.26. Colonnes de <code class="structname">pg_index</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_index" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indexrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée dans
        <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>
        pour l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de l'entrée dans <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a> de la table sur
        laquelle porte l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indnatts</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre total de colonnes dans l'index (duplique
        <code class="literal">pg_class.relnatts</code>). Ce nombre inclut les attributs
        clé et supplémentaires.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indnkeyatts</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre de <em class="firstterm">colonnes clés</em> dans l'index,
        sans compter les <em class="firstterm">colonnes supplémentaires</em>, qui
        sont simplement enregistrés et ne participent pas à la sémantique de
        l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisunique</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit d'un index d'unicité
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">indnullsnotdistinct</code> <code class="type">bool</code>
      </p>
      <p>
       Cette valeur est seulement utilisée pour les index d'unicité. Si sa
       valeur est false, cet index d'unicité considérera les valeurs NULL comme
       distinctes les unes des autres (donc l'index peut contenir plusieurs
       valeurs NULL dans une colonne, ce qui correspond au comportement par
       défaut de PostgreSQL). Si sa valeur est true, il considérera les valeurs
       NULL comme égales (donc l'index peut seulement contenir une valeur NULL
       dans une colonne).
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisprimary</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit de l'index de clé primaire de la table
        (<code class="structfield">indisunique</code> doit toujours être vrai quand
        ce champ l'est.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisexclusion</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit de l'index supportant une contrainte
        d'exclusion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indimmediate</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, la vérification de l'unicité est forcée immédiatement
        lors de l'insertion (inutile si <code class="structfield">indisunique</code>
        ne vaut pas true)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisclustered</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la table a été réorganisée en fonction de l'index
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisvalid</code> <code class="type">bool</code>
       </p>
       <p>
        Si ce drapeau est vrai, l'index est valide pour les requêtes.
        Faux signifie
        que l'index peut être incomplet : les opérations
        <a class="link" href="sql-insert.html" title="INSERT"><code class="command">INSERT</code></a> /
        <a class="link" href="sql-update.html" title="UPDATE"><code class="command">UPDATE</code></a>
        peuvent toujours l'utiliser, mais il ne peut pas être utilisé
        sans risque pour les requêtes, et, dans le cas d'un index d'unicité,
        cette propriété n'est plus garantie.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indcheckxmin</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, les requêtes ne doivent pas utiliser l'index tant que le
        <code class="structfield">xmin</code> de cette ligne de
        <code class="structname">pg_index</code> est en-dessous de leur horizon
        d'événements <code class="symbol">TransactionXmin</code>, car la table peut
        contenir des <a class="link" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">chaînes HOT</a>
        cassées avec des lignes incompatibles qu'elles peuvent voir.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisready</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, l'index est actuellement prêt pour les insertions. Faux indique
        que l'index doit être ignoré par les opérations
        <a class="link" href="sql-insert.html" title="INSERT"><code class="command">INSERT</code></a> /
        <a class="link" href="sql-update.html" title="UPDATE"><code class="command">UPDATE</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indislive</code> <code class="type">bool</code>
       </p>
       <p>
        Si faux, l'index est en cours de suppression et devrait être complètement
        ignoré (y compris pour les décisions sur la sûreté de HOT)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indisreplident</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, cet index a été choisi comme <span class="quote">« <span class="quote">identité de réplication</span> »</span>
        en utilisant <a class="link" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="command">ALTER
        TABLE ... REPLICA IDENTITY USING INDEX ...</code></a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indkey</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        C'est un tableau de valeurs <code class="structfield">indnatts</code> qui
        indique les colonnes de la table indexées. Par exemple, une valeur
        <code class="literal">1 3</code> signifie que la première et la troisième colonne
        de la table composent la clé de l'index. Les colonnes clés viennent
        avant les colonnes supplémentaires, non clés. Un 0 dans ce tableau
        indique que l'attribut de l'index correspondant est une expression sur
        les colonnes de la table plutôt qu'une simple référence de colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indcollation</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour chaque colonne dans la clé de l'index (<code class="structfield">indnkeyatts</code> values), cette colonne contient
        l'OID du collationnement à utiliser pour l'index, ou zéro si la colonne
        n'est pas d'un type de données collationnable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indclass</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour chaque colonne de la clé d'indexation (<code class="structfield">indnkeyatts</code> values), contient l'OID de la
        classe d'opérateurs à utiliser. Voir
        <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>
        pour plus de détails.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indoption</code> <code class="type">int2vector</code>
       </p>
       <p>
        C'est un tableau de valeurs <code class="structfield">indnkeyatts</code> qui
        enregistrent des drapeaux d'information par colonne. La signification
        de ces drapeaux est définie par la méthode d'accès à l'index.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indexprs</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbres d'expression (en représentation
        <code class="function">nodeToString()</code>)
        pour les attributs d'index qui ne sont pas de simples références de
        colonnes. Il s'agit d'une liste qui contient un élément par entrée à
        0 dans <code class="structfield">indkey</code>. Nul si tous les attributs d'index sont
        de simples références.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">indpred</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbre d'expression (en représentation
        <code class="function">nodeToString()</code>) pour les prédicats d'index partiels.
        Nul s'il ne s'agit pas d'un index partiel.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-foreign-table.html" title="53.25. pg_foreign_table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.25. pg_foreign_table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-index.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-inherits.html" title="53.27. pg_inherits">53.27. pg_inherits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/catalog-pg-index.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
