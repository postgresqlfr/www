<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>pg_resetwal</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="app-pg-ctl.html" title="pg_ctl" /><link rel="next" href="app-pgrewind.html" title="pg_rewind" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_resetwal</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pg-ctl.html" title="pg_ctl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgrewind.html" title="pg_rewind">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_ctl</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_rewind</span></td></tr></table></div><div class="refentry" id="APP-PGRESETWAL"><div class="titlepage"></div><a id="id-1.9.5.8.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">pg_resetwal</span></span></h2><p>pg_resetwal — réinitialiser les WAL et les autres informations de contrôle
   d'une instance <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.5.8.4.1"><code class="command">pg_resetwal</code> [ <code class="option">-f</code>  |   <code class="option">--force</code> ] [ <code class="option">-n</code>  |   <code class="option">--dry-run</code> ] [<em class="replaceable"><code>option</code></em>...]  [ <code class="option">-D</code>  |   <code class="option">--pgdata</code> ]<em class="replaceable"><code>répertoire_données</code></em> </p></div></div><div class="refsect1" id="R1-APP-PGRESETWAL-1"><h2>Description</h2><p>
   <code class="command">pg_resetwal</code> efface les journaux d'écritures anticipées
   (<span class="foreignphrase"><em class="foreignphrase">Write-Ahead Log</em></span> ou WAL) et réinitialise
   optionnellement quelques autres informations de contrôle stockées dans le
   fichier <code class="filename">pg_control</code>. Cette fonction est parfois
   nécessaire si ces fichiers ont été corrompus. Elle ne doit être utilisée
   qu'en dernier ressort quand le serveur ne démarre plus du fait d'une telle
   corruption.
  </p><p>
   À la suite de cette commande, le serveur doit pouvoir redémarrer.
   Toutefois, il ne faut pas perdre de vue que la base de données peut
   contenir des données inconsistantes du fait de transactions partiellement
   validées. Il est alors opportun de sauvegarder les données, lancer
   <code class="command">initdb</code> et de les recharger. Après cela, les incohérences
   doivent être recherchées et le cas échéant corrigées.
  </p><p>
   Seul l'utilisateur qui a installé le serveur peut utiliser cet outil. Il
   requiert, en effet, un accès en lecture/écriture au répertoire des données.
   Pour des raisons de sécurité, <code class="command">pg_resetwal</code> n'utilise pas
   la variable d'environnement <code class="envar">PGDATA</code>. Le répertoire des
   données doit donc être précisé sur la ligne de commande.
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
  </p></div><div class="refsect1" id="id-1.9.5.8.6"><h2>Options</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-f</code><br /></span><span class="term"><code class="option">--force</code></span></dt><dd><p>
      Force <code class="command">pg_resetwal</code> à continuer même s'il ne peut pas
      déterminer de données valides pour <code class="filename">pg_control</code>,
      comme expliquées ci-dessus.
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
   être précisées en utilisant le préfixe <code class="literal">0x</code>.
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

     </p></dd><dt><span class="term"><code class="option">--wal-segsize=<em class="replaceable"><code>wal_segment_size</code></em></code></span></dt><dd><p>
      Configure la nouvelle taille d'un segment WAL, en mégaoctets. La valeur
      doit être une puissance de 2 entre 1 et 1024 (mégaoctets). Voir la même
      option de <a class="xref" href="app-initdb.html" title="initdb"><span class="refentrytitle"><span class="application">initdb</span></span></a> pour plus d'informations.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Bien que <code class="command">pg_resetwal</code> configurera l'adresse de début
       de WAL après le dernier fichier segment de WAL existant, certaines
       modifications de taille de segment peuvent causer la réutilisation de
       précédents noms de fichier WAL. Il est recommandé d'utiliser l'option
       <code class="option">-l</code> avec cette option pour configurer manuellement
       l'adresse de début de WAL si une surcharge d'un nom de fichier WAL
       causerait des problèmes avec votre stratégie d'archivage.
      </p></div></dd><dt><span class="term"><code class="option">-x <em class="replaceable"><code>xid</code></em></code><br /></span><span class="term"><code class="option">--next-transaction-id=<em class="replaceable"><code>xid</code></em></code></span></dt><dd><p>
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
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.5.8.7"><h2>Environment</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Précise s'il faut utiliser des couleurs dans les messages de
      diagnostic. Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.5.8.8"><h2>Notes</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.5.8.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="app-pgcontroldata.html" title="pg_controldata"><span class="refentrytitle"><span class="application">pg_controldata</span></span></a></span></div></div></div></body></html>