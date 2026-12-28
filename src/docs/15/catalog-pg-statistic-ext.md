---
title: "53.52. pg_statistic_ext"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_statistic_ext</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-statistic-ext.html">18</a> / <a href="../17/catalog-pg-statistic-ext.html">17</a> / <a href="../16/catalog-pg-statistic-ext.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.51. pg_statistic</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-statistic-ext.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data">53.53. pg_statistic_ext_data <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.52\. <code class="structname">pg\_statistic\_ext</code> { id="CATALOG-PG-STATISTIC-EXT" }

<div class="pgContent"><a id="id-1.10.4.54.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_statistic_ext</code> contient des
   définitions des statistiques étendues pour l'optimiseur de requêtes. Chaque ligne de ce
   catalogue correspond à un <em class="firstterm">objet statistique</em> créé
   avec <a class="link" href="sql-createstatistics.html" title="CREATE STATISTICS"><code class="command">CREATE STATISTICS</code></a>.
  </p><p>
   Normalement, il existe un enregistrement, avec
   <code class="structfield">stxdinherit</code> = <code class="literal">false</code>, pour
   chaque objet statistique qui a été analysé. Si la table a un fils dans un
   héritage ou une partition, un deuxième enregistrelent avec
   <code class="structfield">stxdinherit</code> = <code class="literal">true</code> est aussi
   créé.  Cette ligne représente l'objet statistique dansl'arbre d'héritage, par
   exemple les statistiques pour les données que vous verriez avec
   <code class="literal">SELECT * FROM <em class="replaceable"><code>table</code></em>*</code>, alors
   qu'une ligne <code class="structfield">stxdinherit</code> =
   <code class="literal">false</code> représente le résultat de <code class="literal">SELECT * FROM
   ONLY <em class="replaceable"><code>table</code></em></code>.
  </p><p>
   Tout comme <a class="link" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><code class="structname">pg_statistic</code></a>,
   <code class="structname">pg_statistic_ext_data</code> ne doit
   pas être lisible par tout le monde car son contenu peut être considéré
   comme sensible. (Par exemple, les combinaisons de valeurs les plus communes
   des colonnes  pourraient être intéressantes.) <a class="link" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext"><code class="structname">pg_stats_ext</code></a>
   est une vue, lisible par tout le monde, interrogeant
   <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>
   (après une jointure sur
   <code class="structname">pg_statistic_ext</code>) en exposant uniquement les
   informations sur les tables dont l'utilisateur courant est le propriétaire.
  </p><div class="table" id="id-1.10.4.54.6"><p class="title"><strong>Tableau 53.52. Colonnes de <code class="structname">pg_statistic_ext</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_statistic_ext" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">stxrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table contenant les colonnes décrites par cet objet
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'objet statistique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du schéma contenant l'objet statistique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de l'objet statistique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxstattarget</code> <code class="type">int4</code>
       </p>
       <p>
        <code class="structfield">stxstattarget</code> contrôle le niveau de détail
        des statistiques accumulées pour cet objet statistique par <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>. Une valeur
        zéro indique qu'aucune statistique
        ne doit être récupérée. Une valeur négative indique d'utiliser le
        maximum des cibles statistiques des colonnes référencées, si elles sont
        configurés, ou la cible par défaut du système. Les valeurs positives de
        <code class="structfield">stxstattarget</code> déterminent le nombre cible de
        <span class="quote">« <span class="quote">valeurs les plus communes</span> »</span> à récupérer.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxkeys</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        Un tableau de numéros de colonnes, indiquant les colonnes de la table couvertes par l'objet statistique ;
        par exemple, une valeur <code class="literal">1 3</code> signifierait que les première et troisième colonnes de
        la table sont couvertes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxkind</code> <code class="type">char[]</code>
       </p>
       <p>
        Un tableau contenant des codes pour les types statistiques
        activés ; les valeurs valides sont :
        <code class="literal">d</code> pour des statistiques n-distinct,
        <code class="literal">f</code> pour des statistiques de dépendance fonctionnelle,
        <code class="literal">m</code> pour des statistiques sur les valeurs les plus
        communes (<span class="foreignphrase"><em class="foreignphrase">most common values</em></span> ou
        <acronym class="acronym">MCV</acronym>)
        et <code class="literal">e</code> pour des statistiques sur des expressions
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxexprs</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbres d'expression (dans la représentation
        <code class="function">nodeToString()</code>) pour les attributs des objets
        statistiques qui ne sont pas de simples références de colonnes. C'est
        une liste avec une un élément par expression. Null si tous les
        attributs des objets statistiques sont des références simples.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Un enregistrement de <code class="structname">pg_statistic_ext</code> est rempli
   complètement lors du <a class="link" href="sql-createstatistics.html" title="CREATE STATISTICS"><code class="command">CREATE
   STATISTICS</code></a>, mais les vraies valeurs statistiques ne sont
   pas calculées à ce moment-là. Les commandes <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> ultérieures
   calculent les valeurs souhaitées et peuplent l'enregistrement dans <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.51. pg_statistic</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-statistic-ext.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data">53.53. pg_statistic_ext_data <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/catalog-pg-statistic-ext.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
