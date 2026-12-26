<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.6. Index d'unicité</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples" /><link rel="next" href="indexes-expressional.html" title="11.7. Index d'expressions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index d'unicité</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-expressional.html" title="11.7. Index d'expressions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.5. Combiner des index multiples </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.7. Index d'expressions</td></tr></table></div><div class="sect1" id="INDEXES-UNIQUE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.6. Index d'unicité <a href="#INDEXES-UNIQUE" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.9.2" class="indexterm"></a><p>
   Les index peuvent aussi être utilisés pour garantir l'unicité des
   valeurs d'une colonne, ou l'unicité des valeurs combinées de plusieurs
   colonnes.
   </p><pre class="synopsis">CREATE UNIQUE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> (<em class="replaceable"><code>colonne</code></em> [<span class="optional">, ...</span>]) [<span class="optional"> NULLS [<span class="optional"> NOT </span>]optional&gt; DISTINCT </span>];</pre><p>
   À ce jour, seuls les index B-tree peuvent être déclarés uniques.
  </p><p>
   Lorsqu'un index est déclaré unique, il ne peut exister plusieurs lignes
   d'une table qui possèdent la même valeur indexée. Par défaut, les valeurs
   NULL dans une colonne d'unicité ne sont pas considérées comme égales,
   permettant ainsi plusieurs valeurs NULL dans la colonne. L'option
   <code class="literal">NULLS NOT DISTINCT</code> modifie ceci et fait que l'index
   traite les valeurs NULL comme identiques. Un index d'unicité multicolonne
   ne rejette que les cas où toutes les colonnes indexées sont égales sur
   plusieurs lignes.
  </p><p>
   <span class="productname">PostgreSQL</span> crée automatiquement un index
   d'unicité à la déclaration d'une contrainte d'unicité ou d'une clé primaire
   sur une table. L'index porte sur les colonnes qui composent la clé primaire
   ou la contrainte d'unicité (au besoin, il s'agit d'un index multicolonne).
   C'est cet index qui assure le mécanisme de vérification de la contrainte.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il n'est pas nécessaire de créer manuellement un index sur les colonnes
    uniques. Cela duplique l'index créé automatiquement.
   </p></div></div></div></body></html>