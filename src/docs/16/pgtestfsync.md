<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>pg_test_fsync</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="app-pgrewind.html" title="pg_rewind" /><link rel="next" href="pgtesttiming.html" title="pg_test_timing" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_test_fsync</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pgrewind.html" title="pg_rewind">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgtesttiming.html" title="pg_test_timing">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_rewind</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_test_timing</span></td></tr></table></div><div class="refentry" id="PGTESTFSYNC"><div class="titlepage"></div><a id="id-1.9.5.10.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">pg_test_fsync</span></span></h2><p>pg_test_fsync — déterminer la configuration de <code class="varname">wal_sync_method</code>
   la plus rapide pour <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.5.10.4.1"><code class="command">pg_test_fsync</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div><div class="refsect1" id="id-1.9.5.10.5"><h2>Description</h2><p>
   <span class="application">pg_test_fsync</span> a pour but de donner une idée
   raisonnable de la configuration la plus rapide de <a class="xref" href="runtime-config-wal.html#GUC-WAL-SYNC-METHOD">wal_sync_method</a> sur votre système spécifique, ainsi que de
   fournir des informations de diagnostics dans le cas où un problème
   d'entrées/sorties est identifié. Néanmoins, les différences montrées par
   <span class="application">pg_test_fsync</span> pourraient ne pas faire de grosses
   différences sur une utilisation réelle de la base de données, tout
   spécialement quand de nombreux serveurs de bases de données ne sont pas
   limitées en performance par les journaux de transactions.
   <span class="application">pg_test_fsync</span> rapporte la durée moyenne
   d'opération d'une synchronisation de fichiers en microsecondes pour chaque
   configuration possible de <code class="literal">wal_sync_method</code>, qui peut
   aussi être utilisé pour informer des efforts à optimiser la valeur de <a class="xref" href="runtime-config-wal.html#GUC-COMMIT-DELAY">commit_delay</a>.
  </p></div><div class="refsect1" id="id-1.9.5.10.6"><h2>Options</h2><p>
   <span class="application">pg_test_fsync</span> accepte les options suivantes en
   ligne de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-f</code><br /></span><span class="term"><code class="option">--filename</code></span></dt><dd><p>
       Spécifie le nom du fichier où écrire les données de tests. Ce fichier
       doit être dans le même système de fichiers que le répertoire
       <code class="filename">pg_wal</code>.
       (<code class="filename">pg_wal</code> contient les fichiers <acronym class="acronym">WAL</acronym>.)
       La valeur par défaut est de placer <code class="filename">pg_test_fsync.out</code>
       dans le répertoire courant.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--secs-per-test</code></span></dt><dd><p>
       Indique le nombre de secondes de chaque test. Plus la durée est
       importante, et plus la précision du test est importante, mais plus
       cela prendra du temps. La valeur par défaut est de cinq secondes, ce
       qui permet au programme de terminer en moins de deux minutes.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_test_fsync</span>, puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_test_fsync</span>, puis quitte.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.5.10.7"><h2>Environnement</h2><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut
   utiliser la couleur dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div><div class="refsect1" id="id-1.9.5.10.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a></span></div></div></div></body></html>