<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>49.8. Support de la réplication synchrone pour le décodage logique</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logicaldecoding-writer.html" title="49.7. Écrivains de sortie de décodage logique" /><link rel="next" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Support de la réplication synchrone pour le décodage logique</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-writer.html" title="49.7. Écrivains de sortie de décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.7. Écrivains de sortie de décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.9. Envoi en flux de grosses transactions pour le décodage logique</td></tr></table></div><div class="sect1" id="LOGICALDECODING-SYNCHRONOUS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">49.8. Support de la réplication synchrone pour le décodage logique <a href="#LOGICALDECODING-SYNCHRONOUS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-OVERVIEW">49.8.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS">49.8.2. Mises en garde</a></span></dt></dl></div><div class="sect2" id="LOGICALDECODING-SYNCHRONOUS-OVERVIEW"><div class="titlepage"><div><div><h3 class="title">49.8.1. Aperçu <a href="#LOGICALDECODING-SYNCHRONOUS-OVERVIEW" class="id_link">#</a></h3></div></div></div><p>
    Le décodage logique peut être utilisé pour construire des solutions de
    <a class="link" href="warm-standby.html#SYNCHRONOUS-REPLICATION" title="27.2.8. Réplication synchrone">réplication synchrone</a> avec
    la même interface utilisateur que la réplication synchrone de la <a class="link" href="warm-standby.html#STREAMING-REPLICATION" title="27.2.5. Réplication en flux">réplication par flux</a>. Pour cela,
    l'interface de réplication en flux (voir <a class="xref" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux">Section 49.3</a>) doit être utilisée pour renvoyer
    par flux les données. Les clients doivent envoyer des messages
    <code class="literal">Standby status update (F)</code> (voir <a class="xref" href="protocol-replication.html" title="55.4. Protocole de réplication en flux">Section 55.4</a>), tout comme le font les clients de
    réplication par flux.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Un réplica synchrone recevant des changements grâce au décodage logique
     fonctionnera dans le cadre d'une seule base de données. Puisque, à
     l'opposé de cela, <em class="parameter"><code>synchronous_standby_names</code></em> est
     actuellement commun à toutes les instances, cela signifie que cette
     technique ne marchera pas convenablement si plus d'une base de
     l'instance est utilisée activement.
    </p></div></div><div class="sect2" id="LOGICALDECODING-SYNCHRONOUS-CAVEATS"><div class="titlepage"><div><div><h3 class="title">49.8.2. Mises en garde <a href="#LOGICALDECODING-SYNCHRONOUS-CAVEATS" class="id_link">#</a></h3></div></div></div><p>
    Dans une configuration de réplication synchrone, un verrou deadlock peut
    survenir si la transaction a verrouillé les tables du catalogue de façon
    exclusive. Voir <a class="xref" href="logicaldecoding-output-plugin.html#LOGICALDECODING-CAPABILITIES" title="49.6.2. Capacités">Section 49.6.2</a> pour des
    informations sur les tables du catalogue utilisateur catalog tables. Ceci
    survient parce que le décodage logique des transactions peut verrouiller
    les tables du catalogue pour y accéder. Pour éviter ceci, les
    utilisateurs doivent s'empêcher de prendre un verrou exclusif sur les
    tables du catalogue. Ceci peut arriver dans les cas suivants :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Lancer une commande <code class="command">LOCK</code> exclusive sur
       <code class="structname">pg_class</code> dans une transaction ;
      </p></li><li class="listitem"><p>
       Exécuter une commande <code class="command">CLUSTER</code> sur
       <code class="structname">pg_class</code> dans une transaction ;
      </p></li><li class="listitem"><p>
       <code class="command">PREPARE TRANSACTION</code> après une commande
       <code class="command">LOCK</code> sur <code class="structname">pg_class</code> et
       autoriser le décodage logique des transactions en deux phases ;
      </p></li><li class="listitem"><p>
       <code class="command">PREPARE TRANSACTION</code> après une commande
       <code class="command">CLUSTER</code> sur <code class="structname">pg_trigger</code> et
       autoriser le décodage logique des transactions en deux phases. Ceci
       amènera un deadlock seulement quand la table publiée a un trigger ;
      </p></li><li class="listitem"><p>
       Exécuter une commande <code class="command">TRUNCATE</code> sur une table du
       catalogue dans une transaction.
      </p></li></ul></div><p>

    Notez que ces commandes pouvant causer des deadlocks s'appliquent non
    seulement aux tables du catalogue système indiquées explicitement mais
    aussi aux autres tables du catalogue utilisateur.
   </p></div></div></div></body></html>