---
title: "37.66. views"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">views</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-views.html">18</a> / <a href="../17/infoschema-views.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-views.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-view-table-usage.html" title="37.65. view_table_usage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="server-programming.html" title="Partie V. Programmation serveur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.65. <code class="literal">view_table_usage</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie V. Programmation serveur</td></tr></table></div></div>

## 37\.66\. <code class="literal">views</code> { id="INFOSCHEMA-VIEWS" }

<div class="pgContent"><p>
   La vue <code class="literal">views</code> contient toutes les vues définies dans la
   base de données courantes. Seules sont affichées les vues auxquelles
   l'utilisateur a accès (parce qu'il en est le propriétaire ou qu'il dispose
   de privilèges).
  </p><div class="table" id="id-1.7.6.70.3"><p class="title"><strong>Tableau 37.64. Colonnes de <code class="structname">views</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de views" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient la vue (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la vue
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">view_definition</code> <code class="type">character_data</code>
       </p>
       <p>
        Expression de la requête définissant la vue (NULL si la vue n'appartient
        pas à un rôle actif)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">check_option</code> <code class="type">character_data</code>
       </p>
       <p>
        <code class="literal">CASCADED</code> ou <code class="literal">LOCAL</code> si la vue est
        définie avec l'option <code class="literal">CHECK OPTION</code>,
        <code class="literal">NONE</code> dans le cas contraire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_updatable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la vue est actualisable (autorise
        <code class="command">UPDATE</code> et <code class="command">DELETE</code>),
        <code class="literal">NO</code> dans le cas contraire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_insertable_into</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> s'il est possible d'insérer des données dans la
        vue (autorise <code class="command">INSERT</code>), <code class="literal">NO</code> dans le
        cas contraire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_trigger_updatable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la vue dispose d'un trigger
        <code class="literal">INSTEAD OF</code> pour l'opération
        <code class="command">UPDATE</code>, <code class="literal">NO</code> dans le cas
        contraire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_trigger_deletable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la vue dispose d'un trigger
        <code class="literal">INSTEAD OF</code> pour l'opération
        <code class="command">DELETE</code>, <code class="literal">NO</code> dans le cas
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_trigger_insertable_into</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la vue dispose d'un trigger
        <code class="literal">INSTEAD OF</code> pour l'opération
        <code class="command">INSERT</code>, <code class="literal">NO</code> dans le cas
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
