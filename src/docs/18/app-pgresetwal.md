---
title: "pg_resetwal"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_resetwal</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgresetwal.html">17</a> / <a href="../16/app-pgresetwal.html">16</a> / <a href="../15/app-pgresetwal.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pg-ctl.html" title="pg_ctl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_ctl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgresetwal.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgrewind.html" title="pg_rewind">pg_rewind <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGRESETWAL"></a><div class="titlepage"></div><a id="id-1.9.5.9.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_resetwal</span></span>

<div class="pgContent"><p>pg_resetwal — réinitialiser les WAL et les autres informations de contrôle
   d'une instance <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.9.4.1"><code class="command">pg_resetwal</code> [ <code class="option">-f</code>  |   <code class="option">--force</code> ] [ <code class="option">-n</code>  |   <code class="option">--dry-run</code> ] [<em class="replaceable"><code>option</code></em>...]  [ <code class="option">-D</code>  |   <code class="option">--pgdata</code> ]<em class="replaceable"><code>répertoire_données</code></em> </p></div></div>

## Description { id="R1-APP-PGRESETWAL-1" }

<div class="pgContent"><p>
   <code class="command">pg_resetwal</code> efface les journaux d'écritures anticipées
   (<span class="foreignphrase"><em class="foreignphrase">Write-Ahead Log</em></span> ou WAL) et réinitialise
   optionnellement quelques autres informations de contrôle stockées dans le
   fichier <code class="filename">pg_control</code>. Cette fonction est parfois
   nécessaire si ces fichiers ont été corrompus. Elle ne doit être utilisée
   qu'en dernier ressort quand le serveur ne démarre plus du fait d'une telle
   corruption.
  </p><p>
   Certaines options, comme <code class="option">--wal-segsize</code> (voir ci-dessous),
   peuvent aussi être utilisées pour modifier certains paramétrages globaux
   d'une instance de bases de données sans avoir besoin de réexécuter
   <code class="command">initdb</code>. Ceci peut se faire en toute sécurité sur une
   instance en bon état, si aucun des modes dangereux mentionnés ci-dessous ne
   sont utilisés.
  </p><p>
   Si <code class="command">pg_resetwal</code> est utilisé sur un répertoire de données
   où le serveur a été correctement arrêté et que le fichier de contrôle
   est sain, alors il n'aura aucun effet sur le contenu du système de bases
   de données, sauf que les journaux de transactions qui ne sont plus utilisés
   seront effacés. Tout autre utilisation est potentiellement dangereuse et ne
   doit être réalisé qu'avec une grande attention.
   <code class="command">pg_resetwal</code> nécessitera l'utilisation de l'option
   <code class="option">-f</code> (force) avant de travailler sur un répertoire de
   données qui a été mal arrêté ou avec un fichier de contrôle corrompu.
  </p><p>
   Après avoir exécuté cette commande sur un répertoire de données contenant
   des journaux de transactions corrompus ou un fichier de contrôle corrompu,
   il devrait être possible de démarrer le serveur.
   Toutefois, il ne faut pas perdre de vue que la base de données peut
   contenir des données inconsistantes du fait de transactions partiellement
   validées. Il est alors opportun de sauvegarder les données, lancer
   <code class="command">initdb</code> et de les recharger. Après cela, les incohérences
   doivent être recherchées et le cas échéant corrigées.
  </p><p>
   Si <code class="command">pg_resetwal</code> se plaint de ne pas pouvoir déterminer de
   données valides pour <code class="filename">pg_control</code>, vous pouvez malgré
   tout le forcer à continuer en spécifiant l'option <code class="option">-f</code>
   (force). Dans ce cas, des valeurs probables sont substituées aux données
   manquantes. La plupart des champs correspondent mais une aide manuelle
   pourrait être nécessaire pour le prochain OID, le prochain TID et sa date,
   le prochain identifiant multi-transaction et son décalage, l'adresse de
   début des journaux de transactions. Ces champs peuvent être configurés en
   utilisant les options indiquées ci-dessus.  Si vous n'êtes pas capable de
   déterminer les bonnes valeurs pour tous ces champs, <code class="option">-f</code>
   peut toujours être utilisé mais la base de données récupérée doit être
   traitée avec encore plus de suspicion que d'habitude : une sauvegarde
   immédiate et un rechargement sont impératifs. <span class="emphasis"><em>Ne pas</em></span>
   exécuter d'opérations de modifications de données dans la base avant de
   sauvegarder ; ce type d'action risque de faire empirer la corruption.
  </p><p>
   Cet outil peut seulement être exécuté par l'utilisateur qui a installé 
   le serveur car il nécessite un accès en lecture/écriture du répertoire
   des données.
  </p></div>

## Options { id="id-1.9.5.9.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>datadir</code></em><br /></span><span class="term"><code class="option">-D <em class="replaceable"><code>datadir</code></em></code><br /></span><span class="term"><code class="option">--pgdata=<em class="replaceable"><code>datadir</code></em></code></span></dt><dd><p>
      Indique l'emplacement du répertoire de données. Pour des raisons de
      sécurité, vous devez indiquer le répertoire des données sur la ligne de
      commande. <code class="command">pg_resetwal</code> n'utilise pas la variable
      d'environnement <code class="envar">PGDATA</code>.
     </p></dd><dt><span class="term"><code class="option">-f</code><br /></span><span class="term"><code class="option">--force</code></span></dt><dd><p>
      Force <code class="command">pg_resetwal</code> à continuer même dans des situations
      où cela pourrait être dangereux comme expliqué ci-dessus. Plus
      spécifiquement, cette option est requise si le serveur n'a pas été
      arrêté normalement ou si <code class="command">pg_resetwal</code> ne peut pas
      trouver des données valides dans <code class="filename">pg_control</code>.
     </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--dry-run</code></span></dt><dd><p>
      L'option <code class="option">-n</code>/<code class="option">--dry-run</code> demande à
      <code class="command">pg_resetwal</code> d'afficher les valeurs reconstruites à
      partir de <code class="filename">pg_control</code> et les valeurs à modifier,
      puis quitte sans faire aucune modification. C'est principalement un
      outil de débugage, mais il peut être utilisé aussi comme outil de
      vérification avant d'autoriser <code class="command">pg_resetwal</code> à réaliser
      des modifications.
     </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
      Affiche les informations de version, puis quitte.
     </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
      Affiche l'aide, puis quitte.
     </p></dd></dl></div><p>
   Les options suivantes sont seulement nécessaires quand
   <code class="command">pg_resetwal</code> est incapable de déterminer les valeurs
   appropriées lors de la lecture de <code class="filename">pg_control</code>. Des
   valeurs sûres peuvent être déterminées comme décrit ci-dessous. Pour les
   valeurs prenant des arguments numériques, les valeurs hexadécimales peuvent
   être précisées en utilisant le préfixe <code class="literal">0x</code>. Notez que
   ces instructions s'appliquent seulement avec la taille de bloc standard
   de 8 Ko.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-c <em class="replaceable"><code>xid</code></em>,<em class="replaceable"><code>xid</code></em></code><br /></span><span class="term"><code class="option">--commit-timestamp-ids=<em class="replaceable"><code>xid</code></em>,<em class="replaceable"><code>xid</code></em></code></span></dt><dd><p>
      Configure manuellement le plus ancien et le plus récent identifiant de
      transaction pour lesquels le temps de validation peut être retrouvé.
     </p><p>
      Une valeur sûre pour la plus ancienne transaction dont le temps de
      validation peut être retrouvé (première partie) peut être déterminée en
      recherchant le numéro de fichier le plus petit numériquement dans le
      sous-répertoire <code class="filename">pg_commit_ts</code> du répertoire
      principal des données. De la même manière, une valeur sûre pour
      l'identifiant de transaction le plus récent dont le temps de validation
      peut être retrouvé (deuxième partie) peut être déterminé en recherchant
      le nom de fichier le plus grand numériquement dans le même répertoire.
      Les noms de fichiers sont en hexadécimal.
     </p></dd><dt><span class="term"><code class="option">-e <em class="replaceable"><code>xid_epoch</code></em></code><br /></span><span class="term"><code class="option">--epoch=<em class="replaceable"><code>xid_epoch</code></em></code></span></dt><dd><p>
      Configure manuellement l'epoch du prochain identifiant de transaction.
     </p><p>
      L'epoch de l'identifiant de transaction n'est pas enregistré
      actuellement dans la base de données, en dehors du champ configuré par
      <code class="command">pg_resetwal</code>, donc n'importe quelle valeur
      fonctionnera. Vous pourriez avoir besoin d'ajuster cette valeur pour
      assurer que les systèmes de réplication comme
      <span class="application">Slony-I</span> et
      <span class="application">Skytools</span> fonctionnent correctement  -- 
      dans ce cas, une valeur appropriée est récupérable à partir de l'état de
      la base de données répliquée.
     </p></dd><dt><span class="term"><code class="option">-l <em class="replaceable"><code>fichier_wal</code></em></code><br /></span><span class="term"><code class="option">--next-wal-file=<em class="replaceable"><code>fichier_wal</code></em></code></span></dt><dd><p>
      Configure manuellement l'emplacement de démarrage du WAL en spécifiant
      le nom du prochain fichier de segment WAL.
     </p><p>
      Le nom du prochain fichier de segment WAL devrait être plus gros que le
      nom des segments WAL existant actuellement dans le sous-répertoire
      <code class="filename">pg_wal</code> sous le répertoire principal de données. Ces
      noms sont aussi en hexadécimal et sont composés de trois parties. La
      première partie est l'<span class="quote">« <span class="quote">identifiant de la ligne de temps</span> »</span> et
      devrait être généralement identique. Par exemple, si
      <code class="filename">00000001000000320000004A</code> est la plus large entrée
      dans largest entry in <code class="filename">pg_wal</code>, utilisez <code class="literal">-l
       00000001000000320000004B</code> ou plus haut.
     </p><p>
      Notez que, en utilisant des tailles non standards pour les segments WAL,
      les nombres dans les noms des fichiers WAL sont différents des LSN
      reportés par les fonctions systèmes et les vues systèmes. Cette option
      prend un nom de fichier WAL, pas un LSN.
     </p><div class="note"><h3 class="title">Note</h3><p>
       <code class="command">pg_resetwal</code> recherche lui-même les fichiers dans
       <code class="filename">pg_wal</code> et choisit une configuration par défaut
       pour <code class="option">-l</code> au-dessus du dernier nom de fichier existant.
       De ce fait, un ajustement manuel de <code class="option">-l</code> est seulement
       nécessaire si vous connaissez des fichiers de segments WAL qui ne sont
       pas actuellement présents dans <code class="filename">pg_wal</code>, comme les
       entrées d'une archive hors-ligne ou si le contenu de
       <code class="filename">pg_wal</code> a été entièrement perdu.
      </p></div></dd><dt><span class="term"><code class="option">-m <em class="replaceable"><code>mxid</code></em>,<em class="replaceable"><code>mxid</code></em></code><br /></span><span class="term"><code class="option">--multixact-ids=<em class="replaceable"><code>mxid</code></em>,<em class="replaceable"><code>mxid</code></em></code></span></dt><dd><p>
      Configure manuellement le plus ancien et le prochain identifiants de
      multitransaction.
     </p><p>
      Une valeur sûre pour le prochain identifiant de multitransaction
      (première partie) peut être déterminée en recherchant le nom de fichier
      le plus élevé numériquement dans le sous-répertoire
      <code class="filename">pg_multixact/offsets</code> du répertoire principal des
      données, en ajoutant 1, puis en multipliant par 65536 (0x10000). De la
      même façon, une valeur sûr pour l'identifiant de multitransaction le
      plus ancien (deuxième partie de <code class="option">-m</code>) peut être
      déterminée en recherchant le nom de fichier le moins élevé numériquement
      dans le même répertoire et en multipliant par 65536. Les noms de fichier
      sont en hexadécimal, donc la façon la plus simple de le faire est de
      spécifier la valeur en option en hexadécimal et d'ajouter quatre zéros.
     </p></dd><dt><span class="term"><code class="option">-u <em class="replaceable"><code>xid</code></em></code></span></dt><dd><p>
      Configure manuellement le plus ancien identifiant de transaction non
      gelé.
     </p><p>
      Une valeur sûre peut être déterminée en recherchant le nom de fichier le
      plus petit dans le sous-répertoire <code class="filename">pg_xact</code> du
      répertoire des données et en le multipliant par 1048576
      (0x100000). Notez que les noms de fichiers sont en hexadécimal. Il est
      habituellement plus simple d'indiquer la valeur de cette option en
      hexadécimal là-aussi. Par exemple, si <code class="filename">0007</code> est la
      plus petite entrée dans <code class="filename">pg_xact</code>, <code class="literal">-u
      0x700000</code> fonctionnera (les cinq zéros en fin fournissent le
      bon multiplieur).
     </p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>oid</code></em></code><br /></span><span class="term"><code class="option">--next-oid=<em class="replaceable"><code>oid</code></em></code></span></dt><dd><p>
      Configure manuellement le prochain OID.
     </p><p>
      Il n'existe pas de façon simple de déterminer le prochain OID, celui qui
      se trouve après le numéro le plus élevé dans la base de données.
      Heureusement, ce n'est pas critique de configurer correctement ce
      paramètre.
     </p></dd><dt><span class="term"><code class="option">-O <em class="replaceable"><code>mxoff</code></em></code><br /></span><span class="term"><code class="option">--multixact-offset=<em class="replaceable"><code>mxoff</code></em></code></span></dt><dd><p>
      Configure manuellement le prochain décalage de multitransaction.
     </p><p>
      Une valeur sûre peut être déterminée en recherchant le nom de fichier le
      plus élevé numériquement dans le sous-répertoire
      <code class="filename">pg_multixact/members</code> du répertoire principal des
      données, en ajoutant 1, puis en multipliant par 52352 (0xCC80). Les noms
      de fichier sont en hexadécimal. Il n'existe pas de recette simple telle
      que celles fournies pour les autres options avec l'ajout de zéros.
     </p></dd><dt><span class="term"><code class="option">-x <em class="replaceable"><code>xid</code></em></code><br /></span><span class="term"><code class="option">--next-transaction-id=<em class="replaceable"><code>xid</code></em></code></span></dt><dd><p>
      Configure manuellement la prochain identifiant de transaction.
     </p><p>
      Une valeur sûre peut être déterminée en recherchant le nom de fichier le
      plus élevé numériquement dans le sous-répertoire
      <code class="filename">pg_xact</code> du répertoire principal des données, en
      ajoutant 1, puis en multipliant par 1048576 (0x100000). Notez que les
      noms de fichier sont en hexadécimal. Il est généralement plus simple de
      spécifier la valeur de l'option en hexadécimal. Par exemple, si
      <code class="filename">0011</code> est l'entrée la plus élevée dans
      <code class="filename">pg_xact</code>, <code class="literal">-x 0x1200000</code>
      fonctionnera (cinq zéros à l'arrière fournissent le bon multiplicateur).
     </p></dd><dt><span class="term"><code class="option">--char-signedness=<em class="replaceable"><code>option</code></em></code></span></dt><dd><p>
      Configure manuellement du <span class="foreignphrase"><em class="foreignphrase">signedness</em></span>. Les valeurs possibles sont
      <code class="literal">signed</code> (signé) et <code class="literal">unsigned</code> (non signé).
     </p><p>
      Pour une instance de base que <code class="command">pg_upgrade</code> a mis à jour à
      partir d'une version de <span class="productname">PostgreSQL</span> antérieure à
      la 18, la valeur sûre sera celle du
      <span class="foreignphrase"><em class="foreignphrase">signedness</em></span> par défaut pour
      <code class="type">char</code> sur la plateforme qui héberge l'instance avant la mise à
      jour. Pour toutes les autres instances, <code class="literal">signed</code> sera la
      valeur sûre. Néanmoins, cette option est exclusivement utilisée avec
      <code class="command">pg_upgrade</code> et ne devrait pas être utilisée manuellement
      habituellement.
     </p></dd><dt><span class="term"><code class="option">--wal-segsize=<em class="replaceable"><code>wal_segment_size</code></em></code></span></dt><dd><p>
      Configure la nouvelle taille d'un segment WAL, en mégaoctets. La valeur
      doit être une puissance de 2 entre 1 et 1024 (mégaoctets). Voir la même
      option de <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a> pour plus d'informations.
     </p><p>
      Cette option peut seulement être utilisé pour modifier la taille d'un
      segment de journal de transactions, évitant ainsi le besoin de lancer
      de nouveau <code class="command">initdb</code>.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Bien que <code class="command">pg_resetwal</code> configurera l'adresse de début
       de WAL après le dernier fichier segment de WAL existant, certaines
       modifications de taille de segment peuvent causer la réutilisation de
       précédents noms de fichier WAL. Il est recommandé d'utiliser l'option
       <code class="option">-l</code> avec cette option pour configurer manuellement
       l'adresse de début de WAL si une surcharge d'un nom de fichier WAL
       causerait des problèmes avec votre stratégie d'archivage.
      </p></div></dd></dl></div></div>

## Environment { id="id-1.9.5.9.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Précise s'il faut utiliser des couleurs dans les messages de
      diagnostic. Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.5.9.8" }

<div class="pgContent"><p>
   Cette commande ne doit pas être utilisée quand le serveur est en cours
   d'exécution. <code class="command">pg_resetwal</code> refusera de démarrer s'il
   trouve un fichier verrou du serveur dans le répertoire de données. Si le
   serveur s'est arrêté brutalement, un fichier verrou pourrait être toujours
   présent. Dans ce cas, vous pouvez supprimer le fichier verrou pour
   permettre l'exécution de <code class="command">pg_resetwal</code>. Mais avant de
   faire cela, assurez-vous qu'aucun processus serveur n'est toujours en cours
   d'exécution.
  </p><p>
   <code class="command">pg_resetwal</code> fonctionne seulement avec les serveurs de la
   même version majeure.
  </p></div>

## Voir aussi { id="id-1.9.5.9.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgcontroldata.html" title="pg_controldata"><span class="refentrytitle"><span class="application">pg_controldata</span></span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pg-ctl.html" title="pg_ctl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_ctl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgresetwal.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgrewind.html" title="pg_rewind">pg_rewind <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-pgresetwal.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_resetwal.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
