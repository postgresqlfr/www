<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.6. attributes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-applicable-roles.html" title="37.5. applicable_roles" /><link rel="next" href="infoschema-character-sets.html" title="37.7. character_sets" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">attributes</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-applicable-roles.html" title="37.5. applicable_roles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-character-sets.html" title="37.7. character_sets">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.5. <code class="literal">applicable_roles</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.7. <code class="literal">character_sets</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-ATTRIBUTES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.6. <code class="literal">attributes</code> <a href="#INFOSCHEMA-ATTRIBUTES" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">attributes</code> contient des informations sur les
   attributs des types de données composites définis dans la base.
   (La vue ne donne pas d'informations sur les colonnes de table,
   qui sont quelque fois appelées attributs dans le contexte de PostgreSQL.)
   Seuls ces attributs sont affichés plutôt que ceux auxquels l'utilisateur
   courant a accès (s'il est le propriétaire ou a des droits sur le type).
  </p><div class="table" id="id-1.7.6.10.3"><p class="title"><strong>Tableau 37.4. Colonnes de <code class="structname">attributes</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de attributes" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le type de données (toujours la base
        courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le type de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type de données
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attribute_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de l'attribut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordinal_position</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Position de l'attribut dans le type de données (le décompte commence
        à 1)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attribute_default</code> <code class="type">character_data</code>
       </p>
       <p>
        Expression par défaut de l'attribut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_nullable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si l'attribut peut être NULL,
        <code class="literal">NO</code> dans le cas contraire.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type de données de l'attribut s'il s'agit d'un type interne ou
        <code class="literal">ARRAY</code> s'il s'agit d'un tableau (dans ce cas, voir
        la vue <code class="literal">element_types</code>), sinon
        <code class="literal">USER-DEFINED</code> (dans ce cas, le type est identifié
        dans <code class="literal">attribute_udt_name</code> et les colonnes associées).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_maximum_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un caractère ou une chaîne
        de bits, la longueur maximale déclarée ; NULL pour tous les autres
        types de données ou si aucune longueur maximale n'a été déclarée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_octet_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type caractère,
        la longueur maximale en octets (bytes) d'un datum ; NULL pour tous
        les autres types de données. La longueur maximale en octets dépend de
        la longueur maximum déclarée en caractères (voir ci-dessus) et
        l'encodage du serveur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible avec
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible avec
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible avec
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le collationnement de l'attribut
        (toujours la base de données courante), NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le collationnement de l'attribut, NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du collationnement de l'attribut, NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type numérique, cette colonne
        contient la précision (déclarée ou implicite) du type pour cet attribut.
        La précision indique le nombre de chiffres significatifs. Elle peut être
        exprimée en décimal (base 10) ou en binaire (base 2) comme le précise la
        colonne <code class="literal">numeric_precision_radix</code>. Pour tous les autres
        types de données, cette colonne vaut NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision_radix</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type numérique, cette colonne
        indique la base d'expression des colonnes <code class="literal">numeric_precision</code>
        et <code class="literal">numeric_scale</code>. La valeur est soit 2 soit 10. Pour
        tous les autres types de données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_scale</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type numérique exact,
        cette colonne contient l'échelle (déclarée ou implicite) du type pour cet
        attribut. L'échelle indique le nombre de chiffres significatifs à droite
        du point décimal. Elle peut être exprimée en décimal (base 10) ou en
        binaire (base 2) comme le précise la colonne
        <code class="literal">numeric_precision_radix</code>. Pour tous les autres types
        de données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datetime_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie une date, une heure, un
        horodatage ou un interval, cette colonne contient la précision en
        secondes (déclarée ou implicite) pour cet attribut, c'est-à-dire le
        nombre de chiffres décimaux suivant le point décimal de la valeur
        en secondes. Pour tous les autres types de données, cette colonne
        est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type d'intervalle,
        cette colonne contient la spécification des champs que les intervalles
        incluent pour cet attribut, par exemple <code class="literal">YEAR TO
         MONTH</code>, <code class="literal">DAY TO SECOND</code>, etc. Si aucune
        restriction de champs n'est spécifiée (autrement dit, l'intervalle
        accepte tous les champs) et pour tous les autres types de données,
        ce champ est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span> (voir
        <code class="literal">datetime_precision</code> pour la précision en fraction
        des secondes des attributs du type d'intervalle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attribute_udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base dans laquelle le type de données de l'attribut est défini (toujours
        la base courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attribute_udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma dans lequel le type de données de l'attribut est défini
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attribute_udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type de données de l'attribut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">maximum_cardinality</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Toujours NULL car les tableaux ont toujours une cardinalité maximale
        dans <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dtd_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Un identifiant du descripteur du type de données de l'attribut, unique
        parmi les descripteurs de types de données de la table. Ceci est
        principalement utile pour des jointures avec d'autres instances de tels
        identifiants. (Le format spécifique de l'identifiant n'est pas défini
        et il n'est pas garanti qu'il reste identique dans les versions futures.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_derived_reference_attribute</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Voir aussi dans <a class="xref" href="infoschema-columns.html" title="37.17. columns">Section 37.17</a>, une vue structurée de
   façon similaire, pour plus d'informations sur certaines colonnes.
  </p></div></div></body></html>