<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.2. pg_aggregate</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalogs-overview.html" title="53.1. Aperçu" /><link rel="next" href="catalog-pg-am.html" title="53.3. pg_am" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_aggregate</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalogs-overview.html" title="53.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-am.html" title="53.3. pg_am">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.3. <code class="structname">pg_am</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-AGGREGATE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.2. <code class="structname">pg_aggregate</code> <a href="#CATALOG-PG-AGGREGATE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.4.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_aggregate</code> stocke les informations
   concernant les fonctions d'agrégat. Une fonction d'agrégat est une fonction
   qui opère sur un ensemble de données (typiquement une colonne de chaque ligne
   qui correspond à une condition de requête) et retourne une valeur unique
   calculée à partir de toutes ces valeurs.
   Les fonctions d'agrégat classiques sont
   <code class="function">sum</code> (somme), <code class="function">count</code> (compteur) et
   <code class="function">max</code> (plus grande valeur). Chaque entrée de
   <code class="structname">pg_aggregate</code> est une extension d'une entrée de
   <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.
   L'entrée de <code class="structname">pg_proc</code>
   contient le nom de l'agrégat, les types de données d'entrée et de sortie, et
   d'autres informations similaires aux fonctions ordinaires.
  </p><div class="table" id="id-1.10.4.4.4"><p class="title"><strong>Tableau 53.2. Les colonnes de <code class="structname">pg_aggregate</code></strong></p><div class="table-contents"><table class="table" summary="Les colonnes de pg_aggregate" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggfnoid</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID <code class="structname">pg_proc</code> de la fonction d'agrégat
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggkind</code> <code class="type">char</code>
       </p>
       <p>
        Type d'agrégat :
        <code class="literal">n</code> pour les agrégats <span class="quote">« <span class="quote">normaux</span> »</span> (standards),
        <code class="literal">o</code> pour les agrégats d'<span class="quote">« <span class="quote">ensemble trié</span> »</span>, ou
        <code class="literal">h</code> pour les agrégats d'<span class="quote">« <span class="quote">ensembles hypothétiques</span> »</span>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggnumdirectargs</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre d'arguments directs (non agrégés) d'un ensemble trié ou d'un
        ensemble hypothétique, comptant un tableau variadique comme un seul
        argument. Si cette valeur est égale à <code class="structfield">pronargs</code>,
        l'agrégat doit être variadique et le tableau variadique décrit aussi les
        arguments agrégés ainsi que les arguments directs finaux. Toujours à 0
        pour les agrégats standards.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggtransfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de transition
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggfinalfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction finale (0 s'il n'y en a pas)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggcombinefn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction combine (zero s'il n'y en a pas)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggserialfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de sérialisation (zero s'il n'y en a pas)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggdeserialfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de désérialisation (zero s'il n'y en a pas)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggmtransfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de transition en avant pour le mode d'agrégat avec
        déplacement (zéro sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggminvtransfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de transition inverse pour le mode d'agrégat avec
        déplacement (zéro sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggmfinalfn</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction finale pour le mode d'agrégat avec déplacement (zéro
        sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggfinalextra</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai pour passer des arguments supplémentaires à <code class="structfield">aggfinalfn</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggmfinalextra</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai pour passer des arguments supplémentaires à <code class="structfield">aggmfinalfn</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggfinalmodify</code> <code class="type">char</code>
       </p>
       <p>
        Si <code class="structfield">aggfinalfn</code> modifie la valeur d'état
        de transition :
        <code class="literal">r</code> s'il est en lecture seule,
        <code class="literal">s</code> si <code class="structfield">aggtransfn</code>
        ne peut pas être appliqué après <code class="structfield">aggfinalfn</code>,
        ou <code class="literal">w</code> s'il écrit sur la valeur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggmfinalmodify</code> <code class="type">char</code>
       </p>
       <p>
        Comme <code class="structfield">aggfinalmodify</code>, mais pour
        <code class="structfield">aggmfinalfn</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggsortop</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="53.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Opérateur de tri associé (0 s'il n'y en a pas)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggtranstype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de la donnée interne de transition (état) de la fonction d'agrégat
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggtransspace</code> <code class="type">int4</code>
       </p>
       <p>
        Taille moyenne approximative (en octets) des données de l'état de
        transition, ou zéro pour utiliser une estimation par défaut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggmtranstype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données de la transition interne (état) de la fonction
        d'agrégat pour le mode d'agrégat avec déplacement (zéro sinon)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggmtransspace</code> <code class="type">int4</code>
       </p>
       <p>
        Taille moyenne approximative (en octets) des données d'état de
        transition pour le mode d'agrégat avec déplacement ou zéro pour utiliser
        une estimation par défaut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">agginitval</code> <code class="type">text</code>
       </p>
       <p>
        Valeur initiale de la fonction de transition. C'est un champ texte qui
        contient la valeur initiale dans sa représentation externe en chaîne de
        caractères. Si ce champ est NULL, la valeur d'état de transition
        est initialement NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">aggminitval</code> <code class="type">text</code>
       </p>
       <p>
        La valeur initiale de l'état de transition pour le mode d'agrégat avec
        déplacement. C'est un champ texte contenant la valeur initiale dans sa
        représentation externe sous forme de chaîne. Si ce champ est NULL, la
        valeur de l'état de transition commence avec NULL.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les nouvelles fonctions d'agrégat sont enregistrées avec la commande
   <a class="link" href="sql-createaggregate.html" title="CREATE AGGREGATE"><code class="command">CREATE AGGREGATE</code></a>.
   La <a class="xref" href="xaggr.html" title="38.12. Agrégats utilisateur">Section 38.12</a>  fournit de plus amples informations sur
   l'écriture des fonctions d'agrégat et sur
   la signification des fonctions de transition.
  </p></div></div></body></html>