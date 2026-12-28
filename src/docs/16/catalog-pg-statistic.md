---
title: "53.51. pg_statistic"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_statistic</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-statistic.html">18</a> / <a href="../17/catalog-pg-statistic.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-statistic.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-shseclabel.html" title="53.50. pg_shseclabel"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.50. pg_shseclabel</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-statistic.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext">53.52. pg_statistic_ext <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.51\. <code class="structname">pg\_statistic</code> { id="CATALOG-PG-STATISTIC" }

<div class="pgContent"><a id="id-1.10.4.53.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_statistic</code> stocke des données
   statistiques sur le contenu de la base de données. Les entrées sont créées
   par <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>, puis
   utilisées par le planificateur de requêtes.
   Les données statistiques sont, par définition des approximations,
   même si elles sont à jour.
  </p><p>
   D'habitude, il existe une entrée, avec
   <code class="structfield">stainherit</code> = <code class="literal">false</code>, pour
   chaque colonne de table qui a été analysée. Si la table a des enfants ou
   des partitions, une
   seconde entrée avec <code class="structfield">stainherit</code> =
   <code class="literal">true</code> est aussi créé. Cette ligne représente les
   statistiques de la colonne sur l'arbre d'héritage, autrement dit les
   statistiques pour les données que vous voyez avec
   <code class="literal">SELECT <em class="replaceable"><code>colonne</code></em> FROM
    <em class="replaceable"><code>table</code></em>*</code>, alors que la ligne
   <code class="structfield">stainherit</code> = <code class="literal">false</code> représente
   le résultat de
   <code class="literal">SELECT <em class="replaceable"><code>column</code></em> FROM ONLY <em class="replaceable"><code>table</code></em></code>.
  </p><p>
   <code class="structname">pg_statistic</code> stocke aussi les données
   statistiques des valeurs des expressions d'index. Elles sont décrites
   comme si elles étaient de vraies colonnes ; en particulier,
   <code class="structfield">starelid</code> référence l'index. Néanmoins, aucune
   entrée n'est effectuée pour une colonne d'index ordinaire sans expression
   car cela est redondant avec l'entrée correspondant à la colonne sous-jacente de la
   table. Actuellement, les entrées pour les expressions d'index ont toujours
   <code class="structfield">stainherit</code> = <code class="literal">false</code>.
  </p><p>
   Comme des statistiques différentes peuvent être appropriées pour des types de
   données différents, <code class="structname">pg_statistic</code> ne fait
   qu'un minimum de suppositions sur les types de statistiques qu'il
   stocke. Seules des statistiques extrêmement générales (comme les valeurs
   NULL) ont des colonnes dédiées. Tout le reste est stocké dans des
   <span class="quote">« <span class="quote">connecteurs</span> »</span>, groupes de colonnes associées
   dont le contenu est identifié par un numéro de code dans l'une des colonnes
   du connecteur. Pour plus d'information, voir
   <code class="filename">src/include/catalog/pg_statistic.h</code>.
  </p><p>
   <code class="structname">pg_statistic</code> ne doit pas être lisible par le
   public,
   car même les données statistiques sont sensibles.
   (Exemple : les valeurs maximales et minimales d'une colonne de salaire
   peuvent être intéressantes).
   <a class="link" href="view-pg-stats.html" title="54.27. pg_stats"><code class="structname">pg_stats</code></a> est
   une vue sur <code class="structname">pg_statistic</code> accessible à tous, qui
   n'expose que les informations sur les tables accessibles à
   l'utilisateur courant.
  </p><div class="table" id="id-1.10.4.53.8"><p class="title"><strong>Tableau 53.51. Colonnes de <code class="structname">pg_statistic</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_statistic" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">starelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table ou index à qui la colonne décrite appartient
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">staattnum</code> <code class="type">int2</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        Numéro de la colonne décrite
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stainherit</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, les statistiques incluent les valeurs des colonnes enfants de
        l'héritage, pas uniquement les valeurs de la relation spécifiée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stanullfrac</code> <code class="type">float4</code>
       </p>
       <p>
        Fraction des entrées de la colonne qui ont une valeur
        NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stawidth</code> <code class="type">int4</code>
       </p>
       <p>
        Taille moyenne, en octets, des entrées non NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stadistinct</code> <code class="type">float4</code>
       </p>
       <p>
        Nombre de valeurs distinctes non NULL dans la colonne. Une
        valeurs positive est le nombre réel de valeurs distinctes. Une valeur
        négative est le négatif d'un multiplieur pour le nombre de lignes dans
        la table ;
        par exemple, une colonne dans laquelle 90% des lignes ne sont pas NULL
        et dans laquelle chaque valeur non NULL apparaît deux fois en moyenne,
        pourrait être représentée avec un
        <code class="structfield">stadistinct</code> à -0,4.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stakind<em class="replaceable"><code>N</code></em></code> <code class="type">int2</code>
       </p>
       <p>
        Numéro de code indiquant le type de statistiques stockées dans
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em> de la ligne de
        <code class="structname">pg_statistic</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">staop<em class="replaceable"><code>N</code></em></code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Opérateur utilisé pour dériver les statistiques stockées dans
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em>. Par exemple, un
        connecteur d'histogramme montre l'opérateur <code class="literal">&lt;</code>,
        qui définit l'ordre de tri des données.
        Zéro si le type de statistique ne requiert pas un opérateur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stacoll<em class="replaceable"><code>N</code></em></code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Le collationnement utilisé pour dériver les statistiques enregistrées
        dans le <em class="replaceable"><code>N</code></em>-ième <span class="quote">« <span class="quote">slot</span> »</span>. Par
        exemple, un slot histogramme pour une colonne collationnable
        afficherait le collationnement qui définit l'ordre de tri de la donnée.
        Zéro pour les données sans collationnement.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stanumbers<em class="replaceable"><code>N</code></em></code> <code class="type">float4[]</code>
       </p>
       <p>
        Statistiques numériques du type approprié pour
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em> ou NULL si le type
        de connecteur n'implique pas de valeurs numériques.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stavalues<em class="replaceable"><code>N</code></em></code> <code class="type">anyarray</code>
       </p>
       <p>
        Valeurs de données de la colonne du type approprié pour
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em> ou NULL si
        le type de connecteur ne stocke aucune valeur de données. Chaque valeur
        d'élément du tableau est en fait du type de données de la colonne
        indiquée, ou un type en relation comme un type élément d'un tableau, si
        bien qu'il n'y a aucun moyen de définir le type de ces colonnes
        plus précisément qu'avec le type <code class="type">anyarray</code> (tableau quelconque).
       </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-shseclabel.html" title="53.50. pg_shseclabel"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.50. pg_shseclabel</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-statistic.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext">53.52. pg_statistic_ext <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/catalog-pg-statistic.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
