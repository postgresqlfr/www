---
title: "55.9. Formats des messages de la réplication logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Formats des messages de la réplication logique</span><div class="supported-versions">Supported Versions: <a href="../18/protocol-logicalrep-message-formats.html">18</a> / <a href="../17/protocol-logicalrep-message-formats.html">17</a> / <strong>16</strong> / <a href="../15/protocol-logicalrep-message-formats.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="protocol-error-fields.html" title="55.8. Champs des messages d&#x27;erreur et de notification"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 55.8. Champs des messages d&#x27;erreur et de notification</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/protocol-logicalrep-message-formats.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-changes.html" title="55.10. Résumé des changements depuis le protocole 2.0">55.10. Résumé des changements depuis le protocole 2.0 <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 55\.9\. Formats des messages de la réplication logique { id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS" }

<div class="pgContent"><p>
   Cette section décrit le format détaillé de chaque message de réplication
   logique. Ces messages sont renvoyés soit par l'interface SQL du slot de
   réplication soit par un walsender. Dans ce dernier cas, ils sont encapsulés à
   l'intérieur de messages WAL du protocole de réplication, comme décrit dans
   <a class="xref" href="protocol-replication.html" title="55.4. Protocole de réplication en flux">Section 55.4</a>, et obéissent généralement au même
   flux de message que la réplication physique.
  </p><div class="variablelist"><dl class="variablelist"><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-BEGIN"><span class="term">Begin</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-BEGIN" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('B')</span></dt><dd><p>
         Identifie le message comme un message begin.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la validation de la transaction. La valeur est un nombre
         de microsecondes depuis l'epoch PostgreSQL (1er janvier 2000).
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         Xid de la transaction.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-MESSAGE"><span class="term">Message</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-MESSAGE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('M')</span></dt><dd><p>
         Identifie le message comme un message de décodage logique.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         Xid de la transaction (seulement présent pour les transactions en
         flux). Ce champ est disponible depuis la version 2 du protocole.
        </p></dd><dt><span class="term">Int8</span></dt><dd><p>
         Drapeaux ; soit 0 pour aucun drapeau, ou 1 si le message de
         décodage logique est transactionnel.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN du message de décodage logique.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Le préfixe du message de décodage logique.
        </p></dd><dt><span class="term">Int32</span></dt><dd><p>
         Longueur du contenu.
        </p></dd><dt><span class="term">Byte<em class="replaceable"><code>n</code></em></span></dt><dd><p>
         Le contenu du message de décodage logique.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-COMMIT"><span class="term">Commit</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-COMMIT" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('C')</span></dt><dd><p>
         Identifie le message comme un message de Commit.
        </p></dd><dt><span class="term">Int8(0)</span></dt><dd><p>
         Drapeaux ; actuellement inutilisé.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN du commit.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de fin de la transaction.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la validation de la transaction. La valeur est en nombre
         de microsecondes depuis l'epoch PostgreSQL (1er janvier 2000).
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-ORIGIN"><span class="term">Origin</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-ORIGIN" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('O')</span></dt><dd><p>
         Identifie le message comme un message Origin.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de la validation sur le serveur d'origine.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Nom de l'origine.
        </p></dd></dl></div><p>
      Notez qu'il peut y avoir plusieurs messages Origin dans une même
      transaction.
     </p></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-RELATION"><span class="term">Relation</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-RELATION" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('R')</span></dt><dd><p>
         Identifie le message comme un message Relation.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction (seulement présent pour les transactions en
         flux). Ce champ est disponible à partir de la version 2 du protocole.
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID de la relation.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Schéma (chaîne vide pour <code class="literal">pg_catalog</code>).
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Nom de la relation.
        </p></dd><dt><span class="term">Int8</span></dt><dd><p>
         Configuration de l'identité de réplication pour la relation (identique
         à <code class="structfield">relreplident</code> dans
         <code class="structname">pg_class</code>).
        </p></dd><dt><span class="term">Int16</span></dt><dd><p>
         Nombre de colonnes.
        </p></dd></dl></div><p>
      Ensuite, la partie suivante du message apparaît pour chaque colonne inclus
      dans la publication, à l'exception des colonnes générées :
     </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Int8</span></dt><dd><p>
         Drapeaux pour la colonne. Actuellement, peut valoir soit 0 pour aucun
         drapeau ou 1 pour marquer la colonne comme faisant partie de la clé.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Nom de la colonne.
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID du type de données de la colonne.
        </p></dd><dt><span class="term">Int32</span></dt><dd><p>
         Modifieur de type de la colonne (<code class="structfield">atttypmod</code>).
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-TYPE"><span class="term">Type</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-TYPE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('Y')</span></dt><dd><p>
         Identifie le message comme un message Type.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction (seulement présent pour les transactions en flux).
         Ce champ est disponible depuis la version 2 du protocole.
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID du type de données.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Schéma (chaîne vide pour <code class="literal">pg_catalog</code>).
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Nom du type de données.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-INSERT"><span class="term">Insert</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-INSERT" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('I')</span></dt><dd><p>
         Identifie le message comme un message Insert.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction (seulement présent pour les transactions en flux).
         Ce champ est disponible depuis la version 2 du protocole.
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID de la relation correspondant à l'identifiant du message Relation
         message.
        </p></dd><dt><span class="term">Byte1('N')</span></dt><dd><p>
         Identifie le message TupleData suivant comme une nouvelle ligne.
        </p></dd><dt><span class="term">TupleData</span></dt><dd><p>
         Message TupleData représentant le contenu de la nouvelle ligne.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-UPDATE"><span class="term">Update</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-UPDATE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('U')</span></dt><dd><p>
         Identifie le message comme un message Update.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction (seulement présent pour les transactions en flux).
         Ce champ est disponible depuis la version 2 du protocole.
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID de la relation correspondant à l'identifiant du message Relation
         message.
        </p></dd><dt><span class="term">Byte1('K')</span></dt><dd><p>
         Identifie les sous-messages TupleData suivants comme une clé. Ce champ
         est optionnel et est présent uniquement si la mise à jour a modifié des
         données dans une des colonnes qui font partie de l'index REPLICA
         IDENTITY.
        </p></dd><dt><span class="term">Byte1('O')</span></dt><dd><p>
         Identifie les sous-messages TupleData suivants comme une ancienne
         ligne. Ce champ est optionnel et est présent uniquement si la table
         ciblée par la mise à jour a REPLICA IDENTITY configuré à FULL.
        </p></dd><dt><span class="term">TupleData</span></dt><dd><p>
         Message TupleData représentant le contenu de l'ancienne ligne ou la clé
         primaire. Seulement présent si la partie 'O' ou 'K' précédente est
         présente.
        </p></dd><dt><span class="term">Byte1('N')</span></dt><dd><p>
         Identifie le message TupleData suivant comme la nouvelle ligne.
        </p></dd><dt><span class="term">TupleData</span></dt><dd><p>
         Message TupleData représentant le contenu de la nouvelle ligne.
        </p></dd></dl></div><p>
      Le message Update peut contenir soit une partie d'un message 'K' soit
      une partie d'un message 'O', mais jamais les deux.
     </p></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-DELETE"><span class="term">Delete</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-DELETE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('D')</span></dt><dd><p>
         Identifie le message comme un message Delete.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction (seulement présent pour les transactions en flux).
         Ce champ est disponible depuis la version 2 du protocole.
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID de la relation correspondant ç l'identifiant du message Relation
         message.
        </p></dd><dt><span class="term">Byte1('K')</span></dt><dd><p>
         Identifie le sous-message TupleData suivant comme une clé. Ce champ
         est présent si la table ciblée par la suppression utilise un index
         comme REPLICA IDENTITY.
        </p></dd><dt><span class="term">Byte1('O')</span></dt><dd><p>
         Identifie le message TupleData suivant comme une ancienne ligne. Ce
         champ est présent si la table ciblée par la suppression a le
         REPLICA IDENTITY configuré à FULL.
        </p></dd><dt><span class="term">TupleData</span></dt><dd><p>
         Message TupleData représentant le contenu de l'ancienne ligne ou clé
         primaire, suivant le champ précédent.
        </p></dd></dl></div><p>
      Le message Delete pourrait contenir soit une partie d'un message 'K' soit
      une partie d'un message 'O', mais jamais les deux.
     </p></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-TRUNCATE"><span class="term">Truncate</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-TRUNCATE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('T')</span></dt><dd><p>
         Identifie le message comme un message Truncate.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction (seulement présent pour les transactions en flux).
         Ce champ est disponible depuis la version 2 du protocole.
        </p></dd><dt><span class="term">Int32</span></dt><dd><p>
         Nombre de relations.
        </p></dd><dt><span class="term">Int8</span></dt><dd><p>
         Options pour <code class="command">TRUNCATE</code> :
         1 pour <code class="literal">CASCADE</code>, 2 pour <code class="literal">RESTART
         IDENTITY</code>
        </p></dd><dt><span class="term">Int32 (Oid)</span></dt><dd><p>
         OID de la relation correspondant à l'identifiant du message Relation.
         Ce champ est répété pour chaque relation.
        </p></dd></dl></div></dd></dl></div><p>
   Les messages suivants (Stream Start, Stream Stop, Stream Commit et
   Stream Abort) sont disponibles depuis la version 2 du protocole.
  </p><div class="variablelist"><dl class="variablelist"><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-START"><span class="term">Stream Start</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-START" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('S')</span></dt><dd><p>
         Identifie le message comme un message de début de flux.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         Xid de la transaction.
        </p></dd><dt><span class="term">Int8</span></dt><dd><p>
         Une valeur de 1 indique qu'il s'agit du premier segment pour cet XID,
         et une valeur de 0 pour tout autre segment de flux.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-STOP"><span class="term">Stream Stop</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-STOP" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('E')</span></dt><dd><p>
         Identifie le message comme un message d'arrêt de flux.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-COMMIT"><span class="term">Stream Commit</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-COMMIT" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('c')</span></dt><dd><p>
         Identifie le message comme un message de validation du flux.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">Int8(0)</span></dt><dd><p>
         Drapeaux ; actuellement inutilisé.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de la validation.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la validation de la transaction. La valeur est un nombre
         de microsecondes depuis l'epoch PostgreSQL (1er janvier 2000).
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-ABORT"><span class="term">Stream Abort</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-ABORT" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('A')</span></dt><dd><p>
         Identifie le message comme un message d'annulation de flux.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la sous-transaction (identique à l'XID de la transaction pour
         les transactions haut niveau).
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         LSN de l'annulation, présent uniquement quand l'envoi en flux est
         parallélisé. Ce champ est disponible à partir de la version 4
         du protocole.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de l'annulation de la transaction, présent uniquement quand
         l'envoi en flux est parallélisé. La valeur est en nombre
         de microsecondes depuis l'epoch PostgreSQL (2000-01-01). Ce champ est
         disponible depuis la version 4 du protocole.
        </p></dd></dl></div></dd></dl></div><p>
   Les messages suivants (Begin Prepare, Prepare, Commit Prepared, Rollback
   Prepared, Stream Prepare) sont disponibles depuis la version 3 du
   protocole.
  </p><div class="variablelist"><dl class="variablelist"><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-BEGIN-PREPARE"><span class="term">Begin Prepare</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-BEGIN-PREPARE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('b')</span></dt><dd><p>
         Identifie le message comme le début d'une transaction préparée.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de la préparation de la transaction.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction préparée.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la phase de préparation de la transaction. La valeur est
         en nombre de microsecondes depuis l'epoch PostgreSQL (1er janvier
         2000).
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Le GID défini par l'utilisateur pour la transaction préparée.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-PREPARE"><span class="term">Prepare</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-PREPARE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('P')</span></dt><dd><p>
         Identifie le message comme un message de transaction préparée.
        </p></dd><dt><span class="term">Int8(0)</span></dt><dd><p>
         Drapeaux ; actuellement inutilisé.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de la préparation.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction préparée.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la phase de préparation de la transaction. La valeur est
         en nombre de microsecondes depuis l'epoch PostgreSQL (1er janvier 2000).
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Le GID défini par l'utilisateur pour la transaction préparée.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-COMMIT-PREPARED"><span class="term">Commit Prepared</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-COMMIT-PREPARED" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('K')</span></dt><dd><p>
         Identifie le message comme le message de validation d'une transaction
         préparée.
        </p></dd><dt><span class="term">Int8(0)</span></dt><dd><p>
         Drapeaux ; actuellement inutilisé.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de la validation de la transaction préparée.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la validation de la transaction préparée.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la validation de la transaction. La valeur est en
         nombre de microsecondes depuis l'epoch PostgreSQL (1er janvier 2000).
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Le GID défini par l'utilisateur pour la transaction préparée.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-ROLLBACK-PREPARED"><span class="term">Rollback Prepared</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-ROLLBACK-PREPARED" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('r')</span></dt><dd><p>
         Identifie le message comme le message d'annulation d'une transaction
         préparée.
        </p></dd><dt><span class="term">Int8(0)</span></dt><dd><p>
         Drapeaux ; actuellement inutilisé.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction préparée.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction préparée annulée.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la phase de préparation de la transaction. La valeur est
         en nombre de microsecondes depuis l'epoch PostgreSQL (1er janvier
         2000).
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la phase d'annulation de la transaction. La valeur est
         en nombre de microsecondes depuis l'epoch PostgreSQL (1er janvier
         2000).
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Le GID défini par l'utilisateur pour la transaction préparée.
        </p></dd></dl></div></dd><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-PREPARE"><span class="term">Stream Prepare</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-STREAM-PREPARE" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('p')</span></dt><dd><p>
         Identifie le message comme un message de préparation en flux 2PC.
        </p></dd><dt><span class="term">Int8(0)</span></dt><dd><p>
         Drapeaux ; actuellement inutilisé.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN de la phase de préparation.
        </p></dd><dt><span class="term">Int64 (XLogRecPtr)</span></dt><dd><p>
         Le LSN final de la transaction préparée.
        </p></dd><dt><span class="term">Int64 (TimestampTz)</span></dt><dd><p>
         Horodatage de la phase de préparation de la transaction. La valeur est
         en nombre de microsecondes depuis l'epoch PostgreSQL (1er janvier
         2000).
        </p></dd><dt><span class="term">Int32 (TransactionId)</span></dt><dd><p>
         XID de la transaction.
        </p></dd><dt><span class="term">String</span></dt><dd><p>
         Le GID défini par l'utilisateur pour la transaction préparée.
        </p></dd></dl></div></dd></dl></div><p>
   Les parties de message suivants sont partagées par les messages ci-dessus.
  </p><div class="variablelist"><dl class="variablelist"><dt id="PROTOCOL-LOGICALREP-MESSAGE-FORMATS-TUPLEDATA"><span class="term">TupleData</span> <a href="#PROTOCOL-LOGICALREP-MESSAGE-FORMATS-TUPLEDATA" class="id_link">#</a></dt><dd><div class="variablelist"><dl class="variablelist"><dt><span class="term">Int16</span></dt><dd><p>
         Nombre de colonnes.
        </p></dd></dl></div><p>
      Ensuite, un des sous-messages suivants apparaît pour chaque colonne, à
      l'exception des colonnes générées) :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('n')</span></dt><dd><p>
          Identifie la donnée comme une valeur NULL.
         </p></dd></dl></div><p>
      ou
      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('u')</span></dt><dd><p>
          Identifie la valeur TOAST non modifiée (la valeur réelle n'est pas
          envoyée).
         </p></dd></dl></div><p>
      ou
      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('t')</span></dt><dd><p>
          Identifie la donnée comme une valeur formatée en texte.
         </p></dd></dl></div><p>
      ou
      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Byte1('b')</span></dt><dd><p>
          Identifie la donnée comme une valeur formatée en binaire.
         </p></dd><dt><span class="term">Int32</span></dt><dd><p>
          Longueur de la valeur de la colonne.
         </p></dd><dt><span class="term">Byte<em class="replaceable"><code>n</code></em></span></dt><dd><p>
          La valeur de la colonne, en format soit binaire soit texte. (Comme
          spécifié dans l'octet de format précédent.)
          <em class="replaceable"><code>n</code></em> est la longueur ci-dessus.
         </p></dd></dl></div><p>
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="protocol-error-fields.html" title="55.8. Champs des messages d&#x27;erreur et de notification"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 55.8. Champs des messages d&#x27;erreur et de notification</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/protocol-logicalrep-message-formats.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-changes.html" title="55.10. Résumé des changements depuis le protocole 2.0">55.10. Résumé des changements depuis le protocole 2.0 <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/protocol-logicalrep-message-formats.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/protocol.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
