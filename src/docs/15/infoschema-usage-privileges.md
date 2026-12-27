---
title: "37.59. usage_privileges"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">usage_privileges</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-usage-privileges.html">18</a> / <a href="../17/infoschema-usage-privileges.html">17</a> / <a href="../16/infoschema-usage-privileges.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="infoschema-udt-privileges.html" title="37.58. udt_privileges">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-user-defined-types.html" title="37.60. user_defined_types">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.58. <code class="literal">udt_privileges</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.60. <code class="literal">user_defined_types</code></td></tr></table></div></div>

## 37\.59\. <code class="literal">usage\_privileges</code> { id="INFOSCHEMA-USAGE-PRIVILEGES" }

<div class="pgContent"><p>
   La vue <code class="literal">usage_privileges</code> identifie les
   privilèges d'<code class="literal">USAGE</code> accordés sur différents objets à un rôle
   actif ou par un rôle actif. Sous <span class="productname">PostgreSQL</span>,
   cela s'applique aux domaines. Puisqu'il n'y a pas de réels
   privilèges sur les domaines sous <span class="productname">PostgreSQL</span>,
   cette vue est affiche les privilèges <code class="literal">USAGE</code> implicitement
   octroyés à <code class="literal">PUBLIC</code> pour tous les collationnements, domaines, wrappers de
   données distantes, serveurs distants et séquences. Il y a une ligne pour chaque
   combinaison d'objet, de donneur et de receveur.
  </p><p>
   Comme les collationnements n'ont pas de vrais droits dans
   <span class="productname">PostgreSQL</span>, cette vue affiche des droits
   <code class="literal">USAGE</code> implicites, non donnables à d'autres, et
   donnés par le propriétaire à <code class="literal">PUBLIC</code> pour tous les
   collationnements. Les autres types d'objets affichent néanmoins de vrais droits.
  </p><p>
   Dans PostgreSQL, les séquences supportent aussi les droits
   <code class="literal">SELECT</code> et <code class="literal">UPDATE</code> en plus du droit
   <code class="literal">USAGE</code>. Ils ne sont pas dans le standard et du coup ils
   ne sont pas visibles dans le schéma d'information.
  </p><div class="table" id="id-1.7.6.63.5"><p class="title"><strong>Tableau 37.57. Colonnes de <code class="structname">usage_privileges</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de usage_privileges" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantor</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle qui a donné ce droit
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">grantee</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du rôle auquel ce droit a été donné
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données qui contient l'objet (toujours la base
        de données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma qui contient l'objet, si applicable,
        sinon une chaîne vide
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de l'objet
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">object_type</code> <code class="type">character_data</code>
       </p>
       <p>
        <code class="literal">COLLATION</code>, <code class="literal">DOMAIN</code>,
        <code class="literal">FOREIGN DATA WRAPPER</code> <code class="literal">FOREIGN
         SERVER</code> ou <code class="literal">SEQUENCE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">privilege_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Toujours <code class="literal">USAGE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_grantable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si le droit peut être donné,
        <code class="literal">NO</code> dans le cas contraire
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
