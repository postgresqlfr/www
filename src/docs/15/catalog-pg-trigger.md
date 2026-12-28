---
title: "53.58. pg_trigger"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_trigger</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-trigger.html">18</a> / <a href="../17/catalog-pg-trigger.html">17</a> / <a href="../16/catalog-pg-trigger.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-transform.html" title="53.57. pg_transform"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.57. pg_transform</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-trigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-ts-config.html" title="53.59. pg_ts_config">53.59. pg_ts_config <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.58\. <code class="structname">pg\_trigger</code> { id="CATALOG-PG-TRIGGER" }

<div class="pgContent"><a id="id-1.10.4.60.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_trigger</code> stocke les informations
   concernant les triggers des tables et des vues. Voir la commande
   <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>
   pour plus d'informations.
  </p><div class="table" id="id-1.10.4.60.4"><p class="title"><strong>Tableau 53.58. Colonnes de <code class="structname">pg_trigger</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_trigger" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">tgrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table sur laquelle porte le trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgparentid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-trigger.html" title="53.58. pg_trigger"><code class="structname">pg_trigger</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Trigger parent à partir duquel ce trigger est cloné (ceci survient
        quand les partitions sont créées ou attachées à une table
        partitionnée), zéro si ce n'est pas un clone.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du trigger (doit être unique parmi les triggers
        d'une table)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgfoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction à appeler
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgtype</code> <code class="type">int2</code>
       </p>
       <p>
        Masque de bits identifiant les conditions de déclenchement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgenabled</code> <code class="type">char</code>
       </p>
       <p>
        Contrôle l'exécution du trigger suivant le mode <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a>.
        <code class="literal">O</code> = le trigger se déclenche dans les modes
        <span class="quote">« <span class="quote">origin</span> »</span> et <span class="quote">« <span class="quote">local</span> »</span>,
        <code class="literal">D</code> = le trigger est désactivé,
        <code class="literal">R</code> = le trigger s'exécute en mode <span class="quote">« <span class="quote">replica</span> »</span>,
        <code class="literal">A</code> = le trigger s'exécute à chaque fois.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgisinternal</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le trigger est généré en interne (habituellement pour
        forcer la contrainte identifiée par
        <code class="structfield">tgconstraint</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgconstrrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La table référencée par une contrainte d'intégrité référentielle
        (zéro si le trigger n'a pas pour but une contrainte d'intégrité
        référentielle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgconstrindid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'index supportant une contrainte unique, clé primaire, clé
        d'intégrité référentielle, contrainte d'exclusion (zéro si le trigger
        ne concerne pas un de ces types de contrainte)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgconstraint</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-constraint.html" title="53.13. pg_constraint"><code class="structname">pg_constraint</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'entrée <code class="structname">pg_constraint</code> associé au trigger,
        si elle existe
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgdeferrable</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le trigger contrainte est retardable
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tginitdeferred</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le trigger de contrainte est initialement retardé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgnargs</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre de chaînes d'arguments passées à la fonction du
        trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgattr</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        numéros de colonne, si le trigger est spécifique à la colonne ;
        sinon un tableau vide
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgargs</code> <code class="type">bytea</code>
       </p>
       <p>
        Chaînes d'arguments à passer au trigger, chacune terminée par un
        NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgqual</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbre d'expression (d'après la représentation de
        <code class="function">nodeToString()</code> pour la condition
        <code class="literal">WHEN</code> du trigger, ou NULL si aucune
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgoldtable</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la clause <code class="literal">REFERENCING</code> pour <code class="literal">OLD TABLE</code>,
        ou NULL si aucun
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">tgnewtable</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la clause <code class="literal">REFERENCING</code> pour <code class="literal">NEW TABLE</code>,
        ou NULL si aucun
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Actuellement, les triggers spécifiques par colonne sont supportés seulement
   pour les événements <code class="literal">UPDATE</code> et, du coup,
   <code class="structfield">tgattr</code> est valable seulement pour ce type
   d'événements. <code class="structfield">tgtype</code> pourrait contenir des
   informations pour d'autres types d'événement mais ils sont supposés valides
   pour la table complète, quel que soit le contenu de
   <code class="structfield">tgattr</code>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Quand <code class="structfield">tgconstraint</code> est différent de zéro,
    <code class="structfield">tgconstrrelid</code>,
    <code class="structfield">tgconstrindid</code>,
    <code class="structfield">tgdeferrable</code> et
    <code class="structfield">tginitdeferred</code> sont grandement redondants avec
    l'entrée référencée de <a class="link" href="catalog-pg-constraint.html" title="53.13. pg_constraint"><code class="structname">pg_constraint</code></a>.
    Néanmoins, il
    est possible qu'un trigger non déferrable soit associé à une contrainte
    déferrable : les contraintes de clé étrangère peuvent avoir quelques
    triggers déferrables et quelques triggers non déferrables.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">pg_class.relhastriggers</code> doit valoir true si la relation
    possède au moins un trigger dans ce catalogue.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-transform.html" title="53.57. pg_transform"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.57. pg_transform</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/catalog-pg-trigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-ts-config.html" title="53.59. pg_ts_config">53.59. pg_ts_config <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/catalog-pg-trigger.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
