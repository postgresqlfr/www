---
title: "Chapitre 74. Traitement des transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Traitement des transactions</span><div class="supported-versions">Supported Versions: <a href="../18/transactions.html">18</a> / <a href="../17/transactions.html">17</a> / <strong>16</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="transaction-id.html" title="74.1. Transactions et identifiants">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">73.7. Heap-Only Tuples (<acronym class="acronym">HOT</acronym>) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 74.1. Transactions et identifiants</td></tr></table></div></div>

## Chapitre 74\. Traitement des transactions { id="TRANSACTIONS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="transaction-id.html">74.1. Transactions et identifiants</a></span></dt><dt><span class="sect1"><a href="xact-locking.html">74.2. Transactions et verrouillages</a></span></dt><dt><span class="sect1"><a href="subxacts.html">74.3. Sous-transactions</a></span></dt><dt><span class="sect1"><a href="two-phase.html">74.4. Transactions en deux phases</a></span></dt></dl></div><p>
  Ce chapitre donne un aperçu du fonctionnement interne du système de gestion
  des transactions de <span class="productname">PostgreSQL</span>. Le mot transaction
  est souvent abrégé en <em class="firstterm">xact</em>.
 </p></div>
