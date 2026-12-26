<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>74.1. Transactions et identifiants</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="transactions.html" title="Chapitre 74. Traitement des transactions" /><link rel="next" href="xact-locking.html" title="74.2. Transactions et verrouillages" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="transactions.html">Traitement des transactions</a></span> » <span class="breadcrumb-node">Transactions et identifiants</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="transactions.html" title="Chapitre 74. Traitement des transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="transactions.html" title="Chapitre 74. Traitement des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xact-locking.html" title="74.2. Transactions et verrouillages">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 74. Traitement des transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 74.2. Transactions et verrouillages</td></tr></table></div><div class="sect1" id="TRANSACTION-ID"><div class="titlepage"><div><div><h2 class="title" style="clear: both">74.1. Transactions et identifiants <a href="#TRANSACTION-ID" class="id_link">#</a></h2></div></div></div><p>
   Les transactions peuvent être créées explicitement en utilisant
   <code class="command">BEGIN</code> ou <code class="command">START TRANSACTION</code>
   et elles sont terminées en utilisant
   <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code>. Les requêtes SQL
   en dehors de transactions explicites utilisent automatiquement des
   transactions à une requête.
  </p><p>
   Chaque transaction est identifiée par un
   <code class="literal">VirtualTransactionId</code> unique (aussi appelé
   <code class="literal">virtualXID</code> ou <code class="literal">vxid</code>), qui est compris
   d'un identifiant du processus serveur (ou <code class="literal">backendID</code>) et
   d'un nombre local à chaque backend affecté séquentiellement, connu sous
   le nom de <code class="literal">localXID</code>. Par exemple, l'identifiant de transaction
   virtuelle <code class="literal">4/12532</code> a le <code class="literal">backendID</code>
   <code class="literal">4</code> et un <code class="literal">localXID</code>
   <code class="literal">12532</code>.
  </p><p>
   Les <code class="literal">TransactionId</code> non virtuels (ou <code class="type">xid</code>),
   par exemple <code class="literal">278394</code>, sont affectés séquentiellement aux
   transactions à partir d'un compteur global utilisé par toutes les bases
   de données de l'instance <span class="productname">PostgreSQL</span>. Cette
   affectation survient quand une transaction écrit pour la première fois dans
   la base de données. Cela signifie que les xids avec une numérotation basse
   ont commencé à écrire avant les xids ayant une numérotation haute. Notez
   que l'ordre dans lequel les transactions réalisent leur première écriture
   en base peut être différent de l'ordre dans lequel les transactions ont
   démarré, tout particulièrement si la transaction a commencé avec des requêtes
   qui n'ont fait que des lectures dans la base.
  </p><p>
   Le type interne d'un identifiant de transaction, <code class="type">xid</code>, est
   sur 32 bits et boucle après 4 milliards de transactions. Un epoch sur 32 bit
   est incrémenté à chaque boucle. Il existe aussi un type <code class="type">xid8</code>
   sur 64 bits qui inclut cet epoch et, de ce fait, ne boucle pas pendant toute
   la vie d'une installation ; il peut être converti en xid. Les fonctions
   de <a class="xref" href="functions-info.html#FUNCTIONS-PG-SNAPSHOT" title="Tableau 9.80. Fonctions d'identifiants de transaction et d'informations sur les images de base">Tableau 9.80</a> renvoient des valeurs de type
   <code class="type">xid8</code>. Les xid sont utilisés comme base du mécanisme de concurrence
   <a class="link" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">MVCC</a> de <span class="productname">PostgreSQL</span> ainsi
   que pour la réplication en flux.
  </p><p>
   Quand une transaction de niveau haut avec un xid (non virtuel) se valide,
   elle est marquée comme validée dans le sous-répertoire
   <code class="filename">pg_xact</code>. Des informations supplémentaires sont
   enregistrées dans le répertoire <code class="filename">pg_commit_ts</code> si <a class="xref" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP">track_commit_timestamp</a> est activé.
  </p><p>
   En plus des <code class="literal">vxid</code> et <code class="type">xid</code>, les transactions
   préparées se voient affectées des identifiants globaux, <span class="foreignphrase"><em class="foreignphrase">Global
   Transaction Identifiers</em></span> (<acronym class="acronym">GID</acronym>). Les GID sont
   des chaînes comprenant jusqu'à 200 octets. La correspondance GID vers xid est
   montrée dans <a class="link" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p></div></div></body></html>