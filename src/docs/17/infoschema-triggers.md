---
title: "35.57. triggers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">triggers</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-triggers.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-triggers.html">16</a> / <a href="../15/infoschema-triggers.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="infoschema-triggered-update-columns.html" title="35.56. triggered_update_columns"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 35.56. triggered_update_columns</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="information-schema.html" title="Chapitre 35. Schéma d&#x27;information"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/infoschema-triggers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="infoschema-udt-privileges.html" title="35.58. udt_privileges">35.58. udt_privileges <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 35\.57\. <code class="literal">triggers</code> { id="INFOSCHEMA-TRIGGERS" }

<div class="pgContent"><p>
   La vue <code class="literal">triggers</code> contient tous les triggers définis dans
   la base de données actuelles sur les tables et vues que l'utilisateur actuel
   possède ou sur lesquels il a d'autres droits que le <code class="literal">SELECT</code>.
  </p><div class="table" id="id-1.7.6.61.3"><p class="title"><strong>Tableau 35.55. Colonnes de <code class="structname">triggers</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de triggers" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le trigger (toujours la base de
        données actuelle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">trigger_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du trigger
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_manipulation</code> <code class="type">character_data</code>
       </p>
       <p>
        Événement qui déclenche le trigger (<code class="literal">INSERT</code>,
        <code class="literal">UPDATE</code> ou <code class="literal">DELETE</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant la table où le trigger est défini (toujours
        la base de données actuelle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la table où le trigger est défini
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">event_object_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table où le trigger est défini
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_order</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Déclencher parmi les triggers sur la même table qui ont les mêmes
        <code class="literal">event_manipulation</code>, <code class="literal">action_timing</code>
        et <code class="literal">action_orientation</code>. Dans
        <span class="productname">PostgreSQL</span>, les triggers sont déclenchés
        dans l'ordre des noms, et cette colonne reflète cela.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_condition</code> <code class="type">character_data</code>
       </p>
       <p>
        La condition <code class="literal">WHEN</code> du trigger, NULL si aucun
        (NULL aussi si la table n'appartient pas à un rôle actuellement activé)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_statement</code> <code class="type">character_data</code>
       </p>
       <p>
        Instruction exécutée par le trigger (actuellement toujours
        <code class="literal">EXECUTE FUNCTION
         <em class="replaceable"><code>fonction</code></em>(...)</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_orientation</code> <code class="type">character_data</code>
       </p>
       <p>
        Indique si le trigger est exécuté une fois par ligne
        traitée ou une fois par instruction (<code class="literal">ROW</code> ou
        <code class="literal">STATEMENT</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_timing</code> <code class="type">character_data</code>
       </p>
       <p>
        Moment où le trigger se déclenche (<code class="literal">BEFORE</code>,
        <code class="literal">AFTER</code> ou <code class="literal">INSTEAD OF</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_old_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table de transition <span class="quote">« <span class="quote">old</span> »</span>, ou NULL sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_new_table</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table de transition <span class="quote">« <span class="quote">new</span> »</span>, ou NULL sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_old_row</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">action_reference_new_row</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">created</code> <code class="type">time_stamp</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les triggers dans <span class="productname">PostgreSQL</span> ont deux
   incompatibilités avec le standard SQL qui affectent leur représentation dans le
   schéma d'information.
  </p><p>
   Premièrement, les noms des triggers sont locaux à chaque
   table sous <span class="productname">PostgreSQL</span>, et ne sont pas des objets
   du schéma indépendants. De ce fait, il peut exister des triggers de même
   noms au sein d'un schéma, pour peu qu'ils s'occupent de tables différentes.
   (<code class="literal">trigger_catalog</code> et <code class="literal">trigger_schema</code> sont
   les champs qui décrivent effectivement la table sur laquelle est défini le
   trigger.)
  </p><p>
   Deuxièmement, les triggers peuvent être définis pour
   s'exécuter sur plusieurs événements sous
   <span class="productname">PostgreSQL</span> (c'est-à-dire <code class="literal">ON INSERT OR
    UPDATE</code>) alors que le standard SQL n'en autorise qu'un. Si un
   trigger est défini pour s'exécuter sur plusieurs événements, il est
   représenté sur plusieurs lignes dans le schéma d'information, une pour chaque
   type d'événement.
  </p><p>
   En conséquence, la clé primaire de la vue <code class="literal">triggers</code> est en fait
   <code class="literal">(trigger_catalog, trigger_schema, event_object_table,
    trigger_name, event_manipulation)</code> et non <code class="literal">(trigger_catalog,
    trigger_schema, trigger_name)</code> comme le spécifie le standard SQL.
   Néanmoins, si les triggers sont définis de manière conforme au
   standard SQL (des noms de triggers uniques dans le schéma et un seul
   type d'événement par trigger), il n'y a pas lieu de se préoccuper de ces
   deux incompatibilités.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Avant <span class="productname">PostgreSQL</span> 9.1, les colonnes
    <code class="structfield">action_timing</code>,
    <code class="structfield">action_reference_old_table</code>,
    <code class="structfield">action_reference_new_table</code>,
    <code class="structfield">action_reference_old_row</code> et
    <code class="structfield">action_reference_new_row</code> de cette vue
    étaient nommées respectivement
    <code class="structfield">condition_timing</code>,
    <code class="structfield">condition_reference_old_table</code>,
    <code class="structfield">condition_reference_new_table</code>,
    <code class="structfield">condition_reference_old_row</code> et
    <code class="structfield">condition_reference_new_row</code>. Cela
    reflétaient leur nommage dans le standard SQL:1999. Le nouveau
    nommage est conforme à SQL:2003 et les versions ultérieures.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="infoschema-triggered-update-columns.html" title="35.56. triggered_update_columns"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 35.56. triggered_update_columns</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="information-schema.html" title="Chapitre 35. Schéma d&#x27;information"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/infoschema-triggers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="infoschema-udt-privileges.html" title="35.58. udt_privileges">35.58. udt_privileges <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/infoschema-triggers.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/information_schema.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
