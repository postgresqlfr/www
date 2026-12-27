---
title: "27.3. Bascule (Failover)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="high-availability.html">Haute disponibilité, répartition de charge et réplication</a></span> » <span class="breadcrumb-node">Bascule (<span class="foreignphrase"><em class="foreignphrase">Failover</em></span>)</span><div class="supported-versions">Supported Versions: <a href="../18/warm-standby-failover.html">18</a> / <a href="../17/warm-standby-failover.html">17</a> / <a href="../16/warm-standby-failover.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="warm-standby.html" title="27.2. Serveurs secondaires par transfert de journaux">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="high-availability.html" title="Chapitre 27. Haute disponibilité, répartition de charge et réplication">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="hot-standby.html" title="27.4. Hot Standby">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">27.2. Serveurs secondaires par transfert de journaux </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 27.4. Hot Standby</td></tr></table></div></div>

## 27\.3\. Bascule (<span class="foreignphrase"><em class="foreignphrase">Failover</em></span>) { id="WARM-STANDBY-FAILOVER" }

<div class="pgContent"><p>
   Si le serveur primaire plante alors le serveur secondaire devrait commencer
   les procédures de failover.
  </p><p>
   Si le serveur secondaire plante alors il n'est pas nécessaire d'effectuer un failover. Si le
   serveur secondaire peut être redémarré, même plus tard, alors le processus de récupération
   peut aussi être redémarré au même moment, en bénéficiant du fait que la récupération sait reprendre
   où elle en était. Si le serveur secondaire ne peut pas être redémarré, alors
   une nouvelle instance secondaire complète devrait être créée.
  </p><p>
   Si le serveur primaire plante, que le serveur secondaire devient le
   nouveau primaire, et que l'ancien primaire redémarre, vous devez avoir
   un mécanisme pour informer l'ancien primaire qu'il n'est plus primaire. C'est aussi
   quelquefois appelé <acronym class="acronym">STONITH</acronym> (Shoot The Other Node In The Head, ou
   Tire Dans La Tête De L'Autre Nœud), qui est nécessaire pour éviter les situations où
   les deux systèmes pensent qu'ils sont le primaire, ce qui amènerait de la confusion, et
   finalement de la perte de données.
  </p><p>
   Beaucoup de systèmes de failover n'utilisent que deux systèmes, le primaire et le secondaire,
   connectés par un mécanisme de type ligne de vie (heartbeat) pour vérifier continuellement la
   connexion entre les deux et la viabilité du primaire. Il est aussi
   possible d'utiliser un troisième système (appelé un serveur témoin) pour éviter
   certains cas de bascule inappropriés, mais la complexité supplémentaire
   peut ne pas être justifiée à moins d'être mis en place avec suffisamment
   de précautions et des tests rigoureux.
  </p><p>
   <span class="productname">PostgreSQL</span> ne fournit pas le logiciel
   système nécessaire pour identifier un incident sur le primaire et notifier
   le serveur de bases de données secondaire. De nombreux outils de ce genre existent et sont bien
   intégrés avec les fonctionnalités du système d'exploitation nécessaires à la bascule,
   telles que la migration d'adresse IP.
  </p><p>
   Une fois que la bascule vers le secondaire se produit, il n'y a plus qu'un
   seul serveur en fonctionnement. C'est ce qu'on appelle un état dégradé.
   L'ancien secondaire est maintenant le primaire, mais l'ancien primaire est arrêté
   et pourrait rester arrêté. Pour revenir à un fonctionnement normal, un serveur
   secondaire doit être recréé,
   soit sur l'ancien système primaire quand il redevient disponible, ou sur un troisième,
   peut-être nouveau, système. L'utilitaire <a class="xref" href="app-pgrewind.html" title="pg_rewind"><span class="refentrytitle"><span class="application">pg_rewind</span></span></a> peut être utilisé
   pour accélérer ce processus sur de gros clusters. Une fois que ceci est
   effectué, le primaire et le secondaire peuvent
   être considérés comme ayant changé de rôle. Certaines personnes choisissent d'utiliser un troisième
   serveur pour fournir une sauvegarde du nouveau primaire jusqu'à ce que le nouveau serveur
   secondaire soit recréé,
   bien que ceci complique visiblement la configuration du système et les procédures d'exploitation.
  </p><p>
   Par conséquent, basculer du primaire vers le serveur secondaire peut être rapide mais requiert
   du temps pour re-préparer le cluster de failover. Une bascule régulière du
   primaire vers le secondaire est utile, car cela permet une période d'interruption de production sur
   chaque système pour maintenance. Cela vous permet aussi pour vous assurer que
   votre mécanisme de bascule fonctionnera réellement quand vous en aurez besoin.
   Il est conseillé que les procédures d'administration soient écrites.
  </p><p>
   Pour déclencher le failover d'un serveur secondaire en log shipping,
   exécutez la commande <code class="command">pg_ctl promote</code>, lancez la fonction
   <code class="function">pg_promote()</code> ou créez un fichier trigger
   avec le nom de fichier et le chemin spécifiés par le paramètre
   <code class="varname">promote_trigger_file</code>. Si vous comptez utiliser la commande
   <code class="command">pg_ctl promote</code> ou la fonction
   <code class="function">pg_promote()</code> pour effectuer la bascule, la variable
   <code class="varname">promote_trigger_file</code> n'est pas nécessaire. S'il s'agit
   d'ajouter des serveurs qui ne seront utilisés que pour alléger le serveur
   primaire des requêtes en lecture seule, et non pas pour des considérations
   de haute disponibilité, il n'est pas nécessaire de les réveiller
   (<span class="foreignphrase"><em class="foreignphrase">promote</em></span>).
  </p></div>
