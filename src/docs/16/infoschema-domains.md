<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.23. domains</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="infoschema-domain-udt-usage.html" title="37.22. domain_udt_usage" /><link rel="next" href="infoschema-element-types.html" title="37.24. element_types" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">domains</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-domain-udt-usage.html" title="37.22. domain_udt_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-element-types.html" title="37.24. element_types">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.22. <code class="literal">domain_udt_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.24. <code class="literal">element_types</code></td></tr></table></div><div class="sect1" id="INFOSCHEMA-DOMAINS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.23. <code class="literal">domains</code> <a href="#INFOSCHEMA-DOMAINS" class="id_link">#</a></h2></div></div></div><p>
   La vue <code class="literal">domains</code> contient tous les <a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN" title="Domain">domaines</a></em></a> définis dans la
   base de données courante. Seuls sont affichés les domaines auxquels
   l'utilisateur a accès (soit parce qu'il en est le propriétaire, soit parce
   qu'il possède certains droits dessus).
  </p><div class="table" id="id-1.7.6.27.3"><p class="title"><strong>Tableau 37.21. Colonnes de <code class="structname">domains</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de domains" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant le domaine (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le domaine
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du domaine
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Type de données du domaine s'il s'agit d'un type interne, ou
        <code class="literal">ARRAY</code> s'il s'agit d'un tableau (dans ce cas, voir la
        vue <code class="literal">element_types</code>), sinon
        <code class="literal">USER-DEFINED</code> (dans ce cas, le type est
        identifié dans <code class="literal">udt_name</code> et comprend des colonnes
        associées).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_maximum_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si le domaine a un type caractère ou chaîne de bits, la longueur
        maximale déclarée ; NULL pour tous les autres types de données ou
        si aucune longueur maximale n'a été déclarée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_octet_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si le domaine a un type caractère, la longueur maximale en octets (bytes)
        d'un datum ; NULL pour tous
        les autres types de données. La longueur maximale en octets dépend de
        la longueur maximum déclarée en caractères (voir ci-dessus) et
        l'encodage du serveur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le collationnement du domaine
        (toujours la base de données courante), NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le collationnement du domaine, NULL s'il s'agit du
        collationnement par défaut ou si le type de données du domaine
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du collationnement de la domaine, NULL s'il s'agit du
        collationnement par défaut ou si le type de données du domaine
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si le domaine a un type numérique, cette colonne contient la précision
        (déclarée ou implicite) du type de cette colonne. Cette précision
        indique le nombre de chiffres significatifs. Elle peut être exprimée en
        décimal (base 10) ou en binaire (base 2), comme indiqué dans la colonne
        <code class="literal">numeric_precision_radix</code>. Pour les autres types de
        données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision_radix</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si le domaine a un type numérique, cette colonne indique la base des
        valeurs des colonnes <code class="literal">numeric_precision</code> et
        <code class="literal">numeric_scale</code>. La valeur est soit 2 soit 10. Pour tous
        les autres types de données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_scale</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si le domaine contient un type numeric, cette colonne contient l'échelle
        (déclarée ou implicite) du type pour cette colonne. L'échelle indique le
        nombre de chiffres significatifs à droite du point décimal. Elle peut
        être exprimée en décimal (base 10) ou en binaire (base 2), comme indiqué
        dans la colonne <code class="literal">numeric_precision_radix</code>. Pour tous les
        autres types de données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datetime_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si le domaine contient un type date, heure ou intervalle, la précision
        déclarée ; NULL pour les autres types de données ou si la précision
        n'a pas été déclarée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type d'intervalle,
        cette colonne contient la spécification des champs que les intervalles
        incluent pour ce domaine, par exemple <code class="literal">YEAR TO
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
        des secondes des domaines de type d'intervalle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_default</code> <code class="type">character_data</code>
       </p>
       <p>
        Expression par défaut du domaine
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données dans laquelle est défini le type de
        données domaine (toujours la base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma où le type de données domaine est défini
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type de données domaine
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">maximum_cardinality</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Toujours NULL car les tableaux n'ont pas de limite maximale de cardinalité
        dans <span class="productname">PostgreSQL</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dtd_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Un identifiant du descripteur de type de données du domaine, unique
        parmi les descripteurs de type de données restant dans le domaine (ce qui
        est trivial car un domaine contient seulement un descripteur de type de
        données). Ceci est principalement utile pour joindre d'autres instances
        de tels identifiants (le format spécifique de l'identifiant n'est pas
        défini et il n'est pas garanti qu'il restera identique dans les versions
        futures).
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>