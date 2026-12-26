<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.2. Types de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-schema.html" title="37.1. Le schéma" /><link rel="next" href="infoschema-information-schema-catalog-name.html" title="37.3. information_schema_catalog_name" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node">Types de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-schema.html" title="37.1. Le schéma">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-information-schema-catalog-name.html" title="37.3. information_schema_catalog_name">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.1. Le schéma </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.3. <code class="literal">information_schema_catalog_name</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-DATATYPES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.2. Types de données <a href="#INFOSCHEMA-DATATYPES" class="id_link">#</a></h2></div></div></div><p>
   Les colonnes des vues du schéma d'information utilisent des types de
   données spéciaux, définis dans le schéma d'information. Ils sont définis
   comme des domaines simples sur des types internes. Vous ne devriez pas
   utiliser ces types en dehors du schéma d'information,
   mais les applications doivent pouvoir les utiliser si des sélections sont
   faites dans le schéma d'information.
  </p><p>
   Ces types sont :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="type">cardinal_number</code></span></dt><dd><p>
       Un entier non négatif.
      </p></dd><dt><span class="term"><code class="type">character_data</code></span></dt><dd><p>
       Une chaîne de caractères (sans longueur maximale indiquée).
      </p></dd><dt><span class="term"><code class="type">sql_identifier</code></span></dt><dd><p>
       Une chaîne de caractères. Elle est utilisée pour les identifiants SQL,
       le type de données <code class="type">character_data</code> est utilisé pour tout
       autre type de données texte.
      </p></dd><dt><span class="term"><code class="type">time_stamp</code></span></dt><dd><p>
       Un domaine au-dessus du type <code class="type">timestamp with time zone</code>
      </p></dd><dt><span class="term"><code class="type">yes_or_no</code></span></dt><dd><p>
       Un domaine dont le type correspond à une chaîne de caractères, qui
       contient soit <code class="literal">YES</code> soit <code class="literal">NO</code>. C'est
       utilisé pour représenter des données booléennes (true/false) dans le
       schéma d'informations. (Le schéma d'informations était inventé avant
       l'ajout du type <code class="type">boolean</code> dans le standard SQL, donc cette
       convention est nécessaire pour conserver la compatibilité avec le
       schéma d'informations.)
      </p></dd></dl></div><p>

   Chaque colonne du schéma d'information est de l'un des ces cinq types.
  </p></div></div></body></html>