<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.51. pg_statistic</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-shseclabel.html" title="53.50. pg_shseclabel" /><link rel="next" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_statistic</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-shseclabel.html" title="53.50. pg_shseclabel">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-statistic-ext.html" title="53.52. pg_statistic_ext">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.50. <code class="structname">pg_shseclabel</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.52. <code class="structname">pg_statistic_ext</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-STATISTIC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.51. <code class="structname">pg_statistic</code> <a href="#CATALOG-PG-STATISTIC" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.53.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_statistic</code> stocke des données
   statistiques sur le contenu de la base de données. Les entrées sont créées
   par <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>, puis
   utilisées par le planificateur de requêtes.
   Les données statistiques sont, par définition des approximations,
   même si elles sont à jour.
  </p><p>
   D'habitude, il existe une entrée, avec
   <code class="structfield">stainherit</code> = <code class="literal">false</code>, pour
   chaque colonne de table qui a été analysée. Si la table a des enfants ou
   des partitions, une
   seconde entrée avec <code class="structfield">stainherit</code> =
   <code class="literal">true</code> est aussi créé. Cette ligne représente les
   statistiques de la colonne sur l'arbre d'héritage, autrement dit les
   statistiques pour les données que vous voyez avec
   <code class="literal">SELECT <em class="replaceable"><code>colonne</code></em> FROM
    <em class="replaceable"><code>table</code></em>*</code>, alors que la ligne
   <code class="structfield">stainherit</code> = <code class="literal">false</code> représente
   le résultat de
   <code class="literal">SELECT <em class="replaceable"><code>column</code></em> FROM ONLY <em class="replaceable"><code>table</code></em></code>.
  </p><p>
   <code class="structname">pg_statistic</code> stocke aussi les données
   statistiques des valeurs des expressions d'index. Elles sont décrites
   comme si elles étaient de vraies colonnes ; en particulier,
   <code class="structfield">starelid</code> référence l'index. Néanmoins, aucune
   entrée n'est effectuée pour une colonne d'index ordinaire sans expression
   car cela est redondant avec l'entrée correspondant à la colonne sous-jacente de la
   table. Actuellement, les entrées pour les expressions d'index ont toujours
   <code class="structfield">stainherit</code> = <code class="literal">false</code>.
  </p><p>
   Comme des statistiques différentes peuvent être appropriées pour des types de
   données différents, <code class="structname">pg_statistic</code> ne fait
   qu'un minimum de suppositions sur les types de statistiques qu'il
   stocke. Seules des statistiques extrêmement générales (comme les valeurs
   NULL) ont des colonnes dédiées. Tout le reste est stocké dans des
   <span class="quote">« <span class="quote">connecteurs</span> »</span>, groupes de colonnes associées
   dont le contenu est identifié par un numéro de code dans l'une des colonnes
   du connecteur. Pour plus d'information, voir
   <code class="filename">src/include/catalog/pg_statistic.h</code>.
  </p><p>
   <code class="structname">pg_statistic</code> ne doit pas être lisible par le
   public,
   car même les données statistiques sont sensibles.
   (Exemple : les valeurs maximales et minimales d'une colonne de salaire
   peuvent être intéressantes).
   <a class="link" href="view-pg-stats.html" title="54.27. pg_stats"><code class="structname">pg_stats</code></a> est
   une vue sur <code class="structname">pg_statistic</code> accessible à tous, qui
   n'expose que les informations sur les tables accessibles à
   l'utilisateur courant.
  </p><div class="table" id="id-1.10.4.53.8"><p class="title"><strong>Tableau 53.51. Colonnes de <code class="structname">pg_statistic</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_statistic" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">starelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table ou index à qui la colonne décrite appartient
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">staattnum</code> <code class="type">int2</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="53.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        Numéro de la colonne décrite
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stainherit</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, les statistiques incluent les valeurs des colonnes enfants de
        l'héritage, pas uniquement les valeurs de la relation spécifiée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stanullfrac</code> <code class="type">float4</code>
       </p>
       <p>
        Fraction des entrées de la colonne qui ont une valeur
        NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stawidth</code> <code class="type">int4</code>
       </p>
       <p>
        Taille moyenne, en octets, des entrées non NULL
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stadistinct</code> <code class="type">float4</code>
       </p>
       <p>
        Nombre de valeurs distinctes non NULL dans la colonne. Une
        valeurs positive est le nombre réel de valeurs distinctes. Une valeur
        négative est le négatif d'un multiplieur pour le nombre de lignes dans
        la table ;
        par exemple, une colonne dans laquelle 90% des lignes ne sont pas NULL
        et dans laquelle chaque valeur non NULL apparaît deux fois en moyenne,
        pourrait être représentée avec un
        <code class="structfield">stadistinct</code> à -0,4.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stakind<em class="replaceable"><code>N</code></em></code> <code class="type">int2</code>
       </p>
       <p>
        Numéro de code indiquant le type de statistiques stockées dans
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em> de la ligne de
        <code class="structname">pg_statistic</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">staop<em class="replaceable"><code>N</code></em></code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Opérateur utilisé pour dériver les statistiques stockées dans
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em>. Par exemple, un
        connecteur d'histogramme montre l'opérateur <code class="literal">&lt;</code>,
        qui définit l'ordre de tri des données.
        Zéro si le type de statistique ne requiert pas un opérateur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stacoll<em class="replaceable"><code>N</code></em></code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Le collationnement utilisé pour dériver les statistiques enregistrées
        dans le <em class="replaceable"><code>N</code></em>-ième <span class="quote">« <span class="quote">slot</span> »</span>. Par
        exemple, un slot histogramme pour une colonne collationnable
        afficherait le collationnement qui définit l'ordre de tri de la donnée.
        Zéro pour les données sans collationnement.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stanumbers<em class="replaceable"><code>N</code></em></code> <code class="type">float4[]</code>
       </p>
       <p>
        Statistiques numériques du type approprié pour
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em> ou NULL si le type
        de connecteur n'implique pas de valeurs numériques.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">stavalues<em class="replaceable"><code>N</code></em></code> <code class="type">anyarray</code>
       </p>
       <p>
        Valeurs de données de la colonne du type approprié pour
        <span class="quote">« <span class="quote">le connecteur</span> »</span> numéro <em class="replaceable"><code>N</code></em> ou NULL si
        le type de connecteur ne stocke aucune valeur de données. Chaque valeur
        d'élément du tableau est en fait du type de données de la colonne
        indiquée, ou un type en relation comme un type élément d'un tableau, si
        bien qu'il n'y a aucun moyen de définir le type de ces colonnes
        plus précisément qu'avec le type <code class="type">anyarray</code> (tableau quelconque).
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>