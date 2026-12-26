<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.6. pg_cursors</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-config.html" title="54.5. pg_config" /><link rel="next" href="view-pg-file-settings.html" title="54.7. pg_file_settings" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_cursors</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-config.html" title="54.5. pg_config">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-file-settings.html" title="54.7. pg_file_settings">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.5. <code class="structname">pg_config</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.7. <code class="structname">pg_file_settings</code></td></tr></table></div><div class="sect1" id="VIEW-PG-CURSORS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.6. <code class="structname">pg_cursors</code> <a href="#VIEW-PG-CURSORS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.10.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_cursors</code> liste les curseurs actuellement
   disponibles. Les curseurs peuvent être définis de plusieurs façons :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      via l'instruction SQL
      <a class="link" href="sql-declare.html" title="DECLARE"><code class="command">DECLARE</code></a> ;
     </p></li><li class="listitem"><p>
      via le message Bind du protocole frontend/backend, décrit
      dans le <a class="xref" href="protocol-flow.html#PROTOCOL-FLOW-EXT-QUERY" title="55.2.3. Requête étendue">Section 55.2.3</a> ;
     </p></li><li class="listitem"><p>
      via l'interface de programmation du serveur (SPI), décrite dans le
      <a class="xref" href="spi-interface.html" title="47.1. Fonctions d'interface">Section 47.1</a>.
     </p></li></ul></div><p>

   La vue <code class="structname">pg_cursors</code> affiche les curseurs créés par
   tout moyen précédent. Les curseurs n'existent que pour la durée de la
   transaction qui les définit, sauf s'ils ont été déclarés avec
   <code class="literal">WITH HOLD</code>. De ce fait, les curseurs volatils
   (<span class="foreignphrase"><em class="foreignphrase">non-holdable</em></span>) ne sont
   présents dans la vue que jusqu'à la fin de la transaction qui les a créés.

   </p><div class="note"><h3 class="title">Note</h3><p>
     Les curseurs sont utilisés en interne pour coder certains
     composants de <span class="productname">PostgreSQL</span>, comme les langages
     procéduraux. La vue <code class="structname">pg_cursors</code> peut ainsi
     inclure des curseurs qui n'ont pas été créés explicitement par
     l'utilisateur.
    </p></div><p>
  </p><div class="table" id="id-1.10.5.10.4"><p class="title"><strong>Tableau 54.6. Colonnes de <code class="structname">pg_cursors</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_cursors" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Le nom du curseur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">statement</code> <code class="type">text</code>
       </p>
       <p>
        La chaîne utilisée comme requête pour créer le curseur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_holdable</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> si le curseur est persistant
        (<span class="foreignphrase"><em class="foreignphrase">holdable</em></span>)
        (c'est-à-dire s'il peut être accédé après la validation de la transaction
        qui l'a déclaré) ; <code class="literal">false</code> sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_binary</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> si le curseur a été déclaré binaire
        (<code class="literal">BINARY</code>) ; <code class="literal">false</code>
        sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_scrollable</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> si le curseur autorise une récupération non
        séquentielle des lignes ; <code class="literal">false</code> sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">creation_time</code> <code class="type">timestamptz</code>
       </p>
       <p>
        L'heure à laquelle le curseur a été déclaré
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La vue <code class="structname">pg_cursors</code> est en lecture seule.
  </p></div></div></body></html>