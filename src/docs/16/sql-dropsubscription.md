<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP SUBSCRIPTION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropstatistics.html" title="DROP STATISTICS" /><link rel="next" href="sql-droptable.html" title="DROP TABLE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP SUBSCRIPTION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropstatistics.html" title="DROP STATISTICS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptable.html" title="DROP TABLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP STATISTICS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TABLE</td></tr></table></div><div class="refentry" id="SQL-DROPSUBSCRIPTION"><div class="titlepage"></div><a id="id-1.9.3.133.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP SUBSCRIPTION</span></h2><p>DROP SUBSCRIPTION — supprimer une souscription</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP SUBSCRIPTION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.133.5"><h2>Description</h2><p>
   <code class="command">DROP SUBSCRIPTION</code> supprime une souscription de
   l'instance de bases de données.
  </p><p>
   Pour exécuter cette commande, l'utilisateur doit être propriétaire
   de la souscription.
  </p><p>
   <code class="command">DROP SUBSCRIPTION</code> ne peut pas être exécutée dans un bloc
   de transaction si la souscription est associée à un slot de réplication.
   (Vous pouvez utiliser <code class="command">ALTER SUBSCRIPTION</code> pour
   désinitialiser le slot.)
  </p></div><div class="refsect1" id="id-1.9.3.133.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si la souscription n'existe pas. Un message
      d'information est renvoyé dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une souscription à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots-clés n'ont pas d'effet car il n'y a pas de dépendances sur les
      souscriptions.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.133.7"><h2>Notes</h2><p>
   Lors de la suppression d'une souscription associée à un slot de réplication
   sur l'hôte distant (l'état normal), <code class="command">DROP SUBSCRIPTION</code>
   se connectera à l'hôte distant et tentera de supprimer le slot de
   réplication (et tout slot de synchronisation de table restant). Ceci est
   nécessaire pour que les ressources allouées pour la souscription sur
   l'hôte distant soient supprimées. Si cela échoue, soit parce que l'hôte
   distant n'est pas atteignable soit parce que le slot de réplication
   distant ne peut être supprimé ou n'existe pas ou n'a jamais existé, la
   commande <code class="command">DROP SUBSCRIPTION</code> échouera. Pour continuer
   avec cette situation, dissociez la souscription du slot de réplication en
   exécutant la commande <code class="literal">ALTER SUBSCRIPTION ... SET (slot_name =
   NONE)</code>. Après cela, <code class="command">DROP SUBSCRIPTION</code> ne
   tentera pas de supprimer le propre slot de réplication de l'abonné. Il
   pourrait toujours se connecter au publieur pour supprimer les slots de
   synchronisation des tables créées en interne si certaines synchronisations
   des tables sont laissées non terminées ; si le publieur est
   inatteignable, ces slots (et le slot principal s'il existe toujours) doivent
   être supprimés manuellement. Sinon, ils continueront de réserver des WAL
   pour éventuellement remplir le disque. Voir aussi
   <a class="xref" href="logical-replication-subscription.html#LOGICAL-REPLICATION-SUBSCRIPTION-SLOT" title="31.2.1. Gestion des slots de réplication">Section 31.2.1</a>.
  </p><p>
   Si une souscription est associée avec un slot de réplication, <code class="command">DROP
   SUBSCRIPTION</code> ne peut pas être exécutée à l'intérieur d'un bloc de
   transaction.
  </p></div><div class="refsect1" id="id-1.9.3.133.8"><h2>Exemples</h2><p>
   Supprimer une souscription :
   </p><pre class="programlisting">
DROP SUBSCRIPTION mysub;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.133.9"><h2>Compatibilité</h2><p>
   <code class="command">DROP SUBSCRIPTION</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.133.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>, <a class="xref" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="refentrytitle">ALTER SUBSCRIPTION</span></a></span></div></div></div></body></html>