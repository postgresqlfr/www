<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.52. pg_statistic_ext</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-statistic.html" title="53.51. pg_statistic" /><link rel="next" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_statistic_ext</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-statistic.html" title="53.51. pg_statistic">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.51. <code class="structname">pg_statistic</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.53. <code class="structname">pg_statistic_ext_data</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-STATISTIC-EXT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.52. <code class="structname">pg_statistic_ext</code> <a href="#CATALOG-PG-STATISTIC-EXT" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.54.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_statistic_ext</code> contient des
   définitions des statistiques étendues pour l'optimiseur de requêtes. Chaque ligne de ce
   catalogue correspond à un <em class="firstterm">objet statistique</em> créé
   avec <a class="link" href="sql-createstatistics.html" title="CREATE STATISTICS"><code class="command">CREATE STATISTICS</code></a>.
  </p><p>
   Normalement, il existe un enregistrement, avec
   <code class="structfield">stxdinherit</code> = <code class="literal">false</code>, pour
   chaque objet statistique qui a été analysé. Si la table a un fils dans un
   héritage ou une partition, un deuxième enregistrelent avec
   <code class="structfield">stxdinherit</code> = <code class="literal">true</code> est aussi
   créé.  Cette ligne représente l'objet statistique dansl'arbre d'héritage, par
   exemple les statistiques pour les données que vous verriez avec
   <code class="literal">SELECT * FROM <em class="replaceable"><code>table</code></em>*</code>, alors
   qu'une ligne <code class="structfield">stxdinherit</code> =
   <code class="literal">false</code> représente le résultat de <code class="literal">SELECT * FROM
   ONLY <em class="replaceable"><code>table</code></em></code>.
  </p><p>
   Tout comme <a class="link" href="catalog-pg-statistic.html" title="53.51. pg_statistic"><code class="structname">pg_statistic</code></a>,
   <code class="structname">pg_statistic_ext_data</code> ne doit
   pas être lisible par tout le monde car son contenu peut être considéré
   comme sensible. (Par exemple, les combinaisons de valeurs les plus communes
   des colonnes  pourraient être intéressantes.) <a class="link" href="view-pg-stats-ext.html" title="54.28. pg_stats_ext"><code class="structname">pg_stats_ext</code></a>
   est une vue, lisible par tout le monde, interrogeant
   <a class="link" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext"><code class="structname">pg_statistic_ext</code></a>
   (après une jointure sur
   <code class="structname">pg_statistic_ext</code>) en exposant uniquement les
   informations sur les tables dont l'utilisateur courant est le propriétaire.
  </p><div class="table" id="id-1.10.4.54.6"><p class="title"><strong>Tableau 53.52. Colonnes de <code class="structname">pg_statistic_ext</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_statistic_ext" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">stxrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table contenant les colonnes décrites par cet objet
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'objet statistique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du schéma contenant l'objet statistique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de l'objet statistique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxstattarget</code> <code class="type">int4</code>
       </p>
       <p>
        <code class="structfield">stxstattarget</code> contrôle le niveau de détail
        des statistiques accumulées pour cet objet statistique par <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>. Une valeur
        zéro indique qu'aucune statistique
        ne doit être récupérée. Une valeur négative indique d'utiliser le
        maximum des cibles statistiques des colonnes référencées, si elles sont
        configurés, ou la cible par défaut du système. Les valeurs positives de
        <code class="structfield">stxstattarget</code> déterminent le nombre cible de
        <span class="quote">« <span class="quote">valeurs les plus communes</span> »</span> à récupérer.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxkeys</code> <code class="type">int2vector</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        Un tableau de numéros de colonnes, indiquant les colonnes de la table couvertes par l'objet statistique ;
        par exemple, une valeur <code class="literal">1 3</code> signifierait que les première et troisième colonnes de
        la table sont couvertes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxkind</code> <code class="type">char[]</code>
       </p>
       <p>
        Un tableau contenant des codes pour les types statistiques
        activés ; les valeurs valides sont :
        <code class="literal">d</code> pour des statistiques n-distinct,
        <code class="literal">f</code> pour des statistiques de dépendance fonctionnelle,
        <code class="literal">m</code> pour des statistiques sur les valeurs les plus
        communes (<span class="foreignphrase"><em class="foreignphrase">most common values</em></span> ou
        <acronym class="acronym">MCV</acronym>)
        et <code class="literal">e</code> pour des statistiques sur des expressions
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stxexprs</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbres d'expression (dans la représentation
        <code class="function">nodeToString()</code>) pour les attributs des objets
        statistiques qui ne sont pas de simples références de colonnes. C'est
        une liste avec une un élément par expression. Null si tous les
        attributs des objets statistiques sont des références simples.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Un enregistrement de <code class="structname">pg_statistic_ext</code> est rempli
   complètement lors du <a class="link" href="sql-createstatistics.html" title="CREATE STATISTICS"><code class="command">CREATE
   STATISTICS</code></a>, mais les vraies valeurs statistiques ne sont
   pas calculées à ce moment-là. Les commandes <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> ultérieures
   calculent les valeurs souhaitées et peuplent l'enregistrement dans <a class="link" href="catalog-pg-statistic-ext-data.html" title="53.53. pg_statistic_ext_data"><code class="structname">pg_statistic_ext_data</code></a>.
  </p></div></div></body></html>