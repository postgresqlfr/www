<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>LISTEN</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-insert.html" title="INSERT" /><link rel="next" href="sql-load.html" title="LOAD" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">LISTEN</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-insert.html" title="INSERT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-load.html" title="LOAD">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">INSERT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> LOAD</td></tr></table></div><div class="refentry" id="SQL-LISTEN"><div class="titlepage"></div><a id="id-1.9.3.153.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">LISTEN</span></h2><p>LISTEN — Attendre une notification</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">LISTEN <em class="replaceable"><code>canal</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.153.5"><h2>Description</h2><p>
   <code class="command">LISTEN</code> enregistre la session courante comme listener du
   canal de notification <em class="replaceable"><code>canal</code></em>.
   Si la session courante est déjà enregistrée comme listener de ce canal de
   notification, il ne se passe rien de plus.
  </p><p>
   À chaque appel de la commande <code class="command">NOTIFY <em class="replaceable"><code>canal</code></em></code>, que ce soit par cette
   session ou par une autre connectée à la même base de données, toutes les
   sessions attendant sur ce canal en sont avisées et chacune en avise en
   retour son client. Voir <code class="command">NOTIFY</code> pour plus d'informations.
  </p><p>
   La commande <code class="command">UNLISTEN</code> permet d'annuler l'enregistrement
   d'une session comme listener d'un canal de notification. Les
   enregistrements d'écoute d'une session sont automatiquement effacés lorsque
   la session se termine.
  </p><p>
   La méthode utilisé par un client pour détecter les événements de
   notification dépend de l'interface de programmation
   <span class="productname">PostgreSQL</span> qu'il utilise. Avec la bibliothèque
   <span class="application">libpq</span>, l'application exécute
   <code class="command">LISTEN</code> comme une commande SQL ordinaire, puis appelle
   périodiquement la fonction <code class="function">PQnotifies</code> pour savoir si
   un événement de notification est reçu. Les autres interfaces, telle
   <span class="application">libpgtcl</span>, fournissent des méthodes de plus haut
   niveau pour gérer les événements de notification ; en fait, avec
   <span class="application">libpgtcl</span>, le développeur de l'application n'a
   même pas à lancer <code class="command">LISTEN</code> ou <code class="command">UNLISTEN</code>
   directement. Tous les détails se trouvent dans la documentation de
   l'interface utilisée.
  </p></div><div class="refsect1" id="id-1.9.3.153.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>canal</code></em></span></dt><dd><p>
      Le nom d'un canal de notification (tout identifiant).
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.153.7"><h2>Notes</h2><p>
   <code class="command">LISTEN</code> prend effet à la validation de la transaction. Si
   <code class="command">LISTEN</code> ou <code class="command">UNLISTEN</code> est exécuté dans
   une transaction qui sera ensuite annulée, l'ensemble des canaux de
   notification écoutés sera inchangé.
  </p><p>
   Une transaction qui a exécuté <code class="command">LISTEN</code> ne peut pas être
   préparée pour la validation en deux phases.
  </p><p>
   Il existe une fenêtre de vulnérabilité lors de la mise en place d'une
   session d'écoute : si des transactions validant en concurrence
   envoient des notifications, quels sont celles que la nouvelle session
   en écoute va recevoir ?
   La réponse est que la session recevra tous les événements validés après un
   instant lors de l'étape de validation de la transaction. Mais c'est
   légèrement plus tard que n'importe quel état de base de données qu'aurait pu
   observer une transaction avec des requêtes. Cela conduit à la règle suivante
   pour l'utilisation de <code class="command">LISTEN</code> : exécutez d'abord
   (et validez !) cette commande, puis dans une nouvelle transaction, inspectez
   l'état de la base de données selon les besoins de la logique de
   l'application. Ensuite, utilisez les notifications pour connaître les
   modifications ultérieures de l'état de la base de données. Les premières
   notifications reçues peuvent faire référence à des mises à jour déjà
   constatées lors de l'inspection initiale de la base de données, mais cela est
   généralement sans conséquence.
  </p><p>
   <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a> contient une discussion plus étendue sur
   l'utilisation de <code class="command">LISTEN</code> et <code class="command">NOTIFY</code>.
  </p></div><div class="refsect1" id="id-1.9.3.153.8"><h2>Exemples</h2><p>
   Configurer et exécuter une séquence listen/notify à partir de
   <span class="application">psql</span> :

   </p><pre class="programlisting">LISTEN virtual;
NOTIFY virtual;
Notification asynchrone "virtual" reçue en provenance du processus serveur de PID 8448.
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.153.9"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">LISTEN</code> dans le standard
   SQL.
  </p></div><div class="refsect1" id="id-1.9.3.153.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a>, <a class="xref" href="sql-unlisten.html" title="UNLISTEN"><span class="refentrytitle">UNLISTEN</span></a></span></div></div></div></body></html>