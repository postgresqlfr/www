---
title: "53.2. pg_aios"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_aios</code></span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="views-overview.html" title="53.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-available-extensions.html" title="53.3. pg_available_extensions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.3. <code class="structname">pg_available_extensions</code></td></tr></table></div></div>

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
  </p></div>
