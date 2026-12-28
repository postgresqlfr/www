---
title: "49.2. Concepts de décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Concepts de décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-explanation.html">18</a> / <a href="../17/logicaldecoding-explanation.html">17</a> / <a href="../16/logicaldecoding-explanation.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="logicaldecoding-example.html" title="49.1. Exemples de décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.1. Exemples de décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/logicaldecoding-explanation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux">49.3. Interface du protocole de réplication par flux <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 49\.2\. Concepts de décodage logique { id="LOGICALDECODING-EXPLANATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logicaldecoding-explanation.html#id-1.8.14.8.2">49.2.1. Décodage logique</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS">49.2.2. Slots de réplication</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#id-1.8.14.8.4">49.2.3. Plugins de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#id-1.8.14.8.5">49.2.4. Instantanés exportés</a></span></dt></dl></div></div>

### 49\.2\.1\. Décodage logique { id="id-1.8.14.8.2" }

<div class="pgContent"><a id="id-1.8.14.8.2.2" class="indexterm"></a><p>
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
   </p></div>

### 49\.2\.2\. Slots de réplication { id="LOGICALDECODING-REPLICATION-SLOTS" }

<div class="pgContent"><a id="id-1.8.14.8.3.2" class="indexterm"></a><p>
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
    </p></div></div>

### 49\.2\.3\. Plugins de sortie { id="id-1.8.14.8.4" }

<div class="pgContent"><p>
    Les plugins de sortie transforment les données depuis la représentation
    interne dans les journaux de transactions (WAL) vers le format dont le
    consommateur d'un slot de réplication a besoin.
   </p></div>

### 49\.2\.4\. Instantanés exportés { id="id-1.8.14.8.5" }

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logicaldecoding-example.html" title="49.1. Exemples de décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.1. Exemples de décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/logicaldecoding-explanation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux">49.3. Interface du protocole de réplication par flux <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/logicaldecoding-explanation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logicaldecoding.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
