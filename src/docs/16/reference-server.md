---
title: "Applications relatives au serveur PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-node">Applications relatives au serveur PostgreSQL</span><div class="supported-versions">Supported Versions: <a href="../18/reference-server.html">18</a> / <a href="../17/reference-server.html">17</a> / <strong>16</strong> / <a href="../15/reference-server.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-vacuumdb.html" title="vacuumdb">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference.html" title="Partie VI. Référence">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-initdb.html" title="initdb">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">vacuumdb</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">initdb</span></td></tr></table></div></div>

# Applications relatives au serveur PostgreSQL { id="REFERENCE-SERVER" }

<div class="pgContent"><hr /><div class="partintro" id="id-1.9.5.2"><div></div><p>
    Cette partie contient des informations de référence concernant les applications et
    les outils relatifs au serveur <span class="productname">PostgreSQL</span>. Ces
    commandes n'ont d'utilité que si elles sont lancées sur la machine sur laquelle le serveur
    fonctionne. D'autres programmes utilitaires sont listés
    dans la <a class="xref" href="reference-client.html" title="Applications client de PostgreSQL">Applications client de PostgreSQL</a>.
   </p><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="refentrytitle"><a href="app-initdb.html"><span class="application">initdb</span></a></span><span class="refpurpose"> — Créer un nouveau « cluster / instance »</span></dt><dt><span class="refentrytitle"><a href="pgarchivecleanup.html"><span class="application">pg_archivecleanup</span></a></span><span class="refpurpose"> — nettoie les archives des journaux de transactions
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgchecksums.html"><span class="application">pg_checksums</span></a></span><span class="refpurpose"> — Active, désactive ou vérifie les sommes de contrôle des fichiers
   de données d'une instance <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgcontroldata.html"><span class="application">pg_controldata</span></a></span><span class="refpurpose"> — afficher les informations de contrôle d'un groupe de bases de
   données <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pg-ctl.html"><span class="application">pg_ctl</span></a></span><span class="refpurpose"> — initialiser, démarrer, arrêter ou contrôler le serveur
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgresetwal.html"><span class="application">pg_resetwal</span></a></span><span class="refpurpose"> — réinitialiser les WAL et les autres informations de contrôle
   d'une instance <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgrewind.html"><span class="application">pg_rewind</span></a></span><span class="refpurpose"> — synchronise le répertoire des données de
   <span class="productname">PostgreSQL</span> avec un autre répertoire de données
  </span></dt><dt><span class="refentrytitle"><a href="pgtestfsync.html"><span class="application">pg_test_fsync</span></a></span><span class="refpurpose"> — déterminer la configuration de <code class="varname">wal_sync_method</code>
   la plus rapide pour <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="pgtesttiming.html"><span class="application">pg_test_timing</span></a></span><span class="refpurpose"> — mesure de l'impact du chronométrage</span></dt><dt><span class="refentrytitle"><a href="pgupgrade.html"><span class="application">pg_upgrade</span></a></span><span class="refpurpose"> — met à jour une instance du serveur <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="pgwaldump.html"><span class="application">pg_waldump</span></a></span><span class="refpurpose"> — affiche une version lisible du contenu des fichiers WAL
   (journaux de transactions) d'une instance
   <span class="productname">PostgreSQL</span>
  </span></dt><dt><span class="refentrytitle"><a href="app-postgres.html"><span class="application">postgres</span></a></span><span class="refpurpose"> — Serveur de bases de données <span class="productname">PostgreSQL</span></span></dt></dl></div></div></div>
