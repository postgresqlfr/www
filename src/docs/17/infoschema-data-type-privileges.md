---
title: "35.20. data_type_privileges"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">data_type_privileges</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-data-type-privileges.html">18</a> / <strong>17</strong> / <a href="../16/infoschema-data-type-privileges.html">16</a> / <a href="../15/infoschema-data-type-privileges.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-constraint-table-usage.html" title="35.19. constraint_table_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 35. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-domain-constraints.html" title="35.21. domain_constraints">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.19. <code class="literal">constraint_table_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.21. <code class="literal">domain_constraints</code></td></tr></table></div></div>

## 35\.20\. <code class="literal">data\_type\_privileges</code> { id="INFOSCHEMA-DATA-TYPE-PRIVILEGES" }

<div class="pgContent"><p>
   La vue <code class="literal">data_type_privileges</code> identifie tous les
   descripteurs de type de données auxquels l'utilisateur a accès, parce qu'il en
   est le propriétaire ou parce qu'il dispose de quelque droit sur le
   descripteur. Un descripteur de type de données est créé lorsqu'un type de
   données est utilisé dans la définition d'une colonne de table, d'un domaine ou
   d'une fonction (en tant que paramètre ou code de retour). Il stocke alors quelques
   informations sur l'utilisation du type de données (par exemple la
   longueur maximale déclarée, si applicable). Chaque descripteur de type de
   données se voit affecter un identifiant unique parmi les descripteurs de type de
   données affectés à un objet (table, domaine, fonction). Cette vue n'est
   probablement pas utile pour les applications, mais elle est utilisée pour définir
   d'autres vues dans le schéma d'information.
  </p><div class="table" id="id-1.7.6.24.3"><p class="title"><strong>Tableau 35.18. Colonnes de <code class="structname">data_type_privileges</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de data_type_privileges" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant l'objet décrit (toujours la
        base de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant l'objet décrit
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de l'objet décrit
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Le type d'objet décrit : fait partie de
        <code class="literal">TABLE</code> (le descripteur de type de données concerne une
        colonne de cette table), <code class="literal">DOMAIN</code> (le descripteur
        concerne ce domaine), <code class="literal">ROUTINE</code> (le descripteur est lié
        à un type de paramètre ou de code de retour de cette fonction).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dtd_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        L'identifiant du descripteur de type de données, unique parmi les
        descripteurs de type de données pour le même objet.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
