<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>49.10. Support du Two-phase commit pour le décodage logique</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique" /><link rel="next" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Support du Two-phase commit pour le décodage logique</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.9. Envoi en flux de grosses transactions pour le décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 50. Tracer la progression de la réplication</td></tr></table></div><div class="sect1" id="LOGICALDECODING-TWO-PHASE-COMMITS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">49.10. Support du Two-phase commit pour le décodage logique <a href="#LOGICALDECODING-TWO-PHASE-COMMITS" class="id_link">#</a></h2></div></div></div><p>
   Avec les fonctions callbacks simples pour le plugin de sortie
   (donc <code class="function">begin_cb</code>, <code class="function">change_cb</code>,
   <code class="function">commit_cb</code> et <code class="function">message_cb</code>), les
   commandes du two-phase commit comme <code class="command">PREPARE
   TRANSACTION</code>, <code class="command">COMMIT PREPARED</code> et
   <code class="command">ROLLBACK PREPARED</code> ne sont pas décodées. Alors que
   <code class="command">PREPARE TRANSACTION</code> est ignoré, <code class="command">COMMIT
   PREPARED</code> est décodé comme un <code class="command">COMMIT</code> et
   <code class="command">ROLLBACK PREPARED</code> est décodé comme un
   <code class="command">ROLLBACK</code>.
  </p><p>
   Pour accepter le flux des commandes de la validation en deux phases, un
   plugin de sortie doit fournir des fonctions callbacks supplémentaires. Il
   existe plusieurs fonctions callbacks requises pour le two-phase commit
   (<code class="function">begin_prepare_cb</code>, <code class="function">prepare_cb</code>,
   <code class="function">commit_prepared_cb</code>,
   <code class="function">rollback_prepared_cb</code> et
   <code class="function">stream_prepare_cb</code>) et une fonction callback
   facultative(<code class="function">filter_prepare_cb</code>).
  </p><p>
   Si les fonctions callbacks du plugin de sortie sont fournies pour le
   décodage des commandes de validation en deux phases, alors, sur un
   <code class="command">PREPARE TRANSACTION</code>, les changements de cette
   transaction sont décodés, passés au plugin de sortie, et la fonction
   callback <code class="function">prepare_cb</code> est appelée. Ceci change de la
   configuration basique de décodage où les changements sont seulement passés
   au plugin de sortie quand une transaction est validée. Le début d'une
   transaction préparée est indiqué par la fonction callback
   <code class="function">begin_prepare_cb</code>.
  </p><p>
   Quand une transaction préparée est annulée en utilisant <code class="command">ROLLBACK
   PREPARED</code>, alors la fonction callback
   <code class="function">rollback_prepared_cb</code> est appelée, et quand la
   transaction préparée est validée en utilisant <code class="command">COMMIT
   PREPARED</code>, alors la fonction callback
   <code class="function">commit_prepared_cb</code> est appelée.
  </p><p>
   En option, le plugin de sortie peut définir des règles de filtres via
   <code class="function">filter_prepare_cb</code> pour décoder uniquement les
   transactions en deux phases. Ceci peut se faire avec la correspondance de
   motif sur <em class="parameter"><code>gid</code></em> ou via des recherches en utilisant
   <em class="parameter"><code>xid</code></em>.
  </p><p>
   Les utilisateurs qui veulent décoder les transactions préparées doivent
   faire attention aux points mentionnés ci-dessous :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Si la transaction préparée a verrouillé des tables systèmes en mode
      exclusif, alors le décodage de la préparation peut bloquer jusqu'à la
      validation de la transaction principale.
     </p></li><li class="listitem"><p>
      La solution de réplication logique qui construit une validation en deux
      phases distribuée en utilisant cette fonctionnalité peut provoquer un
      deadlock si la transaction préparée a verrouillé en exclusif des tables
      systèmes. Pour éviter ceci, les utilisateurs doivent éviter d'avoir des
      verrous sur des tables systèmes (comme une commande
      <code class="command">LOCK</code> explicite) dans de telles transactions.
      Voir <a class="xref" href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS" title="49.8.2. Mises en garde">Section 49.8.2</a> pour les
      détails.
     </p></li></ul></div><p>
  </p></div></div></body></html>