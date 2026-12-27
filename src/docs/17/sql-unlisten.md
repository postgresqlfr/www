---
title: "UNLISTEN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">UNLISTEN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-unlisten.html">18</a> / <strong>17</strong> / <a href="../16/sql-unlisten.html">16</a> / <a href="../15/sql-unlisten.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-truncate.html" title="TRUNCATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-update.html" title="UPDATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">TRUNCATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> UPDATE</td></tr></table></div><a id="SQL-UNLISTEN"></a><div class="titlepage"></div><a id="id-1.9.3.182.1" class="indexterm"></a></div>

## <span class="refentrytitle">UNLISTEN</span>

<div class="pgContent"><p>UNLISTEN — arrête l'écoute d'une notification</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">UNLISTEN { <em class="replaceable"><code>canal</code></em> | * }
  </pre></div>

## Description { id="id-1.9.3.182.5" }

<div class="pgContent"><p>
   <code class="command">UNLISTEN</code> est utilisé pour supprimer un abonnement
   aux événements <code class="command">NOTIFY</code>. <code class="command">UNLISTEN</code>
   annule tout abonnement pour la session <span class="productname">PostgreSQL</span>
   en cours sur le canal de notification nommé <em class="replaceable"><code>canal</code></em>.
   Le caractère générique <code class="literal">*</code> annule tous les abonnements de la session en cours.
  </p><p>
   <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a> contient une
   discussion plus complète de l'utilisation de <code class="command">LISTEN</code> et
   de <code class="command">NOTIFY</code>.
  </p></div>

## Paramètres { id="id-1.9.3.182.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>canal</code></em></span></dt><dd><p>
      Le nom d'un canal de notification (un identificateur quelconque).
     </p></dd><dt><span class="term"><code class="literal">*</code></span></dt><dd><p>
      Tous les abonnements de cette session sont annulés.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.182.7" }

<div class="pgContent"><p>
   Il est possible de se désabonner de quelque chose pour lequel il n'y a pas
   d'abonnement ; aucun message d'avertissement ou d'erreur n'est alors retourné.
  </p><p>
   À la fin de chaque session, <code class="command">UNLISTEN *</code> est exécuté
   automatiquement.
  </p><p>
   Une transaction qui a exécuté <code class="command">UNLISTEN</code> ne peut pas être
   préparée pour une validation en deux phases.
  </p></div>

## Exemples { id="id-1.9.3.182.8" }

<div class="pgContent"><p>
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
  </p></div>

## Compatibilité { id="id-1.9.3.182.9" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">UNLISTEN</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.182.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-listen.html" title="LISTEN"><span class="refentrytitle">LISTEN</span></a>, <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a></span></div>
