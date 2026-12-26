<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>UNLISTEN</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-truncate.html" title="TRUNCATE" /><link rel="next" href="sql-update.html" title="UPDATE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">UNLISTEN</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-truncate.html" title="TRUNCATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-update.html" title="UPDATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">TRUNCATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> UPDATE</td></tr></table></div><div class="refentry" id="SQL-UNLISTEN"><div class="titlepage"></div><a id="id-1.9.3.182.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">UNLISTEN</span></h2><p>UNLISTEN — arrête l'écoute d'une notification</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">UNLISTEN { <em class="replaceable"><code>canal</code></em> | * }
  </pre></div><div class="refsect1" id="id-1.9.3.182.5"><h2>Description</h2><p>
   <code class="command">UNLISTEN</code> est utilisé pour supprimer un abonnement
   aux événements <code class="command">NOTIFY</code>. <code class="command">UNLISTEN</code>
   annule tout abonnement pour la session <span class="productname">PostgreSQL</span>
   en cours sur le canal de notification nommé <em class="replaceable"><code>canal</code></em>.
   Le caractère générique <code class="literal">*</code> annule tous les abonnements de la session en cours.
  </p><p>
   <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a> contient une
   discussion plus complète de l'utilisation de <code class="command">LISTEN</code> et
   de <code class="command">NOTIFY</code>.
  </p></div><div class="refsect1" id="id-1.9.3.182.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>canal</code></em></span></dt><dd><p>
      Le nom d'un canal de notification (un identificateur quelconque).
     </p></dd><dt><span class="term"><code class="literal">*</code></span></dt><dd><p>
      Tous les abonnements de cette session sont annulés.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.182.7"><h2>Notes</h2><p>
   Il est possible de se désabonner de quelque chose pour lequel il n'y a pas
   d'abonnement ; aucun message d'avertissement ou d'erreur n'est alors retourné.
  </p><p>
   À la fin de chaque session, <code class="command">UNLISTEN *</code> est exécuté
   automatiquement.
  </p><p>
   Une transaction qui a exécuté <code class="command">UNLISTEN</code> ne peut pas être
   préparée pour une validation en deux phases.
  </p></div><div class="refsect1" id="id-1.9.3.182.8"><h2>Exemples</h2><p>
   Pour s'abonner :

   </p><pre class="programlisting">LISTEN virtual;
NOTIFY virtual;
Asynchronous notification "virtual" received from server process with PID 8448.
   </pre><p>
  </p><p>
   Une fois que <code class="command">UNLISTEN</code> a été exécuté, les messages
   <code class="command">NOTIFY</code> suivants sont ignorés :

   </p><pre class="programlisting">UNLISTEN virtual;
NOTIFY virtual;
-- aucun événement NOTIFY n'est reçu
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.182.9"><h2>Compatibilité</h2><p>
   Il n'y a pas de commande <code class="command">UNLISTEN</code> dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.182.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-listen.html" title="LISTEN"><span class="refentrytitle">LISTEN</span></a>, <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a></span></div></div></div></body></html>