<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.20. Type pg_lsn</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-oid.html" title="8.19. Types identifiant d'objet" /><link rel="next" href="datatype-pseudo.html" title="8.21. Pseudo-Types" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type <code class="type">pg_lsn</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-oid.html" title="8.19. Types identifiant d'objet">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-pseudo.html" title="8.21. Pseudo-Types">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.19. Types identifiant d'objet </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.21. Pseudo-Types</td></tr></table></div><div class="sect1" id="DATATYPE-PG-LSN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.20. Type <code class="type">pg_lsn</code> <a href="#DATATYPE-PG-LSN" class="id_link">#</a></h2></div></div></div><a id="id-1.5.7.28.2" class="indexterm"></a><p>
    Le type de données <code class="type">pg_lsn</code> peut être utilisé pour stocker des
    données LSN (Log Sequence Number ou Numéro de Séquence de Journal), qui
    sont un pointeur vers une position dans les journaux de transactions. Ce
    type est une représentation de <code class="type">XLogRecPtr</code> et un type système
    interne de <span class="productname">PostgreSQL</span>.
   </p><p>
    En interne, un LSN est un entier sur 64 bits, représentant une position
    d'octet dans le flux des journaux de transactions.  Il est affiché comme
    deux nombres hexadécimaux allant jusqu'à 8 caractères chacun, séparés par
    un slash. Par exemple, <code class="literal">16/B374D848</code>.  Le type
    <code class="type">pg_lsn</code> gère les opérateurs de comparaison standard, comme
    <code class="literal">=</code> et <code class="literal">&gt;</code>.  Deux LSN peuvent être
    soustraits en utilisant l'opérateur <code class="literal">-</code>.  Le résultat est
    le nombre d'octets séparant ces deux emplacements dans les journaux de
    transactions. De plus, un nombre d'octets peut être additionné ou
    soustrait à un LSN en utilisant respectivement les opérateurs <code class="literal">+
    (pg_lsn,numeric)</code> et <code class="literal">-(pg_lsn,numeric)</code>. Notez
    que le LSN calculé sera dans l'intervalle de type <code class="type">pg_lsn</code>,
    i.e. entre <code class="literal">0/0</code> et
    <code class="literal">FFFFFFFF/FFFFFFFF</code>.
   </p></div></div></body></html>