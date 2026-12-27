---
title: "47.8. Support de la réplication synchrone pour le décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Support de la réplication synchrone pour le décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-synchronous.html">18</a> / <strong>17</strong> / <a href="../16/logicaldecoding-synchronous.html">16</a> / <a href="../15/logicaldecoding-synchronous.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-writer.html" title="47.7. Écrivains de sortie de décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-streaming.html" title="47.9. Envoi en flux de grosses transactions pour le décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.7. Écrivains de sortie de décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.9. Envoi en flux de grosses transactions pour le décodage logique</td></tr></table></div></div>

## 47\.8\. Support de la réplication synchrone pour le décodage logique { id="LOGICALDECODING-SYNCHRONOUS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-OVERVIEW">47.8.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS">47.8.2. Mises en garde</a></span></dt></dl></div></div>

### 47\.8\.1\. Aperçu { id="LOGICALDECODING-SYNCHRONOUS-OVERVIEW" }

<div class="pgContent"><p>
    Le décodage logique peut être utilisé pour construire des solutions de
    <a class="link" href="warm-standby.html#SYNCHRONOUS-REPLICATION" title="26.2.8. Réplication synchrone">réplication synchrone</a> avec
    la même interface utilisateur que la réplication synchrone de la <a class="link" href="warm-standby.html#STREAMING-REPLICATION" title="26.2.5. Réplication en flux">réplication par flux</a>. Pour cela,
    l'interface de réplication en flux (voir <a class="xref" href="logicaldecoding-walsender.html" title="47.3. Interface du protocole de réplication par flux">Section 47.3</a>) doit être utilisée pour renvoyer
    par flux les données. Les clients doivent envoyer des messages
    <code class="literal">Standby status update (F)</code> (voir <a class="xref" href="protocol-replication.html" title="53.4. Protocole de réplication en flux">Section 53.4</a>), tout comme le font les clients de
    réplication par flux.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Un réplica synchrone recevant des changements grâce au décodage logique
     fonctionnera dans le cadre d'une seule base de données. Puisque, à
     l'opposé de cela, <em class="parameter"><code>synchronous_standby_names</code></em> est
     actuellement commun à toutes les instances, cela signifie que cette
     technique ne marchera pas convenablement si plus d'une base de
     l'instance est utilisée activement.
    </p></div></div>

### 47\.8\.2\. Mises en garde { id="LOGICALDECODING-SYNCHRONOUS-CAVEATS" }

<div class="pgContent"><p>
    Dans une configuration de réplication synchrone, un verrou deadlock peut
    survenir si la transaction a verrouillé les tables du catalogue de façon
    exclusive. Voir <a class="xref" href="logicaldecoding-output-plugin.html#LOGICALDECODING-CAPABILITIES" title="47.6.2. Capacités">Section 47.6.2</a> pour des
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

    Notez que ces commandes pouvent causer des deadlocks pas seulement pour les
    tables du catalogue système, mais aussi pour les tables du catalogue utilisateur.
   </p></div>
