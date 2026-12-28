---
title: "30.1. Fiabilité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="wal.html">Fiabilité et journaux de transaction</a></span> » <span class="breadcrumb-node">Fiabilité</span><div class="supported-versions">Supported Versions: <a href="../18/wal-reliability.html">18</a> / <a href="../17/wal-reliability.html">17</a> / <strong>16</strong> / <a href="../15/wal-reliability.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 30. Fiabilité et journaux de transaction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/wal-reliability.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="checksums.html" title="30.2. Sommes de contrôle pour les données">30.2. Sommes de contrôle pour les données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 30\.1\. Fiabilité { id="WAL-RELIABILITY" }

<div class="pgContent"><p>
   La fiabilité est une propriété importante de tout système de base de
   données sérieux. <span class="productname">PostgreSQL</span> fait tout
   son possible pour garantir un fonctionnement fiable. Un des aspects
   de la fiabilité est de stocker toutes les données validées par une
   transaction dans un espace non volatil,
   insensible aux coupures de courant, aux bogues du système d'exploitation
   et aux problèmes matériels (sauf en cas de problème sur l'espace non
   volatile, bien sûr).
   Pour cela, il est habituellement suffisant d'écrire avec succès
   les données sur le stockage permanent de l'ordinateur
   (disque dur ou un équivalent).
   En fait, même si un ordinateur est irrémédiablement hors d'usage,
   si le disque dur survit, ces données peuvent être déplacées vers un autre
   ordinateur au matériel similaire et toutes les transactions validées
   resteront intactes.
  </p><p>
   Bien que forcer l'enregistrement des données périodiquement sur le disque
   semble être une opération simple, ce n'est pas le cas. Comme les disques
   durs sont beaucoup plus lents que la mémoire principale et les
   processeurs, plusieurs niveaux de cache existent entre la mémoire principale
   de l'ordinateur et les disques.
   Tout d'abord, il y a le tampon cache du
   système d'exploitation, qui met en cache les blocs disque fréquemment utilisés
   et combine les écritures.
   Heureusement, tous les systèmes
   d'exploitation fournissent aux applications un moyen
   de forcer les écritures du cache vers
   le disque et <span class="productname">PostgreSQL</span> utilise ces fonctions
   (voir le paramètre <a class="xref" href="runtime-config-wal.html#GUC-WAL-SYNC-METHOD">wal_sync_method</a>
   pour en ajuster le fonctionnement).
  </p><p>
   Ensuite, il peut y avoir un cache dans le contrôleur du disque dur ;
   ceci est assez courant sur les cartes contrôleur <acronym class="acronym">RAID</acronym>. Certains
   de ces caches sont <em class="firstterm">write-through</em>, ce qui signifie
   que les écritures sont envoyées au disque dès qu'elles arrivent.
   D'autres sont  <em class="firstterm">write-back</em>, ce qui veut dire
   que les données sont envoyées au lecteur un peu plus tard.
   De tels caches peuvent être un danger car
   la mémoire cache du contrôleur du disque est volatile 
   elle perdra donc son contenu à la prochaine coupure de courant.
   Des cartes contrôleur de meilleure qualité ont des
   caches <em class="firstterm">avec batterie</em> (<acronym class="acronym">BBU</acronym>),
   c'est-à-dire que la carte
   dispose d'une batterie qui maintient l'alimentation du cache
   en cas de coupure de courant.
   Une fois celui-ci revenu, les données seront écrites sur les
   disques durs.
  </p><p>
   Et enfin, la plupart des disques durs ont des caches. Certains sont
   <span class="foreignphrase"><em class="foreignphrase">write-through</em></span> alors que d'autres sont
   <span class="foreignphrase"><em class="foreignphrase">write-back</em></span>, et les mêmes problèmes se
   posent pour les caches <span class="foreignphrase"><em class="foreignphrase">write-back</em></span> des
   disques que pour ceux de contrôleurs.
   Les disques IDE et SATA grand public en particulier sont susceptibles
   d'avoir des caches <span class="quote">« <span class="quote">write-back</span> »</span> qui ne survivront pas
   à une perte de courant. De nombreux SSD sont aussi dotés de caches
   <span class="quote">« <span class="quote">write-back</span> »</span> volatiles.
  </p><p>
   Ces caches peuvent généralement être désactivés. Néanmoins, la méthode pour
   le faire dépend du système d'exploitation et du type de disque :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Sur <span class="productname">Linux</span>, on peut interroger les disques
     IDE et SATA avec la commande <code class="command">hdparm -I</code> ; le
     cache en écriture est activé si une étoile (<code class="literal">*</code>) se
     trouve derrière le texte <code class="literal">Write cache</code>.
     <code class="command">hdparm -W 0</code> peut être utilisé pour désactiver le
     cache en écriture. Les disques SCSI peuvent être vérifiés en utilisant
     <a class="ulink" href="http://sg.danny.cz/sg/sdparm.html" target="_top"><span class="application">sdparm</span></a>.
     Utilisez <code class="command">sdparm --get=WCE</code> pour voir si le
     cache en écriture est activé et <code class="command">sdparm --clear=WCE</code>
     pour le désactiver.
    </p></li><li class="listitem"><p>
     Sur <span class="productname">FreeBSD</span>, les disques IDE peuvent être
     interrogés avec <code class="command">camcontrol</code> et le cache en écriture
     désactivé avec <code class="literal">hw.ata.wc=0</code> dans le fichier de
     configuration <code class="filename">/boot/loader.conf</code> ; les disques
     SCSI peuvent être interrogés avec <code class="command">camcontrol
      identify</code>, et le cache en écriture peut être consulté et
     modifié en utilisant <code class="command">sdparm</code> quand cette
     commande est disponible.
    </p></li><li class="listitem"><p>
     Sur <span class="productname">Solaris</span>, le cache disque en écriture
     est contrôlé par <code class="command">format -e</code>.
     (Le système de fichiers Solaris <acronym class="acronym">ZFS</acronym> est sûr
     même quand le cache disque en écriture est activé car il exécute
     ses propres commandes de vidage du cache.)
    </p></li><li class="listitem"><p>
     Sur <span class="productname">Windows</span>, si
     <code class="varname">wal_sync_method</code> vaut <code class="literal">open_datasync</code>
     (la valeur par défaut), le cache en écriture peut être désactivé
     en décochant <code class="literal">My Computer\Open\<em class="replaceable"><code>disk
       drive</code></em>\Properties\Hardware\Properties\Policies\Enable
      write caching on the disk</code>.
     Ou bien configurez <code class="varname">wal_sync_method</code> à
     <code class="literal">fdatasync</code> (NTFS seulement), <code class="literal">fsync</code>
     ou <code class="literal">fsync_writethrough</code> pour
     désactiver le cache en écriture.
    </p></li><li class="listitem"><p>
     Sur <span class="productname">macOS</span>, le cache en écriture peut
     être évité en configurant <code class="varname">wal_sync_method</code> à
     <code class="literal">fsync_writethrough</code>.
    </p></li></ul></div><p>
   Les disques SATA récents (ceux compatibles <acronym class="acronym">ATAPI-6</acronym> ou
   supérieurs) proposent une commande pour vider le cache sur le disque
   (<code class="command">FLUSH CACHE EXT</code>) alors que les disques SCSI proposent
   depuis longtemps une commande similaire, <code class="command">SYNCHRONIZE CACHE</code>.
   Ces commandes ne sont pas directement accessibles à
   <span class="productname">PostgreSQL</span>, mais certains systèmes de fichiers
   (comme <acronym class="acronym">ZFS</acronym>, <acronym class="acronym">ext4</acronym>) peuvent les utiliser pour vider
   les données sur disque pour les disques au cache en écriture activé.
   Malheureusement,
   ces systèmes de fichiers se comportent de façon non optimale avec des
   contrôleurs disque équipés de batterie (<acronym class="acronym">BBU</acronym>, acronyme de
   <span class="foreignphrase"><em class="foreignphrase">Battery-Backed Unit</em></span>). Dans ce type de
   configuration, la commande de synchronisation force l'écriture de toutes
   les données comprises dans le cache sur les disques, éliminant ainsi tout
   l'intérêt d'un cache protégé par une batterie. Vous pouvez lancer l'outil
   <a class="xref" href="pgtestfsync.html" title="pg_test_fsync"><span class="refentrytitle"><span class="application">pg_test_fsync</span></span></a>, disponible dans le code source de
   PostgreSQL, pour vérifier si vous êtes affecté. Si vous l'êtes, les
   améliorations de performance du cache BBU peuvent être de nouveaux obtenues
   en désactivant les barrières d'écriture dans la configuration du système de
   fichiers ou en reconfigurant le contrôleur de disque, si cela est possible.
   Si les barrières d'écriture sont désactivées, assurez-vous que la batterie
   reste active. Une batterie défectueuse peut être une cause de perte de
   données. Il reste à espérer que les concepteurs de systèmes de fichiers et
   de contrôleurs disque finissent par corriger ce comportement gênant.
  </p><p>
   Quand le système d'exploitation envoie une demande d'écriture au système de
   stockage,
   il ne peut pas faire grand-chose pour s'assurer que les données sont
   arrivées dans un espace de stockage réellement non volatil.
   C'est plutôt la responsabilité de l'administrateur de
   s'assurer que tous les composants de
   stockage garantissent l'intégrité des données et des métadonnées du système de
   fichier. Évitez les contrôleurs disques
   ne disposant pas de caches protégés par batterie. Au niveau du disque,
   désactivez le cache <span class="quote">« <span class="quote">write-back</span> »</span> si le disque ne peut garantir
   que les données seront écrites avant un arrêt. Si vous utilisez des disques
   SSD, sachez que beaucoup n'honorent pas les commandes de vidage de cache
   par défaut. Vous pouvez tester la fiabilité du comportement du système
   disque en utilisant <a class="ulink" href="https://brad.livejournal.com/2116715.html" target="_top"><code class="filename">diskchecker.pl</code></a>.
  </p><p>
   Un autre risque de perte de données est dû aux opérations
   d'écriture sur les plateaux du disque. Les plateaux sont divisés en
   secteurs de 512 octets généralement. Chaque opération de lecture ou écriture
   physique traite un secteur entier. Quand une demande d'écriture arrive au
   lecteur, sa taille peut être un multiple de 512 octets
   (<span class="productname">PostgreSQL</span> écrit généralement 8192 octets, soit
   16 secteurs, à la fois) et le processus d'écriture peut échouer à cause
   d'une coupure de courant à tout moment, ce qui implique que certains octets
   peuvent être écrits et les autres perdus. Pour se prévenir contre ce
   type d'échec, <span class="productname">PostgreSQL</span> écrit périodiquement
   des pages complètes dans le stockage permanent des journaux de
   transactions <span class="emphasis"><em>avant</em></span> de modifier la page réelle sur
   disque. Ainsi, lors d'une récupération après un arrêt brutal,
   <span class="productname">PostgreSQL</span> peut restaurer les pages écrites
   partiellement à partir des journaux de transactions. Si vous avez un système
   de fichiers qui vous protège contre les écritures de pages incomplètes (par
   exemple ZFS), vous pouvez désactiver la création des images de page en
   utilisant le paramètre <a class="xref" href="runtime-config-wal.html#GUC-FULL-PAGE-WRITES">full_page_writes</a>. Les
   contrôleurs disques disposant d'une batterie (<acronym class="acronym">BBU</acronym> pour
   <span class="foreignphrase"><em class="foreignphrase">Battery-Backed Unit</em></span>) n'empêchent pas les
   écritures de pages partielles sauf s'ils garantissent que les données
   sont écrites par pages complètes de 8 ko.
  </p><p>
   <span class="productname">PostgreSQL</span> protège aussi de certaines corruptions
   de données au niveau du support de stockage qui peuvent se produire suite à des
   erreurs au niveau matériel ou des problèmes d'usure au fil du temps,
   comme la lecture ou l'écriture de données invalides.
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Dans un journal de transaction, chaque enregistrement est protégé
      par une somme de contrôle CRC-32C (32 bits) qui nous dit si le
      contenu de l'enregistrement est correct. La valeur CRC est définie à
      l'écriture de chaque enregistrement dans le journal et
      vérifiée durant une récupération après arrêt brutal, la récupération d'une
      archive et la réplication.
     </p></li><li class="listitem"><p>
      Par défaut, les pages de données ne disposent pas de sommes de contrôle, mais
      les images des pages complètes stockées dans les enregistrements des
      journaux de transactions seront protégées. Voir <a class="link" href="app-initdb.html#APP-INITDB-DATA-CHECKSUMS"><span class="application">initdb</span></a>
      pour les détails sur l'activation des sommes de contrôle sur les pages de
      données.
     </p></li><li class="listitem"><p>
      Les structures de données internes comme
      <code class="filename">pg_xact</code>, <code class="filename">pg_subtrans</code>,
      <code class="filename">pg_multixact</code>, <code class="filename">pg_serial</code>,
      <code class="filename">pg_notify</code>, <code class="filename">pg_stat</code>,
      <code class="filename">pg_snapshots</code>
      n'ont pas de sommes de contrôle, et leurs pages de données ne sont pas
      protégées par les écritures de pages complètes.
      Cependant, lorsque de telles structures
      de données sont persistantes, les enregistrements des journaux de
      transactions sont écrits de manière à ce que les modifications récentes
      puissent être rapidement reconstruites lors d'une restauration après
      incident, et ces enregistrements sont protégés comme décrit plus haut.
     </p></li><li class="listitem"><p>
      Les fichiers d'état de <code class="filename">pg_twophase</code> sont
      protégés chacun par une somme de contrôle CRC-32C.
     </p></li><li class="listitem"><p>
      Les fichiers de données temporaires utilisés lors de grosses requêtes SQL
      pour le tri, la matérialisation ou des résultats intermédiaires ne font
      pas actuellement l'objet d'une somme de contrôle, et la
      modification de ces fichiers n'est pas non plus consignée dans les
      enregistrements des journaux de transactions.
     </p></li></ul></div><p>
  </p><p>
   <span class="productname">PostgreSQL</span> ne protége pas contre les erreurs
   mémoires et il est supposé que vous travaillez avec de la
   RAM avec correction d'erreur (ECC) aux standards de l'industrie, ou une meilleure protection.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 30. Fiabilité et journaux de transaction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/wal-reliability.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="checksums.html" title="30.2. Sommes de contrôle pour les données">30.2. Sommes de contrôle pour les données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/wal-reliability.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/wal.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
