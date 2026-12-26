<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.42. routine_routine_usage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-routine-privileges.html" title="37.41. routine_privileges" /><link rel="next" href="infoschema-routine-sequence-usage.html" title="37.43. routine_sequence_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">routine_routine_usage</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-routine-privileges.html" title="37.41. routine_privileges">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-routine-sequence-usage.html" title="37.43. routine_sequence_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.41. <code class="literal">routine_privileges</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.43. <code class="literal">routine_sequence_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-ROUTINE-ROUTINE-USAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.42. <code class="literal">routine_routine_usage</code> <a href="#INFOSCHEMA-ROUTINE-ROUTINE-USAGE" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">routine_routine_usage</code> identifie
   toutes les fonctions ou procédures utilisées par une autre (ou la même)
   fonction ou procédure, soit dans le corps SQL ou dans les expressions par
   défaut de paramètre. (Ceci fonctionne seulement dans le corps SQL sans
   guillemets, les corps sans guillemets ou les fonctions dans d'autres
   langages.) Une entrée est incluse
   ici seulement si la fonction utilisée appartient à un rôle actif
   maintenant. (Il n'y a aucune restriction sur la fonction appelante.)
  </p><p>
   Notez que les entrées pour les deux fonctions dans la vue référencent le
   nom <span class="quote">« <span class="quote">spécifique</span> »</span> de la routine, même si les noms de colonnes
   sont utilisées d'une manière incohérente avec les autres vues du schéma
   d'information liées aux routines. Ceci vient du standard SQL, même si cela
   est une conception discutable. Voir <a class="xref" href="infoschema-routines.html" title="37.45. routines">Section 37.45</a>
   pour plus d'information au sujet des noms spécifiques.
  </p><div class="table" id="id-1.7.6.46.4"><p class="title"><strong>Tableau 37.40. Colonnes de <code class="literal">routine_routine_usage</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de routine_routine_usage" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
       Type de la colonne
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">specific_catalog</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la base de données qui contient la fonction utilisée (toujours la base courante)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">specific_schema</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom du schéma contenant la fonction utilisée
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">specific_name</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction utilisée
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">routine_catalog</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom de la base de données qui contient la fonction utilisée par la
       première fonction (toujours la base courante)
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">routine_schema</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Nom du schéma qui contient la fonction utilisée par la première fonction
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">routine_name</code> <code class="type">sql_identifier</code>
      </p>
      <p>
       Le <span class="quote">« <span class="quote">nom spécifique</span> »</span> de la fonction utilisée par la
       première fonction.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>