<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>49.9. Envoi en flux de grosses transactions pour le décodage logique</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logicaldecoding-synchronous.html" title="49.8. Support de la réplication synchrone pour le décodage logique" /><link rel="next" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Envoi en flux de grosses transactions pour le décodage logique</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-synchronous.html" title="49.8. Support de la réplication synchrone pour le décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.8. Support de la réplication synchrone pour le décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.10. Support du Two-phase commit pour le décodage logique</td></tr></table></div><div class="sect1" id="LOGICALDECODING-STREAMING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">49.9. Envoi en flux de grosses transactions pour le décodage logique <a href="#LOGICALDECODING-STREAMING" class="id_link">#</a></h2></div></div></div><p>
   Les fonctions callbacks simples pour le plugin de sortie
   (soit <code class="function">begin_cb</code>, <code class="function">change_cb</code>,
   <code class="function">commit_cb</code> et <code class="function">message_cb</code>) sont
   uniquement appelées quand la transaction se termine avec un COMMIT. Les
   changements sont toujours décodés à partir des journaux de transactions,
   mais sont seulement passés au plugin de sortie à la validation de la
   transaction (et ignorés si la transaction est annulée).
  </p><p>
   Ceci signifie que, bien que le décodage survient de façon incrémental et
   pourrait déborder sur disque pour que l'utilisation de la mémoire reste
   sous contrôle, tous les changements décodés seront transmis au moment de
   la validation de la transaction (ou plus précisément quand le COMMIT sera
   décodé du journal de transaction). Suivant la taille de la transaction et
   la bande passante du réseau, le temps de transfert pourrait augmenter de
   façon significative le délai du rejeu.
  </p><p>
   Pour réduire le délai de rejeu causé par les grosses transactions, un
   plugin de sortie peut fournir des fonctions callback supplémentaires pour
   accepter un flux incrémental de transactions en cours. Il existe plusieurs
   fonctions callback requises pour un flux
   (<code class="function">stream_start_cb</code>,
   <code class="function">stream_stop_cb</code>, <code class="function">stream_abort_cb</code>,
   <code class="function">stream_commit_cb</code> et
   <code class="function">stream_change_cb</code>) et deux fonctions callback
   optionnelles (<code class="function">stream_message_cb</code> et
   <code class="function">stream_truncate_cb</code>).
  </p><p>
   Lors du flux d'une transaction en cours, les changements (et les messages)
   sont envoyés en blocs démarqués par les fonctions
   <code class="function">stream_start_cb</code> et
   <code class="function">stream_stop_cb</code>. Une fois que tous les changements
   décodés ont été transmis, la transaction peut être validée en utilisant la
   fonction callback <code class="function">stream_commit_cb</code>(ou possiblement
   annulée en utilisant la fonction callback
   <code class="function">stream_abort_cb</code>). Si les validations en deux phases
   sont supportées, la transaction peut être préparée en utilisant la
   fonction callback <code class="function">stream_prepare_cb</code>, la commande de
   validation <code class="command">COMMIT PREPARED</code> en utilisant la fonction
   callback <code class="function">commit_prepared_cb</code>, et la commande
   d'annulation en utilisant la fonction callback
   <code class="function">rollback_prepared_cb</code>.
  </p><p>
   Une séquence d'exemple d'appels de callbacks pour un flux sur une transaction
   pourrait ressembler à ceci :

   </p><pre class="programlisting">stream_start_cb(...);   &lt;-- début du premier bloc de changements
  stream_change_cb(...);
  stream_change_cb(...);
  stream_message_cb(...);
  stream_change_cb(...);
  ...
  stream_change_cb(...);
stream_stop_cb(...);    &lt;-- fin du premier bloc de changements

stream_start_cb(...);   &lt;-- début du deuxième bloc de changements
  stream_change_cb(...);
  stream_change_cb(...);
  stream_change_cb(...);
  ...
  stream_message_cb(...);
  stream_change_cb(...);
stream_stop_cb(...);    &lt;-- fin du deuxième bloc de changements


[a. when using normal commit]
stream_commit_cb(...);  &lt;-- validation de la transaction en flux

[b. when using two-phase commit]
stream_prepare_cb(...);   &lt;-- prépare la transaction en flux
commit_prepared_cb(...);  &lt;-- commit de la transaction préparée</pre><p>
  </p><p>
   La séquence réelle d'appels de fonctions callback pourrait être plus
   compliquée bien sûr. Il pourrait y avoir des blocs pour plusieurs
   transactions en flux, certaines des transactions pourraient être annulées,
   etc.
  </p><p>
   De façon similaire au comportement de débordement sur disque, le flux est
   déclenché quand la quantité totale de changements décodés du WAL
   (pour toutes les transactions en cours) dépasse la limite définie par le
   paramètre <code class="varname">logical_decoding_work_mem</code>. À ce moment-là, la
   transaction de haut niveau la plus large (mesuré par la quantité de
   mémoire actuellement utilisée pour les changements décodés) est
   sélectionnée et envoyée en flux. Néanmoins, dans certains cas, nous avons
   encore besoin de déborder sur disque même si le flux est activé parce que
   nous dépassons la limite de mémoire, mais nous n'avons pas encore décodé
   la ligne complète, par exemple seulement le décodage de l'insertion d'un
   TOAST, mais pas celle de la table principale.
  </p><p>
   Même lors de flux de grosses transactions, les changements sont toujours
   appliqués dans l'ordre des validations, préservant les mêmes garanties que
   le mode sans flux.
  </p></div></div></body></html>