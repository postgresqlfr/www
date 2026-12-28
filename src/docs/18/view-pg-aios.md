---
title: "53.2. pg_aios"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_aios</code></span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="views-overview.html" title="53.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 53. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/view-pg-aios.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-available-extensions.html" title="53.3. pg_available_extensions">53.3. pg_available_extensions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.2\. <code class="structname">pg\_aios</code> { id="VIEW-PG-AIOS" }

<div class="pgContent"><a id="id-1.10.5.6.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_aios</code> liste tous les gestionnaires <a class="xref" href="glossary.html#GLOSSARY-AIO" title="I/O asynchrone"><acronym class="acronym">I/O</acronym> asynchrone</a> actuellement en utilisation. Un gestionnaire I/O
   est utilisé pour référencer une opération I/O en cours de préparation,
   d'exécution ou en fin de vie. <code class="structname">pg_aios</code> contient une
   ligne pour chaque gestionnaire I/O.
  </p><p>
   Cette vue est principalement utile pour les développeurs de
   <span class="productname">PostgreSQL</span>, mais pourrait aussi être utile pour
   configurer finement <span class="productname">PostgreSQL</span>.
  </p><div class="table" id="id-1.10.5.6.5"><p class="title"><strong>Tableau 53.2. Colonnes de <code class="structname">pg_aios</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_aios" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de données
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">pid</code> <code class="type">int4</code>
      </p>
      <p>
       Identifiant du processus (PID) serveur qui lance cette I/O.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">io_id</code> <code class="type">int4</code>
      </p>
      <p>
       Identifiant du gestionnaire I/O. Les gestionnaires sont réutilisés
       une fois l'opération terminée (ou si le gestionnaire a terminé avant
       le début de l'opération). En cas de réutilisation,
       <a class="link" href="view-pg-aios.html#VIEW-PG-AIOS-IO-GENERATION">
        <code class="structname">pg_aios</code>.<code class="structfield">io_generation</code>
       </a>
       est incrémenté.
      </p></td></tr><tr><td id="VIEW-PG-AIOS-IO-GENERATION" class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">io_generation</code> <code class="type">int8</code>
      </p>
      <p>
       Génération du gestionnaire I/O.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">state</code> <code class="type">text</code>
      </p>
      <p>
       État du gestionnaire I/O :
       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">HANDED_OUT</code>, référencé par le code mais inutilisé
          pour l'instant
         </p></li><li class="listitem"><p>
          <code class="literal">DEFINED</code>, l'information nécessaire pour l'exécution
          est connue
         </p></li><li class="listitem"><p>
          <code class="literal">STAGED</code>, prêt pour exécution
         </p></li><li class="listitem"><p>
          <code class="literal">SUBMITTED</code>, soumis à exécution
         </p></li><li class="listitem"><p>
          <code class="literal">COMPLETED_IO</code>, terminé, mais le résultat n'a pas
          encore été traité
         </p></li><li class="listitem"><p>
          <code class="literal">COMPLETED_SHARED</code>, traitement de fin partagé terminé
         </p></li><li class="listitem"><p>
          <code class="literal">COMPLETED_LOCAL</code>, fin du traitement local
         </p></li></ul></div><p>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">operation</code> <code class="type">text</code>
      </p>
      <p>
       Opération réalisée en utilisant le gestionnaire I/O :
       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">invalid</code>, encore inconnue
         </p></li><li class="listitem"><p>
          <code class="literal">readv</code>, une lecture vectorielle
         </p></li><li class="listitem"><p>
          <code class="literal">writev</code>, une écriture vectorielle
         </p></li></ul></div><p>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">off</code> <code class="type">int8</code>
      </p>
      <p>
       Décalage de l'opération I/O.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">length</code> <code class="type">int8</code>
      </p>
      <p>
       Longueur de l'opération I/O.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">target</code> <code class="type">text</code>
      </p>
      <p>
       Type de l'objet ciblé par l'opération I/O :
       </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">smgr</code>, I/O sur des relations
         </p></li></ul></div><p>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">handle_data_len</code> <code class="type">int2</code>
      </p>
      <p>
       Longueur de la donnée associée avec l'opération I/O. Pour les I/O vers/du
       <a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a> et <a class="xref" href="runtime-config-resource.html#GUC-TEMP-BUFFERS">temp_buffers</a>, ceci indique le nombre de tampons traités
       par l'I/O.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">raw_result</code> <code class="type">int4</code>
      </p>
      <p>
       Résultat bas niveau de l'opération I/O, ou NULL si l'opération ne s'est
       pas encore terminée.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">result</code> <code class="type">text</code>
      </p>
      <p>
       Résultat haut niveau de l'opération I/O :
       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">UNKNOWN</code> signifie que le résultat de l'opération
          n'est pas encore connue.
         </p></li><li class="listitem"><p>
          <code class="literal">OK</code> signifie que l'opération I/O s'est terminée
          correctement.
         </p></li><li class="listitem"><p>
          <code class="literal">PARTIAL</code> signifie que l'I/O a terminé sans erreur,
          mais n'a pas traité toutes les données. Habituellement, les appelants
          auront besoin de tenter de nouveau et de réaliser le reste du travail
          dans un I/O séparé.
         </p></li><li class="listitem"><p>
          <code class="literal">WARNING</code> signifie que l'I/O s'est terminé sans
          erreur, mais que l'exécution de l'I/O a déclenché un avertissement.
          Par exemple quand un tampon corrompu a été rencontré alors que
          <a class="xref" href="runtime-config-developer.html#GUC-ZERO-DAMAGED-PAGES">zero_damaged_pages</a> est activé.
         </p></li><li class="listitem"><p>
          <code class="literal">ERROR</code> signifie que l'opération I/O a échoué avec
          une erreur.
         </p></li></ul></div><p>
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">target_desc</code> <code class="type">text</code>
      </p>
      <p>
       Description de la cible de l'opération I/O.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">f_sync</code> <code class="type">bool</code>
      </p>
      <p>
       Drapeau indiquant si l'I/O est exécuté en synchrone.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">f_localmem</code> <code class="type">bool</code>
      </p>
      <p>
       Drapeau indiquant si l'I/O référence la mémoire locale du processus.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">f_buffered</code> <code class="type">bool</code>
      </p>
      <p>
       Drapeau indiquant si l'I/O est une opération dans le tampon.
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La vue <code class="structname">pg_aios</code> est en lecture seule.
  </p><p>
   Par défaut, la vue <code class="structname">pg_aios</code> peut être lue uniquement
   par les superutilisateurs ou par les rôles membres du rôle
   <code class="literal">pg_read_all_stats</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="views-overview.html" title="53.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 53. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/view-pg-aios.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-available-extensions.html" title="53.3. pg_available_extensions">53.3. pg_available_extensions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/view-pg-aios.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
