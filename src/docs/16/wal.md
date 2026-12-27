---
title: "Chapitre 30. Fiabilité et journaux de transaction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Fiabilité et journaux de transaction</span><div class="supported-versions">Supported Versions: <a href="../18/wal.html">18</a> / <a href="../17/wal.html">17</a> / <strong>16</strong> / <a href="../15/wal.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="disk-full.html" title="29.2. Panne pour disque saturé">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="wal-reliability.html" title="30.1. Fiabilité">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.2. Panne pour disque saturé </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 30.1. Fiabilité</td></tr></table></div></div>

## Chapitre 30\. Fiabilité et journaux de transaction { id="WAL" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="wal-reliability.html">30.1. Fiabilité</a></span></dt><dt><span class="sect1"><a href="checksums.html">30.2. Sommes de contrôle pour les données</a></span></dt><dd><dl><dt><span class="sect2"><a href="checksums.html#CHECKSUMS-OFFLINE-ENABLE-DISABLE">30.2.1. Vérification hors ligne des sommes de contrôle</a></span></dt></dl></dd><dt><span class="sect1"><a href="wal-intro.html">30.3. Write-Ahead Logging (<acronym class="acronym">WAL</acronym>)</a></span></dt><dt><span class="sect1"><a href="wal-async-commit.html">30.4. Validation asynchrone (Asynchronous Commit)</a></span></dt><dt><span class="sect1"><a href="wal-configuration.html">30.5. Configuration des journaux de transaction</a></span></dt><dt><span class="sect1"><a href="wal-internals.html">30.6. Vue interne des journaux de transaction</a></span></dt></dl></div><p>
  Ce chapitre explique comment contrôler la fiabilité de
  <span class="productname">PostgreSQL</span>, y compris les détails sur
  le journal de transactions (Write-Ahead Log, ou <acronym class="acronym">WAL</acronym>).
 </p></div>
