<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 27. Haute disponibilité, répartition de charge et réplication</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)" /><link rel="next" href="different-replication-solutions.html" title="27.1. Comparaison de différentes solutions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Haute disponibilité, répartition de charge et réplication</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="continuous-archiving.html" title="26.3. Archivage continu et récupération d'un instantané (PITR)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="different-replication-solutions.html" title="27.1. Comparaison de différentes solutions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">26.3. Archivage continu et récupération d'un instantané (PITR) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 27.1. Comparaison de différentes solutions</td></tr></table></div><div class="chapter" id="HIGH-AVAILABILITY"><div class="titlepage"><div><div><h2 class="title">Chapitre 27. Haute disponibilité, répartition de charge et réplication</h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="different-replication-solutions.html">27.1. Comparaison de différentes solutions</a></span></dt><dt><span class="sect1"><a href="warm-standby.html">27.2. Serveurs secondaires par transfert de journaux</a></span></dt><dd><dl><dt><span class="sect2"><a href="warm-standby.html#STANDBY-PLANNING">27.2.1. Préparatifs</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#STANDBY-SERVER-OPERATION">27.2.2. Fonctionnement du serveur secondaire</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#PREPARING-PRIMARY-FOR-STANDBY">27.2.3. Préparer le primaire pour les serveurs secondaires</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#STANDBY-SERVER-SETUP">27.2.4. Paramétrer un serveur secondaire</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#STREAMING-REPLICATION">27.2.5. Réplication en flux</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#STREAMING-REPLICATION-SLOTS">27.2.6. Slots de réplication</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#CASCADING-REPLICATION">27.2.7. Réplication en cascade</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#SYNCHRONOUS-REPLICATION">27.2.8. Réplication synchrone</a></span></dt><dt><span class="sect2"><a href="warm-standby.html#CONTINUOUS-ARCHIVING-IN-STANDBY">27.2.9. Archivage continu côté secondaire</a></span></dt></dl></dd><dt><span class="sect1"><a href="warm-standby-failover.html">27.3. Bascule (<span class="foreignphrase"><em class="foreignphrase">Failover</em></span>)</a></span></dt><dt><span class="sect1"><a href="hot-standby.html">27.4. Hot Standby</a></span></dt><dd><dl><dt><span class="sect2"><a href="hot-standby.html#HOT-STANDBY-USERS">27.4.1. Aperçu pour l'utilisateur</a></span></dt><dt><span class="sect2"><a href="hot-standby.html#HOT-STANDBY-CONFLICT">27.4.2. Gestion des conflits avec les requêtes</a></span></dt><dt><span class="sect2"><a href="hot-standby.html#HOT-STANDBY-ADMIN">27.4.3. Aperçu pour l'administrateur</a></span></dt><dt><span class="sect2"><a href="hot-standby.html#HOT-STANDBY-PARAMETERS">27.4.4. Référence des paramètres de Hot Standby</a></span></dt><dt><span class="sect2"><a href="hot-standby.html#HOT-STANDBY-CAVEATS">27.4.5. Avertissements</a></span></dt></dl></dd></dl></div><a id="id-1.6.14.2" class="indexterm"></a><a id="id-1.6.14.3" class="indexterm"></a><a id="id-1.6.14.4" class="indexterm"></a><a id="id-1.6.14.5" class="indexterm"></a><a id="id-1.6.14.6" class="indexterm"></a><a id="id-1.6.14.7" class="indexterm"></a><p>
  Des serveurs de bases de données peuvent travailler ensemble pour permettre
  à un serveur secondaire (<span class="foreignphrase"><em class="foreignphrase">standby</em></span> dans la
  version originale) de prendre rapidement la main si le serveur principal
  échoue (haute disponibilité, ou <span class="foreignphrase"><em class="foreignphrase">high
  availability</em></span>), ou pour permettre à plusieurs serveurs de
  servir les mêmes données (répartition de charge, ou <span class="foreignphrase"><em class="foreignphrase">load
  balancing</em></span>). Idéalement, les serveurs de bases de données
  peuvent travailler ensemble sans jointure.
 </p><p>
  Il est aisé de faire coopérer des serveurs web qui traitent des pages web statiques
  en répartissant la charge des requêtes web sur plusieurs
  machines. Dans les faits, les serveurs de bases de données en lecture seule peuvent
  également coopérer facilement. Malheureusement, la plupart des
  serveurs de bases de données traitent des requêtes de lecture/écriture et,
  de ce fait, collaborent plus difficilement. En effet, alors qu'il suffit de
  placer une seule fois les données en lecture seule sur chaque serveur, une
  écriture sur n'importe quel serveur doit, elle, être propagée à tous les
  serveurs afin que les lectures suivantes sur ces serveurs renvoient des résultats
  cohérents.
 </p><p>
  Ce problème de synchronisation représente la difficulté fondamentale à la
  collaboration entre serveurs. Comme la solution au problème de
  synchronisation n'est pas unique pour tous les cas pratiques, plusieurs
  solutions coexistent. Chacune répond de façon différente et minimise
  cet impact au regard d'une charge spécifique.
 </p><p>
  Certaines solutions gèrent la synchronisation en autorisant les
  modifications des données sur un seul serveur. Les serveurs qui peuvent
  modifier les données sont appelés serveur en lecture/écriture,
  <em class="firstterm">primaire</em> ou serveur <em class="firstterm">primaire</em>.
  Les serveurs qui suivent les modifications du primaire sont appelés des
  serveurs <em class="firstterm">standby</em> ou des serveurs
  <em class="firstterm">secondaires</em>. Un serveur secondaire auquel on ne peut
  pas se connecter tant qu'il n'a pas été promu en serveur primaire est
  appelé un <em class="firstterm">warm standby</em>, et un serveur qui peut
  accepter des connexions et répondre à des requêtes en lecture seule est
  appelé un <em class="firstterm">hot standby</em>.
 </p><p>
  Certaines solutions sont synchrones, ce qui signifie qu'une transaction de
  modification de données n'est pas considérée valide tant que tous les
  serveurs n'ont pas validé la transaction. Ceci garantit qu'un
  <span class="foreignphrase"><em class="foreignphrase">failover</em></span> ne perd pas de données et que tous
  les serveurs en répartition de charge retournent des résultats cohérents, quel
  que soit le serveur interrogé. Au contraire, les solutions asynchrones
  autorisent un délai entre la validation et sa propagation aux
  autres serveurs. Cette solution implique une éventuelle perte de transactions
  lors de la bascule sur un serveur de sauvegarde, ou l'envoi de données
  obsolètes par les serveurs à charge répartie. La communication asynchrone est
  utilisée lorsque la version synchrone est trop lente.
 </p><p>
  Les solutions peuvent aussi être catégorisées par leur granularité. Certaines
  ne gèrent que la totalité d'un serveur de bases de données alors que
  d'autres autorisent un contrôle par table ou par base.
 </p><p>
  Il importe de considérer les performances dans tout choix. Il y
  a généralement un compromis à trouver entre les fonctionnalités et les
  performances. Par exemple, une solution complètement synchrone sur un réseau
  lent peut diviser les performances par plus de deux, alors qu'une
  solution asynchrone peut n'avoir qu'un impact minimal sur les performances.
 </p><p>
  Le reste de cette section souligne différentes solutions de
  <span class="foreignphrase"><em class="foreignphrase">failover</em></span>, de réplication et de répartition de
  charge.
 </p></div></div></body></html>