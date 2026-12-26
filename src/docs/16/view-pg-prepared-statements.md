<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.15. pg_prepared_statements</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-policies.html" title="54.14. pg_policies" /><link rel="next" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_prepared_statements</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-policies.html" title="54.14. pg_policies">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.14. <code class="structname">pg_policies</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.16. <code class="structname">pg_prepared_xacts</code></td></tr></table></div><div class="sect1" id="VIEW-PG-PREPARED-STATEMENTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.15. <code class="structname">pg_prepared_statements</code> <a href="#VIEW-PG-PREPARED-STATEMENTS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.19.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_prepared_statements</code> affiche toutes les
   instructions préparées disponibles pour la session en cours. Voir
   <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a> pour de plus
   amples informations sur les instructions préparées.
  </p><p>
   <code class="structname">pg_prepared_statements</code> contient une ligne pour
   chaque instruction préparée. Les lignes sont ajoutées à la vue quand une
   nouvelle instruction préparée est créée et supprimée quand une instruction
   préparée est abandonnée (par exemple, via la commande
   <a class="link" href="sql-deallocate.html" title="DEALLOCATE"><code class="command">DEALLOCATE</code></a>).
  </p><div class="table" id="id-1.10.5.19.5"><p class="title"><strong>Tableau 54.15. Colonnes de <code class="structname">pg_prepared_statements</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_prepared_statements" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        L'identifiant de l'instruction préparée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">statement</code> <code class="type">text</code>
       </p>
       <p>
        La requête soumise par le client pour créer cette instruction
        préparée. Pour les instructions préparées créées en SQL, c'est
        l'instruction <code class="command">PREPARE</code> soumise par le client.
        Pour les instructions préparées créées via le protocole
        frontend/backend, c'est le texte de l'intruction préparée
        elle-même.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prepare_time</code> <code class="type">timestamptz</code>
       </p>
       <p>
        L'heure de création de l'instruction préparée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">parameter_types</code> <code class="type">regtype[]</code>
       </p>
       <p>
        Les types des paramètres attendus par l'instruction préparée sous la
        forme d'un tableau de <code class="type">regtype</code>. L'OID correspondant à un
        élément de ce tableau peut être obtenu en convertissant la valeur
        <code class="type">regtype</code> en <code class="type">oid</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">from_sql</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> si l'instruction préparée a été créée via
        l'instruction SQL <code class="command">PREPARE</code> ;
        <code class="literal">false</code> si l'instruction a été préparée via le protocole
        frontend/backend
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">generic_plans</code> <code class="type">int8</code>
      </p>
      <p>
       Nombre de fois où le plan générique a été sélectionné
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">custom_plans</code> <code class="type">int8</code>
      </p>
      <p>
       Nombre de fois où le plan personnalisé a été sélectionné
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   La vue <code class="structname">pg_prepared_statements</code> est en lecture seule.
  </p></div></div></body></html>