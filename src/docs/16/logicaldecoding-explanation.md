<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>49.2. Concepts de décodage logique</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logicaldecoding-example.html" title="49.1. Exemples de décodage logique" /><link rel="next" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Concepts de décodage logique</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-example.html" title="49.1. Exemples de décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.1. Exemples de décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.3. Interface du protocole de réplication par flux</td></tr></table></div><div class="sect1" id="LOGICALDECODING-EXPLANATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">49.2. Concepts de décodage logique <a href="#LOGICALDECODING-EXPLANATION" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-LOG-DEC">49.2.1. Décodage logique</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS">49.2.2. Slots de réplication</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-OUTPUT-PLUGINS">49.2.3. Plugins de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-EXPORTED-SNAPSHOTS">49.2.4. Instantanés exportés</a></span></dt></dl></div><div class="sect2" id="LOGICALDECODING-EXPLANATION-LOG-DEC"><div class="titlepage"><div><div><h3 class="title">49.2.1. Décodage logique <a href="#LOGICALDECODING-EXPLANATION-LOG-DEC" class="id_link">#</a></h3></div></div></div><a id="id-1.8.14.8.2.2" class="indexterm"></a><p>
    Le décodage logique est le processus d'extraction de tous les
    changements persistants sur des tables d'une base de données, dans un
    format cohérent et simple à comprendre, et qui peut être interprété sans une
    connaissance détaillée de l'état interne de la base de données.
   </p><p>
    Dans <span class="productname">PostgreSQL</span>, le décodage logique est
    implémenté en décodant le contenu des <a class="link" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">journaux de
    transaction (WAL)</a>, qui décrivent les changements au niveau
    stockage, dans un format spécifique tel que le flux de lignes ou des
    ordres SQL.
   </p></div><div class="sect2" id="LOGICALDECODING-REPLICATION-SLOTS"><div class="titlepage"><div><div><h3 class="title">49.2.2. Slots de réplication <a href="#LOGICALDECODING-REPLICATION-SLOTS" class="id_link">#</a></h3></div></div></div><a id="id-1.8.14.8.3.2" class="indexterm"></a><p>
    Dans le contexte de la réplication logique, un slot représente un flux de
    changements qui peut être rejoué par un client, dans l'ordre dans lequel
    ils ont été effectués sur le serveur d'origine. Chaque slot envoie dans
    ce flux une séquence de changements d'une unique base.
   </p><div class="note"><h3 class="title">Note</h3><p>
     <span class="productname">PostgreSQL</span> possède également des slots de
     réplication (voir <a class="xref" href="warm-standby.html#STREAMING-REPLICATION" title="27.2.5. Réplication en flux">Section 27.2.5</a>), mais ceux-ci
     sont utilisés de manière un peu différente ici.
    </p></div><p>
    Les slots de réplication ont un identifiant qui est unique à travers
    toutes les bases d'une instance <span class="productname">PostgreSQL</span>.
    Les slots persistent indépendamment de la connexion les utilisant et sont
    résistants à un arrêt brutal.
   </p><p>
    Un slot logique émettra chaque modification une fois en temps normal. La
    position actuelle de chaque slot est enregistrée seulement lors d'un
    checkpoint, donc dans le cas d'un crash, le slot pourrait revenir à un
    ancien LSN, qui sera la cause d'un renvoi des changements récents au
    redémarrage du serveur. Les clients de décodage logique sont responsables
    de la bonne gestion de ce fait et doivent éviter les mauvais effets dûs à
    la gestion du même message plusieurs fois. Les clients peuvent souhaiter
    enregistrer le dernier LSN qu'ils ont vu lors du décodage pour ignorer
    toute donnée répétée ou (lors de l'utilisation du protocole de
    réplication) demander que le décodage commence à partir de ce LSN plutôt
    que de laisser le serveur déterminer le point de démarrage. La
    fonctionnalité <span class="foreignphrase"><em class="foreignphrase">Replication Progress
    Tracking</em></span> est conçue dans ce but, voir les <a class="link" href="replication-origins.html" title="Chapitre 50. Tracer la progression de la réplication">origines de réplication</a>.
   </p><p>
    De nombreux slots indépendants peuvent exister pour une même base. Chaque
    slot possède son propre état, autorisant différents consommateurs à
    recevoir des changements depuis différents points dans le flux de
    changement de la base. Pour la plupart des utilisations, un slot séparé
    sera requis pour chaque consommateur.
   </p><p>
    Un slot de réplication logique ne sait rien sur l'état du ou des
    destinataire(s). Il est même possible d'avoir plusieurs destinataires
    différents utilisant un même slot à des moments différents ; ils ne
    recevront que les changements à partir du moment où le dernier
    destinataire a arrêté de les consommer. Un seul destinataire peut
    consommer les changements d'un slot à un instant donné.
   </p><p>
    Un slot de réplication logique peut aussi être créé sur un serveur
    secondaire en hot standby. Pour empêcher <code class="command">VACUUM</code> de
    supprimer les lignes requises des catalogues systèmes,
    <code class="varname">hot_standby_feedback</code> doit être configuré sur le
    secondaire. Malgré cela, si un des lignes requises est supprimée, le slot
    devient invalide. Il est hautement recommandé d'utiliser un slot physique
    entre le primaire et le secondaire. Sinon,
    <code class="varname">hot_standby_feedback</code> fonctionnera mais uniquement tant
    que la connexion est vivante (par exemple le redémarrage d'un nœud
    le cassera). Ensuite, le primaire peut supprimer les lignes d'un catalogue
    système qui aurait été nécessaire au décodage logique sur le secondaire
    (car il ne connait pas la valeur de catalog_xmin sur le secondaire). Les
    slots logiques existants sur le secondaire deviennent aussi invalides si
    <code class="varname">wal_level</code> sur le primaire est configuré à une valeur
    inférieure à <code class="literal">logical</code>. Ceci est fait dès que le secondaire
    détecte un tel changement dans le flux de journaux. Cela signifie que, pour
    les walsenders en retard , certains enregistrements des journaux jusqu'au
    changement du paramètre <code class="varname">wal_level</code> sur le primaire ne
    seront pas décodés.
   </p><p>
    La création d'un slot logique requiert des informations sur les
    transactions en cours d'exécution. Sur le primaire, cette information est
    disponible directement mais sur un secondaire, cette information doit être
    obtenue du primaire. De ce fait, la création du slot pourrait devoir
    attendre qu'une activité ait lieu sur le primaire. Si le primaire ne fait
    rien, créer un slot de réplication sur le secondaire peut prendre beaucoup
    de temps. Ceci peut être accéléré en exécutant la fonction
    <code class="function">pg_log_standby_snapshot</code> sur le primaire.
   </p><div class="caution"><h3 class="title">Attention</h3><p>
     Les slots de réplication persistent après un arrêt brutal et ne
     connaissent rien de l'état de leur(s) consommateur(s). Ils empêcheront
     la suppression automatique des ressources nécessaires même si aucune
     connexion ne les utilise. Cela consomme de l'espace car aucun des
     journaux de transactions et aucune des lignes des catalogues systèmes
     requis ne peuvent être supprimés par <code class="command">VACUUM</code> tant
     qu'ils sont requis par un slot de réplication. Dans les cas extrêmes,
     cela pourrait causer l'arrêt de la base pour empêcher une réutilisation
     des identifiants de transactions (voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="25.1.5. Éviter les cycles des identifiants de transactions">Section 25.1.5</a>). Par conséquent, si un slot n'est
     plus nécessaire, il devrait être supprimé.
    </p></div></div><div class="sect2" id="LOGICALDECODING-EXPLANATION-OUTPUT-PLUGINS"><div class="titlepage"><div><div><h3 class="title">49.2.3. Plugins de sortie <a href="#LOGICALDECODING-EXPLANATION-OUTPUT-PLUGINS" class="id_link">#</a></h3></div></div></div><p>
    Les plugins de sortie transforment les données depuis la représentation
    interne dans les journaux de transactions (WAL) vers le format dont le
    consommateur d'un slot de réplication a besoin.
   </p></div><div class="sect2" id="LOGICALDECODING-EXPLANATION-EXPORTED-SNAPSHOTS"><div class="titlepage"><div><div><h3 class="title">49.2.4. Instantanés exportés <a href="#LOGICALDECODING-EXPLANATION-EXPORTED-SNAPSHOTS" class="id_link">#</a></h3></div></div></div><p>
    Quand un nouveau slot de réplication est créé avec l'interface de la
    réplication en flux (voir <a class="xref" href="protocol-replication.html#PROTOCOL-REPLICATION-CREATE-REPLICATION-SLOT">create_replication_slot</a>), un instantané est exporté
    (voir <a class="xref" href="functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION" title="9.27.5. Fonctions de synchronisation d'image">Section 9.27.5</a>), qui montrera
    exactement l'état de la base de données après lequel tous les changements
    seront inclus dans le flux de changement. Cela peut être utilisé pour
    créer un nouveau réplica en utilisant <a class="link" href="sql-set-transaction.html" title="SET TRANSACTION"><code class="literal">SET TRANSACTION
    SNAPSHOT</code></a> pour lire l'état de la base au moment où le
    slot a été créé. Cette transaction peut alors être utilisée pour
    exporter l'état de la base à ce point dans le temps, lequel peut ensuite
    être mis à jour en utilisant le contenu des slots sans perdre le moindre
    changement.
   </p><p>
    Les applications qui ne nécessitent pas d'instantané
    exporté peuvent les supprimer avec l'option
    <code class="literal">SNAPSHOT 'nothing'</code>.
   </p></div></div></div></body></html>