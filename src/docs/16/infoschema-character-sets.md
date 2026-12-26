<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.7. character_sets</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-attributes.html" title="37.6. attributes" /><link rel="next" href="infoschema-check-constraint-routine-usage.html" title="37.8. check_constraint_routine_usage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">character_sets</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-attributes.html" title="37.6. attributes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-check-constraint-routine-usage.html" title="37.8. check_constraint_routine_usage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.6. <code class="literal">attributes</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.8. <code class="literal">check_constraint_routine_usage</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-CHARACTER-SETS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.7. <code class="literal">character_sets</code> <a href="#INFOSCHEMA-CHARACTER-SETS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">character_sets</code> identifie les jeux de
   caractères disponibles pour la base de données courante. Comme
   PostgreSQL ne supporte pas plusieurs jeux de caractères dans une
   base de données, cette vue n'en affiche qu'une, celle qui correspond
   à l'encodage de la base de données.
  </p><p>
   Les termes suivants sont utilisés dans le standard SQL :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">répertoire de caractères (<span class="foreignphrase"><em class="foreignphrase">character repertoire</em></span></span></dt><dd><p>
       Un ensemble abstrait de caractères, par exemple
       <code class="literal">UNICODE</code>, <code class="literal">UCS</code> ou
       <code class="literal">LATIN1</code>. Non exposé en tant qu'objet SQL mais
       visible dans cette vue.
      </p></dd><dt><span class="term">forme d'encodage de caractères (<span class="foreignphrase"><em class="foreignphrase">character encoding form</em></span>)</span></dt><dd><p>
       Un encodage d'un certain répertoire de caractères. La plupart
       des anciens répertoires de caractères utilisent seulement un
       encodage. Du coup, il n'y a pas de noms séparés pour eux (par
       exemple <code class="literal">LATIN2</code> est une forme d'encodage
       applicable au répertoire <code class="literal">LATIN2</code>). Par contre,
       Unicode dispose des formats d'encodage <code class="literal">UTF8</code>,
       <code class="literal">UTF16</code>, etc. (ils ne sont pas tous supportés
       par PostgreSQL). Les formes d'encodage ne sont pas exposés comme
       un objet SQL mais ils sont visibles dans cette vue.
      </p></dd><dt><span class="term">jeu de caractères (<span class="foreignphrase"><em class="foreignphrase">character set</em></span>)</span></dt><dd><p>
       Un objet SQL nommé qui identifie un répertoire de caractères, un
       encodage de caractères et un collationnement par défaut. Un jeu
       de caractères prédéfini aura généralement le même nom qu'une
       forme d'encodage mais les utilisateurs peuvent définir d'autres
       noms. Par exemple, le jeu de caractères <code class="literal">UTF8</code>
       identifiera typiquement le répertoire des caractères
       <code class="literal">UCS</code>, la forme d'encodage <code class="literal">UTF8</code>
       et un collationnement par défaut.
      </p></dd></dl></div><p>

   Dans PostgreSQL, un <span class="quote">« <span class="quote">encodage</span> »</span> peut être vu comme un
   jeu de caractères ou une forme d'encodage des caractères. Ils auront
   le même nom et il n'y en a qu'un dans une base de données.
  </p><div class="table" id="id-1.7.6.11.4"><p class="title"><strong>Tableau 37.5. Colonnes de <code class="structname">character_sets</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de character_sets" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Les jeux de caractères ne sont pas actuellement implémentés
        comme des objets du schéma, donc cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Les jeux de caractères ne sont pas actuellement implémentés
        comme des objets du schéma, donc cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du jeu de caractères, mais affiche actuellement le nom
        de l'encodage de la base de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_repertoire</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Répertoire des caractères, affichant <code class="literal">UCS</code>
        si l'encodage est <code class="literal">UTF8</code>, et le nom de
        l'encodage sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">form_of_use</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Forme d'encodage des caractères, identique à l'encodage de
        la base de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_collate_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le collationnement par
        défaut (toujours la base de données courante si un collationnement
        est identifié)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_collate_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le collationnement par défaut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">default_collate_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du collationnement par défaut. Il est identifié comme le
        collationnement qui correspond aux paramètres
        <code class="literal">COLLATE</code> et <code class="literal">CTYPE</code> pour la
        base de données courante. S'il n'y a pas de collationnement, cette
        colonne, le schéma associé et les colonnes du catalogue sont NULL.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>