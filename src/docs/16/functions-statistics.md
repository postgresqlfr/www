<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.30. Fonctions d'informations statistiques</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement" /><link rel="next" href="typeconv.html" title="Chapitre 10. Conversion de types" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions d'informations statistiques</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="typeconv.html" title="Chapitre 10. Conversion de types">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.29. Fonctions de trigger d'événement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 10. Conversion de types</td></tr></table></div><div class="sect1" id="FUNCTIONS-STATISTICS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.30. Fonctions d'informations statistiques <a href="#FUNCTIONS-STATISTICS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-statistics.html#FUNCTIONS-STATISTICS-MCV">9.30.1. Inspecter les listes MCV</a></span></dt></dl></div><a id="id-1.5.8.36.2" class="indexterm"></a><p>
<span class="productname">PostgreSQL</span> fournit une fonction pour inspecter
les statistiques complexes définies en utilisant la commande
<code class="command">CREATE STATISTICS</code>.
</p><div class="sect2" id="FUNCTIONS-STATISTICS-MCV"><div class="titlepage"><div><div><h3 class="title">9.30.1. Inspecter les listes MCV <a href="#FUNCTIONS-STATISTICS-MCV" class="id_link">#</a></h3></div></div></div><a id="id-1.5.8.36.4.2" class="indexterm"></a><pre class="synopsis">
<code class="function">pg_mcv_list_items</code> ( <code class="type">pg_mcv_list</code> ) → <code class="returnvalue">setof record</code>
</pre><p>
 <code class="function">pg_mcv_list_items</code> renvoie un ensemble d'enregistrements
 décrivant tous les éléments enregistrés dans une liste <acronym class="acronym">MCV</acronym>
 multi-colonnes. Elle renvoie les colonnes suivantes :

 </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="literal">index</code></td><td><code class="type">integer</code></td><td>index de l'élément dans la liste <acronym class="acronym">MCV</acronym></td></tr><tr><td><code class="literal">values</code></td><td><code class="type">text[]</code></td><td>valeurs enregistrées dans l'élément MCV</td></tr><tr><td><code class="literal">nulls</code></td><td><code class="type">boolean[]</code></td><td>drapeaux identifiant les valeurs <code class="literal">NULL</code></td></tr><tr><td><code class="literal">frequency</code></td><td><code class="type">double precision</code></td><td>fréquence de cet élément <acronym class="acronym">MCV</acronym></td></tr><tr><td><code class="literal">base_frequency</code></td><td><code class="type">double precision</code></td><td>fréquence de base de cet élément <acronym class="acronym">MCV</acronym></td></tr></tbody></table></div><p>
</p><p>
 La fonction <code class="function">pg_mcv_list_items</code> peut être utilisée comme
 ceci :

 </p><pre class="programlisting">
SELECT m.* FROM pg_statistic_ext join pg_statistic_ext_data on (oid = stxoid),
                pg_mcv_list_items(stxdmcv) m WHERE stxname = 'stts';
 </pre><p>

 Les valeurs du type <code class="type">pg_mcv_list</code> peut être obtenues seulement
 à partir de la colonne
 <code class="structname">pg_statistic_ext_data</code>.<code class="structfield">stxdmcv</code>.
</p></div></div></div></body></html>