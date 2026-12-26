<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>74.4. Transactions en deux phases</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="subxacts.html" title="74.3. Sous-transactions" /><link rel="next" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="transactions.html">Traitement des transactions</a></span> » <span class="breadcrumb-node">Transactions en deux phases</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="subxacts.html" title="74.3. Sous-transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="transactions.html" title="Chapitre 74. Traitement des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">74.3. Sous-transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 75. Déclaration du catalogue système et contenu initial</td></tr></table></div><div class="sect1" id="TWO-PHASE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">74.4. Transactions en deux phases <a href="#TWO-PHASE" class="id_link">#</a></h2></div></div></div><p>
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
  </p></div></div></body></html>