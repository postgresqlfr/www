---
title: "66.2. Transactions et verrouillages"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="transactions.html">Traitement des transactions</a></span> » <span class="breadcrumb-node">Transactions et verrouillages</span><div class="supported-versions">Supported Versions: <a href="../18/xact-locking.html">18</a> / <strong>17</strong> / <a href="../16/xact-locking.html">16</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="transaction-id.html" title="66.1. Transactions et identifiants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="transactions.html" title="Chapitre 66. Traitement des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="subxacts.html" title="66.3. Sous-transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">66.1. Transactions et identifiants </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 66.3. Sous-transactions</td></tr></table></div></div>

## 66\.2\. Transactions et verrouillages { id="XACT-LOCKING" }

<div class="pgContent"><p>
   Les identifiants des transactions en cours d'exécution sont affichées dans la
   vue <a class="link" href="view-pg-locks.html" title="52.12. pg_locks"><code class="structname">pg_locks</code></a>
   et ses colonnes <code class="structfield">virtualxid</code> et
   <code class="structfield">transactionid</code>. Les transactions en lecture seule
   auront un <code class="structfield">virtualxid</code> mais un NULL pour
   <code class="structfield">transactionid</code>, alors que les deux colonnes seront
   remplies pour les transactions en lecture/écriture.
  </p><p>
   Certains types de verrou attendent un <code class="structfield">virtualxid</code>,
   alors que d'autres types de verrou attendent un
   <code class="structfield">transactionid</code>. Les verrous de lecture et écriture
   de lignes sont enregistrés directement dans les lignes verrouillées et
   peuvent être inspectés en utilisant l'extension <a class="xref" href="pgrowlocks.html" title="F.29. pgrowlocks -- afficher des informations sur le verrouillage d'une table">pgrowlocks</a>.
   Les verrous de lignes en lecture peuvent aussi nécessiter l'affectation
   d'identifiants multixact (<code class="literal">mxid</code> ;  voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-MULTIXACT-WRAPAROUND" title="24.1.5.1. Multixacts et cycle">Section 24.1.5.1</a>).
  </p></div>
