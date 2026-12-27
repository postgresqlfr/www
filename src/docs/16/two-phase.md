---
title: "74.4. Transactions en deux phases"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="transactions.html">Traitement des transactions</a></span> » <span class="breadcrumb-node">Transactions en deux phases</span><div class="supported-versions">Supported Versions: <a href="../18/two-phase.html">18</a> / <a href="../17/two-phase.html">17</a> / <strong>16</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="subxacts.html" title="74.3. Sous-transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="transactions.html" title="Chapitre 74. Traitement des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">74.3. Sous-transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 75. Déclaration du catalogue système et contenu initial</td></tr></table></div></div>

## 74\.4\. Transactions en deux phases { id="TWO-PHASE" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> accepte un protocole de validation en
   deux phases (<span class="foreignphrase"><em class="foreignphrase">two-phase commit</em></span> ou
   <acronym class="acronym">2PC</acronym>) qui permet à des systèmes distribués de fonctionner
   ensemble d'une façon transactionnelle. Les commandes sont <code class="command">PREPARE
   TRANSACTION</code>, <code class="command">COMMIT PREPARED</code> et
   <code class="command">ROLLBACK PREPARED</code>. Les transactions en deux phases ont
   pour but d'être utilisées par des systèmes de gestion externe des
   transactions. <span class="productname">PostgreSQL</span> suit les fonctionnalités
   et le modèle proposés par le standard X/Open XA, mais n'implémente pas certains
   aspects moins fréquemment utilisés.
  </p><p>
   Quand l'utilisateur exécute <code class="command">PREPARE TRANSACTION</code>, les
   seules commandes possibles après sont <code class="command">COMMIT PREPARED</code>
   ou <code class="command">ROLLBACK PREPARED</code>. En général, cet état préparé est
   censé avoir une durée de vie très courte, mais des problèmes externes de
   disponibilité pourraient forcer les transactions à rester dans cet état
   pour un long moment. Les transactions préparées rapides sont stockées
   uniquement en mémoire partagée et dans les WAL. Les transactions qui durent
   pendant plusieurs checkpoints sont enregistrées dans le répertoire
   <code class="filename">pg_twophase</code>. Les transactions préparées en cours
   peuvent être inspectées en utilisant la vue <a class="link" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p></div>
