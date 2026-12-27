---
title: "51.33. pg_opclass"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_opclass</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-opclass.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-opclass.html">16</a> / <a href="../15/catalog-pg-opclass.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-namespace.html" title="51.32. pg_namespace">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-operator.html" title="51.34. pg_operator">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.32. <code class="structname">pg_namespace</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.34. <code class="structname">pg_operator</code></td></tr></table></div></div>

## 51\.33\. <code class="structname">pg\_opclass</code> { id="CATALOG-PG-OPCLASS" }

<div class="pgContent"><a id="id-1.10.4.35.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_opclass</code> définit les classes
   d'opérateurs de méthodes d'accès aux index. Chaque classe d'opérateurs définit
   la sémantique pour les colonnes d'index d'un type particulier et d'une
   méthode d'accès particulière. Une classe d'opérateurs définit essentiellement
   qu'une famille d'opérateur particulier est applicable à un type de données
   indexable particulier. L'ensemble des opérateurs de la famille actuellement
   utilisables avec la colonne indexée sont tous ceux qui acceptent le type de
   données de la colonne en tant qu'entrée du côté gauche.
  </p><p>
   Les classes d'opérateurs sont longuement décrites dans la
   <a class="xref" href="xindex.html" title="36.16. Interfacer des extensions d'index">Section 36.16</a>.
  </p><div class="table" id="id-1.10.4.35.5"><p class="title"><strong>Tableau 51.33. Colonnes de <code class="structname">pg_opclass</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_opclass" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcmethod</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-am.html" title="51.3. pg_am"><code class="structname">pg_am</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Méthode d'accès à l'index pour laquelle est définie la classe
        d'opérateurs
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la classe d'opérateurs
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        <span class="foreignphrase"><em class="foreignphrase">Namespace</em></span> de la classe d'opérateurs
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la classe d'opérateurs
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcfamily</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-opfamily.html" title="51.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Famille d'opérateur contenant la classe d'opérateurs
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcintype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="51.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données que la classe d'opérateurs indexe
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opcdefault</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la classe d'opérateurs est la classe par défaut pour
        <code class="structfield">opcintype</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">opckeytype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="51.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données stocké dans l'index ou 0 s'il s'agit du même que
        <code class="structfield">opcintype</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   L'<code class="structfield">opcmethod</code> d'une classe d'opérateurs doit
   coïncider avec l'<code class="structfield">opfmethod</code> de la famille
   d'opérateurs qui le contient. Il ne doit pas non plus y avoir plus d'une
   ligne <code class="structname">pg_opclass</code> pour laquelle
   <code class="structfield">opcdefault</code> est vrai, quelque soit la combinaison de
   <code class="structfield">opcmethod</code> et <code class="structfield">opcintype</code>.
  </p></div>
