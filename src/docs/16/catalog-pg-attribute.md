<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.7. pg_attribute</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-attrdef.html" title="53.6. pg_attrdef" /><link rel="next" href="catalog-pg-authid.html" title="53.8. pg_authid" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_attribute</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-attrdef.html" title="53.6. pg_attrdef">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-authid.html" title="53.8. pg_authid">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.6. <code class="structname">pg_attrdef</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.8. <code class="structname">pg_authid</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-ATTRIBUTE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.7. <code class="structname">pg_attribute</code> <a href="#CATALOG-PG-ATTRIBUTE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.9.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_attribute</code> stocke les informations
   concernant les colonnes des tables. Il y a exactement une ligne de
   <code class="structname">pg_attribute</code> par colonne de table de
   la base de données. (Il y a aussi des attributs pour les index et, en fait,
   tous les objets qui possèdent des entrées dans
   <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.)
  </p><p>
   Le terme attribut, équivalent à colonne, est utilisé pour des raisons
   historiques.
  </p><div class="table" id="id-1.10.4.9.5"><p class="title"><strong>Tableau 53.7. Colonnes de <code class="structname">pg_attribute</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_attribute" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La table à laquelle appartient la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attname</code> <code class="type">name</code>
       </p>
       <p>
        Le nom de la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">atttypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Le type de données de la colonne (zéro pour une colonne supprimée)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attlen</code> <code class="type">int2</code>
       </p>
       <p>
        Une copie de <code class="literal">pg_type.typlen</code> pour le type de la
        colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attnum</code> <code class="type">int2</code>
       </p>
       <p>
        Le numéro de la colonne. La numérotation des colonnes ordinaires
        démarre à 1. Les colonnes système, comme les
        <code class="structfield">ctid</code>, ont des numéros négatifs arbitraires.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attcacheoff</code> <code class="type">int4</code>
       </p>
       <p>
        Toujours -1 sur disque, mais peut être mis à jour lorsque la ligne
        est chargée en mémoire, pour
        mettre en cache l'emplacement de l'attribut dans la ligne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">atttypmod</code> <code class="type">int4</code>
       </p>
       <p>
        Stocke des données spécifiques au type
        de données précisé lors de la création de la table (par exemple, la
        taille maximale d'une colonne de type <code class="type">varchar</code>). Il est
        transmis aux fonctions spécifiques au type d'entrée de données et de
        vérification de taille. La valeur est généralement -1 pour les types
        de données qui n'ont pas besoin de <code class="structfield">atttypmod</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attndims</code> <code class="type">int4</code>
       </p>
       <p>
        Nombre de dimensions, si la colonne est de type tableau, sinon 0.
        (Pour l'instant, le nombre de dimensions des tableaux n'est pas contrôlé,
        donc une valeur autre que 0 indique que <span class="quote">« <span class="quote">c'est un tableau</span> »</span>.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attbyval</code> <code class="type">bool</code>
       </p>
       <p>
        Une copie de <code class="literal">pg_type.typbyval</code> du type de la
        colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attalign</code> <code class="type">char</code>
       </p>
       <p>
        Une copie de <code class="literal">pg_type.typalign</code> du type de
        la colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attstorage</code> <code class="type">char</code>
       </p>
       <p>
        Contient normalement une copie de
        <code class="literal">pg_type.typstorage</code> du type de la colonne.
        Pour les types de données TOASTables, cette valeur
        peut être modifiée après la création de la colonne pour en contrôler
        les règles de stockage.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attcompression</code> <code class="type">char</code>
       </p>
       <p>
        La méthode de compression actuelle de la colonne. Habituellement,
        cette colonne vaut <code class="literal">'\0'</code> pour indiquer
        l'utilisation de la configuration par défaut(voir <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TOAST-COMPRESSION">default_toast_compression</a>). Sinon,
        <code class="literal">'p'</code> sélectionne la compression pglz, alors que
        <code class="literal">'l'</code> sélectionne la compression
        <span class="productname">LZ4</span>. Néanmoins, ce champ est ignoré à
        chaque fois que <code class="structfield">attstorage</code> ne permet pas
        la compression.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attnotnull</code> <code class="type">bool</code>
       </p>
       <p>
        Indique une contrainte de non-nullité de colonne. Il est possible de changer
        cette colonne pour activer ou désactiver cette contrainte.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">atthasdef</code> <code class="type">bool</code>
       </p>
       <p>
        Cette colonne a une expression par défaut ou une expression générée,
        auquel cas il y aura un enregistrement correspondant dans le catalogue
        <a class="link" href="catalog-pg-attrdef.html" title="53.6. pg_attrdef"><code class="structname">pg_attrdef</code></a>
        qui définit réellement
        l'expression. (Vérifiez <code class="structfield">attgenerated</code> pour
        déterminer si c'est une expression par défaut ou générée.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">atthasmissing</code> <code class="type">bool</code>
       </p>
       <p>
        Cette colonne a une valeur qui est utilisée quand la colonne est
        complètement manquante de la ligne, ce qui arrive quand une colonne est
        ajoutée avec une valeur par défaut et non volatile (contrainte
        <code class="literal">DEFAULT</code>) après la création de la ligne. La valeur
        actuellement utilisée est enregistrée dans la colonne
        <code class="structfield">attmissingval</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attidentity</code> <code class="type">char</code>
       </p>
       <p>
        Si vide (<code class="literal">''</code>), alors ce n'est pas une colonne
        identité. Sinon, <code class="literal">a</code> signifie toujours généré alors
        que <code class="literal">d</code> signifie généré par défaut.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attgenerated</code> <code class="type">char</code>
       </p>
       <p>
        Si c'est un octet zéro (<code class="literal">''</code>), alors ce n'est pas une
        colonne générée. Sinon, <code class="literal">s</code> = stockée. (D'autres
        valeurs pourraient être ajoutées dans le futur.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attisdropped</code> <code class="type">bool</code>
       </p>
       <p>
        Indique que la colonne a été supprimée et n'est plus valide. Une
        colonne supprimée est toujours présente physiquement dans la table,
        mais elle est ignorée par l'analyseur de requête et ne peut être
        accédée en SQL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attislocal</code> <code class="type">bool</code>
       </p>
       <p>
        La colonne est définie localement dans la relation. Une
        colonne peut être simultanément définie localement et héritée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attinhcount</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre d'ancêtres directs de la colonne. Une colonne qui a au moins un
        ancêtre ne peut être ni supprimée ni renommée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">attstattarget</code> <code class="type">int2</code>
      </p>
      <p>
       <code class="structfield">attstattarget</code> contrôle le niveau de détails
       des statistiques accumulées pour cette colonne par
       <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>. Une valeur
       zéro indique qu'aucune statistique ne doit être récupérée. Une valeur
       négative demande d'utiliser la cible de statistiques par défaut du
       système. La signification exacte des valeurs positives est dépendante
       de la donnée. Pour les types de données scalaires,
       <code class="structfield">attstattarget</code> est à la fois le nombre cible
       des <span class="quote">« <span class="quote">valeurs les plus communes</span> »</span> à récupérer et le nombre
       cible des paniers de l'histogramme à créer.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attcollation</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="53.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Le collationnement défini de la colonne, ou zéro si la colonne
        n'est pas un type de données collationnable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès niveau colonne, s'il y en a qui ont été spécifiquement
        accordés à cette colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options au niveau colonne, en tant que chaînes du type
        <span class="quote">« <span class="quote">motclé=valeur</span> »</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attfdwoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options du wrapper de données distances, au niveau colonne, en tant que
        chaînes du type <span class="quote">« <span class="quote">keyword=value</span> »</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">attmissingval</code> <code class="type">anyarray</code>
       </p>
       <p>
        Cette colonne a un tableau à un élément contenant la valeur utilisée
        quand la colonne est complètement manquante de la ligne, comme cela
        peut survenir quand la colonne est ajoutée avec une valeur par défaut
        (<code class="literal">DEFAULT</code>) non volatile après la création de la
        ligne. La valeur est seulement utilisée quand
        <code class="structfield">atthasmissing</code> est true. S'il n'y a pas de
        valeur, la colonne est NULL.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Dans l'entrée <code class="structname">pg_attribute</code> d'une colonne
   supprimée, <code class="structfield">atttypid</code> est réinitialisée à
   0 mais <code class="structfield">attlen</code> et les autres champs copiés à
   partir de <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>
   sont toujours valides. Cet arrangement est
   nécessaire pour s'adapter à la situation où le type de données de la
   colonne supprimée a été ensuite supprimé et qu'il n'existe donc plus de
   ligne <code class="structname">pg_type</code>. <code class="structfield">attlen</code> et les
   autres champs peuvent être utilisés pour interpréter le contenu
   d'une ligne de la table.
  </p></div></div></body></html>