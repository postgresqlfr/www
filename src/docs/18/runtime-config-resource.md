---
title: "19.4. Consommation des ressources"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Consommation des ressources</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/runtime-config-resource.html">17</a> / <a href="../16/runtime-config-resource.html">16</a> / <a href="../15/runtime-config-resource.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config-connection.html" title="19.3. Connexions et authentification"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.3. Connexions et authentification</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/runtime-config-resource.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-wal.html" title="19.5. Journal des transactions (WAL)">19.5. Journal des transactions (WAL) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.4\. Consommation des ressources { id="RUNTIME-CONFIG-RESOURCE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-MEMORY">19.4.1. Mémoire</a></span></dt><dt><span class="sect2"><a href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-DISK">19.4.2. Disque</a></span></dt><dt><span class="sect2"><a href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-KERNEL">19.4.3. Usage des ressources du noyau</a></span></dt><dt><span class="sect2"><a href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-BACKGROUND-WRITER">19.4.4. Background Writer</a></span></dt><dt><span class="sect2"><a href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-IO">19.4.5. I/O</a></span></dt><dt><span class="sect2"><a href="runtime-config-resource.html#RUNTIME-CONFIG-RESOURCE-WORKER-PROCESSES">19.4.6. Processus workers</a></span></dt></dl></div></div>

### 19\.4\.1\. Mémoire { id="RUNTIME-CONFIG-RESOURCE-MEMORY" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-SHARED-BUFFERS"><span class="term"><code class="varname">shared_buffers</code> (<code class="type">integer</code>)</span> <a href="#GUC-SHARED-BUFFERS" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.2.2.1.2.1" class="indexterm"></a><p>
     Initialise la quantité de mémoire que le serveur de bases de données
     utilise comme mémoire partagée. La valeur par défaut, en général
     128 Mo, peut être automatiquement abaissée si la configuration du
     noyau ne la supporte pas (déterminé lors de l'exécution de
     l'<span class="application">initdb</span>). Ce paramètre doit être au minimum
     de 128 ko + 16 ko par <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a>.
     Des valeurs significativement plus importantes que ce minimum sont
     généralement nécessaires pour de bonnes performances. Si cette valeur est
     spécifiée sans unité, elle sera interprétée comme un nombre de blocs,
     autrement dit <code class="symbol">BLCKSZ</code> octets, typiquement 8 Ko. (Une
     valeur personnalisée de <code class="symbol">BLCKSZ</code> changera la valeur
     minimale.) Ce paramètre ne peut être configuré qu'au lancement du
     serveur.
    </p><p>
     Si vous disposez d'un serveur dédié à la base de données, avec 1 Go
     de mémoire ou plus, une valeur de départ raisonnable pour ce paramètre
     est de 25% la mémoire de votre système. Certains cas peuvent nécessiter
     une valeur encore plus importante pour le
     <code class="varname">shared_buffers</code> mais comme
     <span class="productname">PostgreSQL</span> profite aussi du cache du système
     d'exploitation, il est peu probable qu'une allocation de plus de 40% de
     la mémoire fonctionnera mieux qu'une valeur plus restreinte. Des valeurs
     importantes pour le paramètre <code class="varname">shared_buffers</code>
     requièrent généralement une augmentation proportionnelle du
     <code class="varname">max_wal_size</code>, pour étendre dans le temps les
     écritures de grandes quantités de données, nouvelles ou modifiées.
    </p><p>
     Sur des systèmes comprenant moins d'1 Go de mémoire, un pourcentage
     plus restreint est approprié pour laisser une place suffisante au
     système d'exploitation.
    </p></dd><dt id="GUC-HUGE-PAGES"><span class="term"><code class="varname">huge_pages</code> (<code class="type">enum</code>)
    <a id="id-1.6.6.7.2.2.2.1.3" class="indexterm"></a>
   </span> <a href="#GUC-HUGE-PAGES" class="id_link">#</a></dt><dd><p>
     Contrôle si les <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> sont obligatoires
     pour la principale zone de mémoire partagée. Les valeurs valides sont
     <code class="literal">try</code> (le défaut), <code class="literal">on</code> et
     <code class="literal">off</code>. Ce paramètre est seulement configurable au
     démarrage du serveur. Avec <code class="varname">huge_pages</code> àconfig
     <code class="literal">try</code>, le serveur tentera de demander des
     <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> mais se rabattra sur le défaut
     en cas d'échec. Avec <code class="literal">on</code>, cet échec empêchera le serveur
     de démarrer. Avec <code class="literal">off</code>, il n'y aura pas de demande de
     <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span>.
     L'état réel des <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> est indiqué par
     la variable <a class="xref" href="runtime-config-preset.html#GUC-HUGE-PAGES-STATUS">huge_pages_status</a>.
    </p><p>
     Pour le moment, ce paramètre n'est supporté que sur Linux et Windows. Il
     est ignoré sur les autres systèmes quand il est à
     <code class="literal">try</code>. Sur Linux, il est seulement supporté quand
     <code class="varname">shared_memory_type</code> est configuré à
     <code class="literal">mmap</code> (la valeur par défaut).
    </p><p>
     L'utilisation des <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> réduit la
     taille des tables de pages et la consommation CPU pour gérer la mémoire,
     améliorant ainsi les performances. Pour plus de détails sur la gestion
     des <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> sur Linux,
     voir <a class="xref" href="kernel-resources.html#LINUX-HUGE-PAGES" title="18.4.5. Pages mémoire de grande taille (huge pages) sous Linux">Section 18.4.5</a>.
    </p><p>
     Sous Windows, les <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> sont connues
     sous le nom de  <span class="foreignphrase"><em class="foreignphrase">large pages</em></span>. Pour les
     utiliser, vous devez assigner le droit
     « Verrouiller les pages en mémoire »
     (<span class="foreignphrase"><em class="foreignphrase">Lock Pages in Memory</em></span>) à l'utilisateur
     Windows qui fait tourner <span class="productname">PostgreSQL</span>.
     Vous pouvez utiliser l'<span class="productname">Éditeur de stratégie de groupe locale
     </span> (gpedit.msc) pour assigner ce droit à l'utilisateur.
     Pour démarrer le serveur en ligne de commande en tant que processus
     autonome, et pas en tant que service Windows, l'invite de commande doit
     tourner en tant qu'administrateur, ou bien le contrôle de compte d'utilisateur
     (UAC, <span class="foreignphrase"><em class="foreignphrase">User Access Control</em></span>) doit être
     désactivé. Quand l'UAC est activé, l'invite de commande normale révoque
     le droit « Verrouiller les pages en mémoire » de l'utilisateur
     au démarrage.
    </p><p>
     Notez que ce paramètre n'affecte que la partie principale de la mémoire
     partagée. Des systèmes d'exploitation comme Linux, FreeBSD et Illumos
     peuvent aussi utiliser les <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span>
     automatiquement pour les allocations mémoire normales sans demande
     explicite de <span class="productname">PostgreSQL</span>. Sur Linux, cela
     s'appelle <span class="quote">« <span class="quote">transparent huge pages</span> »</span><a id="id-1.6.6.7.2.2.2.2.5.4" class="indexterm"></a> (THP). Elles sont
     connues pour causer une dégradation des performances avec
     <span class="productname">PostgreSQL</span> pour certains utilisateurs sur
     certaines versions de Linux ; leur usage est donc actuellement
     déconseillé (au contraire de l'utilisation explicite de
     <code class="varname">huge_pages</code>).
    </p></dd><dt id="GUC-HUGE-PAGE-SIZE"><span class="term"><code class="varname">huge_page_size</code> (<code class="type">integer</code>)
      <a id="id-1.6.6.7.2.2.3.1.3" class="indexterm"></a>
      </span> <a href="#GUC-HUGE-PAGE-SIZE" class="id_link">#</a></dt><dd><p>
        Contrôle la taille des <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span>,
        quand elles sont activées avec <a class="xref" href="runtime-config-resource.html#GUC-HUGE-PAGES">huge_pages</a>. La
        valeur par défaut est zéro (<code class="literal">0</code>). Si initialisé à
        <code class="literal">0</code>, la valeur par défaut du système pour la taille
        des <span class="foreignphrase"><em class="foreignphrase">huge pages</em></span> est utilisée.
       </p><p>
        Certaines valeurs communes de la taille des pages sur les serveurs à
        architecture 64 bits sont :
        <code class="literal">2MB</code> et <code class="literal">1GB</code> (Intel et AMD),
        <code class="literal">16MB</code> et <code class="literal">16GB</code> (IBM POWER), et
        <code class="literal">64kB</code>, <code class="literal">2MB</code>,
        <code class="literal">32MB</code> et <code class="literal">1GB</code> (ARM). Pour plus
        d'informations, voir <a class="xref" href="kernel-resources.html#LINUX-HUGE-PAGES" title="18.4.5. Pages mémoire de grande taille (huge pages) sous Linux">Section 18.4.5</a>.
       </p><p>
        L'utilisation de valeurs différentes des valeurs par défaut n'est
        actuellement supportée que sous Linux.
       </p></dd><dt id="GUC-TEMP-BUFFERS"><span class="term"><code class="varname">temp_buffers</code> (<code class="type">integer</code>)</span> <a href="#GUC-TEMP-BUFFERS" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.2.2.4.2.1" class="indexterm"></a><p>
     Configure la quantité maximale de mémoire utilisée pour le cache des
     objets temporaires à l'intérieur de chaque session à la base. Ce sont des
     caches locaux à la session utilisés uniquement pour l'accès aux tables
     temporaires. Si cette valeur est spécifiée sans unité, elle est
     interprétée comme un nombre de blocs, de <code class="symbol">BLCKSZ</code> octets,
     typiquement 8 Ko. La valeur par défaut est de 8 Mo
     (<code class="literal">8MB</code>). (Si <code class="symbol">BLCKSZ</code> ne vaut pas 8 Ko,
     la valeur changera de façon proportionnée.) Ce paramètre peut être
     modifié à l'intérieur de sessions individuelles mais seulement jusqu'à la
     première utilisation des tables temporaires dans une session ; les
     tentatives suivantes de changement de cette valeur n'ont aucun effet sur
     cette session.
    </p><p>
     Une session alloue des tampons temporaires en fonction des besoins jusqu'à atteindre
     la limite donnée par <code class="varname">temp_buffers</code>. Positionner
     une valeur importante pour les sessions qui ne le nécessitent pas ne
     coûte qu'un descripteur de tampon, soit
     environ 64 octets, par incrément de <code class="varname">temp_buffers</code>. Néanmoins,
     si un tampon est réellement utilisé, 8192 autres octets sont consommés
     pour celui-ci (ou, plus généralement, <code class="symbol">BLCKSZ</code> octets).
    </p></dd><dt id="GUC-MAX-PREPARED-TRANSACTIONS"><span class="term"><code class="varname">max_prepared_transactions</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-PREPARED-TRANSACTIONS" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.2.2.5.2.1" class="indexterm"></a><p>
     Configure le nombre maximum de transactions simultanément dans
     l'état <span class="quote">« <span class="quote">préparées</span> »</span> (voir <a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>).
     Zéro, la configuration par défaut, désactive la fonctionnalité des
     transactions préparées
     Ce paramètre ne peut être configuré qu'au lancement du serveur.
    </p><p>
     Si vous ne prévoyez pas d'utiliser les transactions préparées, ce
     paramètre devrait être positionné à zéro pour éviter toute création
     accidentelle de transactions préparées. Au contraire, si vous les
     utilisez, il peut être intéressant de positionner
     <code class="varname">max_prepared_transactions</code> au minimum à au moins
     <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> pour que chaque session puisse
     avoir sa transaction préparée.
    </p><p>
     Lors de l'exécution d'un serveur en attente, vous devez configurer ce
     paramètre à la même valeur ou à une valeur plus importante que sur le
     serveur primaire. Sinon, des requêtes pourraient ne pas être autorisées
     sur le serveur en attente.
    </p></dd><dt id="GUC-WORK-MEM"><span class="term"><code class="varname">work_mem</code> (<code class="type">integer</code>)</span> <a href="#GUC-WORK-MEM" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.2.2.6.2.1" class="indexterm"></a><p>
     Indique la quantité de mémoire maximale de base à utiliser pour
     l'exécution d'une requête (tel qu'un tri ou une table de hachage) avant
     d'écrire dans des fichiers temporaires sur disque. Si cette valeur est
     indiquée sans unité, elle est considérée être en Ko. La valeur par défaut
     est de 4 Mo (<code class="literal">4MB</code>). Une requête complexe peut réaliser
     plusieurs opérations de tri ou de hachage exécutées en
     même temps, chaque opération étant autorisée à utiliser autant
     de mémoire que cette valeur indique avant de commencer à écrire
     les données dans des fichiers
     temporaires. De plus, de nombreuses sessions peuvent exécuter de telles
     opérations simultanément. La mémoire totale utilisée peut, de ce fait,
     atteindre plusieurs fois la valeur de <code class="varname">work_mem</code> ;
     il est nécessaire de garder cela à l'esprit lors du choix de cette
     valeur. Les opérations de tri sont utilisées pour <code class="literal">ORDER
      BY</code>, <code class="literal">DISTINCT</code> et les jointures de fusion. Les
     tables de hachage sont utilisées dans les jointures de hachage, les
     agrégations, les nœuds Memoize et le traitement des
     sous-requêtes <code class="literal">IN</code> fondés sur le hachage.
    </p><p>
     Les opérations basées sur le hachage sont généralement plus sensibles à
     la disponibilité de la mémoire que leur équivalent basé sur le tri. La
     mémoire disponible pour les tables de hachages est calculée en
     multipliant <code class="varname">work_mem</code> par
     <code class="varname">hash_mem_multiplier</code>. Cela rend possible pour les
     opérations de hachage d'utiliser une quantité de mémoire qui dépasse la
     quantité de base proposée par <code class="varname">work_mem</code>.
    </p></dd><dt id="GUC-HASH-MEM-MULTIPLIER"><span class="term"><code class="varname">hash_mem_multiplier</code> (<code class="type">floating point</code>)
    <a id="id-1.6.6.7.2.2.7.1.3" class="indexterm"></a>
   </span> <a href="#GUC-HASH-MEM-MULTIPLIER" class="id_link">#</a></dt><dd><p>
     Utilisé pour calculer la quantité maximale de mémoire que les opérations
     basées sur le hachage peuvent utiliser. La limite finale est déterminée
     en multipliant <code class="varname">work_mem</code> par
     <code class="varname">hash_mem_multiplier</code>. La valeur par défaut est 2.0, ce
     qui rend les opérations de hachage sujettes au double de la valeur de
     <code class="varname">work_mem</code> pour les opérations basées sur le tri.
    </p><p>
     Pensez à augmenter <code class="varname">hash_mem_multiplier</code> dans les
     environnements où l'utilisation de fichiers temporaires survient
     fréquemment, tout spécialement quand augmenter uniquement
     <code class="varname">work_mem</code> a pour résultat une pression mémoire trop
     importante (la pression mémoire prend typiquement la forme d'erreurs pour
     manque de mémoire). La configuration par défaut de 2.0 est souvent
     efficace avec des charges de travail variées. Des configurations plus
     hautes (entre 2.0 et 8.0, voire encore plus) pourraient être plus
     efficaces dans les environnements où <code class="varname">work_mem</code> a déjà
     été augmenté à 40 Moi, voire plus.
    </p></dd><dt id="GUC-MAINTENANCE-WORK-MEM"><span class="term"><code class="varname">maintenance_work_mem</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAINTENANCE-WORK-MEM" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.2.2.8.2.1" class="indexterm"></a><p>
     Indique la quantité maximale de mémoire que peuvent utiliser les
     opérations de maintenance telles que <code class="command">VACUUM</code>,
     <code class="command">CREATE INDEX</code> et <code class="command">ALTER TABLE ADD FOREIGN
      KEY</code>. Si cette valeur est indiquée sans unité, elle est
     considérée être en Ko. La valeur par défaut est de 64 Mo.
     Puisque seule une de ces opérations peut être exécutée à la fois
     dans une session et que, dans le cadre d'un fonctionnement
     normal, peu d'opérations de ce genre sont exécutées
     concurrentiellement sur une même installation, il est possible d'initialiser
     cette variable à une valeur bien plus importante que
     <code class="varname">work_mem</code>. Une grande valeur peut
     améliorer les performances des opérations VACUUM et de la
     restauration des sauvegardes.
    </p><p>
     Quand autovacuum fonctionne, un maximum de
     <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MAX-WORKERS">autovacuum_max_workers</a> fois cette quantité de
     mémoire peut être utilisée. Il convient donc de s'assurer de ne pas
     configurer la valeur par défaut de façon trop importante. Il pourrait
     être utile de contrôler ceci en configurant <a class="xref" href="runtime-config-resource.html#GUC-AUTOVACUUM-WORK-MEM">autovacuum_work_mem</a> séparément.
    </p></dd><dt id="GUC-AUTOVACUUM-WORK-MEM"><span class="term"><code class="varname">autovacuum_work_mem</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.2.2.9.1.3" class="indexterm"></a>
   </span> <a href="#GUC-AUTOVACUUM-WORK-MEM" class="id_link">#</a></dt><dd><p>
     Indique la quantité maximale de mémoire à utiliser pour chaque processus
     autovacuum worker. Si cette valeur est indiquée sans unité, elle est
     considérée être en Ko. Ce paramètre vaut -1 par défaut, indiquant que la
     valeur de <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a> doit être utilisée à
     la place. Ce paramétrage n'a pas d'effet sur le comportement de
     <code class="command">VACUUM</code> lorsqu'il est exécuté dans d'autres contextes.
     Ce paramètre peut seulement être configuré dans le fichier
     <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
     serveur.
    </p></dd><dt id="GUC-VACUUM-BUFFER-USAGE-LIMIT"><span class="term">
    <code class="varname">vacuum_buffer_usage_limit</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.2.2.10.1.3" class="indexterm"></a>
   </span> <a href="#GUC-VACUUM-BUFFER-USAGE-LIMIT" class="id_link">#</a></dt><dd><p>
     Indique la taille du <a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY" title="Stratégie d'accès aux buffers (Buffer Access Strategy">Buffer Access
     Strategy</a></em></a> utilisé par les commandes <code class="command">VACUUM</code> et
     <code class="command">ANALYZE</code>.  Un paramétrage à 0 va autoriser l'opération à
     utiliser autant de <code class="varname">shared_buffers</code> que souhaité.  Les
     tailles valides sont comprises entre <code class="literal">128 kB</code> et
     <code class="literal">16 GB</code>.  Si la taille spécifiée dépasse 1/8 de la taille
     de <code class="varname">shared_buffers</code>, la taille sera plafonnée
     silencieusement à cette valeur.  La valeur par défaut est <code class="literal">2
     MB</code>.  Si cette valeur est indiquée sans unité, elle sera
     considérée comme étant des kilo-octets. Ce paramètre peut être modifié à
     tout instant.  Il peut être surchargé pour <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> et
     <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a> en spécifiant l'option
     <code class="option">BUFFER_USAGE_LIMIT</code>.  Un paramétrage plus élevé permet aux
     commandes <code class="command">VACUUM</code> et <code class="command">ANALYZE</code> de
     s'exécuter plus rapidement, cependant, avoir une valeur trop élevée peut
     entrainer l'éviction d'autres blocs utiles de la mémoire partagée.
    </p></dd><dt id="GUC-LOGICAL-DECODING-WORK-MEM"><span class="term"><code class="varname">logical_decoding_work_mem</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.2.2.11.1.3" class="indexterm"></a>
   </span> <a href="#GUC-LOGICAL-DECODING-WORK-MEM" class="id_link">#</a></dt><dd><p>
     Indique la quantité de mémoire à utiliser pour le décodage logique, avant
     que certaines données décodées ne soient écrites sur les disques locaux.
     Ceci limite la quantité de mémoire utilisée par la réplication logique en
     flux. Elle vaut par défaut 64 Mo (<code class="literal">64MB</code>). Comme chaque
     connexion de réplication utilise un seul tampon de cette taille et qu'une
     installation ne peut avoir normalement beaucoup de connexions simultanées
     de ce type (étant donné qu'elles sont limitées par
     <code class="varname">max_wal_senders</code>), il est plus sûr de configurer cette
     valeur bien plus haute que <code class="varname">work_mem</code>, réduisant la
     quantité de données décodées écrites sur disque.
    </p></dd><dt id="GUC-COMMIT-TIMESTAMP-BUFFERS"><span class="term"><code class="varname">commit_timestamp_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.12.1.3" class="indexterm"></a>
   </span> <a href="#GUC-COMMIT-TIMESTAMP-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire à utiliser pour le cache du contenu de
     <code class="literal">pg_commit_ts</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">0</code>, ce qui réclame de
     <code class="varname">shared_buffers</code>/512 à 1024 blocs, mais pas moins de 16
     blocs. Ce paramètre peut seulement être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-MULTIXACT-MEMBER-BUFFERS"><span class="term"><code class="varname">multixact_member_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.13.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MULTIXACT-MEMBER-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire partagée à utiliser pour le cache du contenu
     de <code class="literal">pg_multixact/members</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">32</code>. Ce paramètre peut seulement
     être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-MULTIXACT-OFFSET-BUFFERS"><span class="term"><code class="varname">multixact_offset_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.14.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MULTIXACT-OFFSET-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire partagée à utiliser pour le cache du contenu
     de <code class="literal">pg_multixact/offsets</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">16</code>. Ce paramètre peut seulement
     être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-NOTIFY-BUFFERS"><span class="term"><code class="varname">notify_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.15.1.3" class="indexterm"></a>
   </span> <a href="#GUC-NOTIFY-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire partagée à utiliser pour le cache du contenu
     de <code class="literal">pg_notify</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">16</code>. Ce paramètre peut seulement
     être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-SERIALIZABLE-BUFFERS"><span class="term"><code class="varname">serializable_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.16.1.3" class="indexterm"></a>
   </span> <a href="#GUC-SERIALIZABLE-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire partagée à utiliser pour le cache du contenu
     de <code class="literal">pg_serial</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">32</code>. Ce paramètre peut seulement
     être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-SUBTRANSACTION-BUFFERS"><span class="term"><code class="varname">subtransaction_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.17.1.3" class="indexterm"></a>
   </span> <a href="#GUC-SUBTRANSACTION-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire partagée à utiliser pour le cache du contenu
     de <code class="literal">pg_subtrans</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">0</code>, ce qui réclame de
     <code class="varname">shared_buffers</code>/512 à 1024 blocs, mais pas moins de 16
     blocs. Ce paramètre peut seulement être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-TRANSACTION-BUFFERS"><span class="term"><code class="varname">transaction_buffers</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.18.1.3" class="indexterm"></a>
   </span> <a href="#GUC-TRANSACTION-BUFFERS" class="id_link">#</a></dt><dd><p>
     Précise la quantité de mémoire partagée à utiliser pour le cache du contenu
     de <code class="literal">pg_xact</code> (voir
     <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 66.1. Contenu de PGDATA">Tableau 66.1</a>).
     Si cette valeur est indiquée sans unité, elle est prise pour un nombre de
     blocs, autrement dit <code class="symbol">BLCKSZ</code> octets, soit typiquement 8 Ko.
     La valeur par défaut est <code class="literal">0</code>, ce qui réclame de
     <code class="varname">shared_buffers</code>/512 à 1024 blocs, mais pas moins de 16
     blocs. Ce paramètre peut seulement être configuré au démarrage du serveur.
    </p></dd><dt id="GUC-MAX-STACK-DEPTH"><span class="term"><code class="varname">max_stack_depth</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-STACK-DEPTH" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.2.2.19.2.1" class="indexterm"></a><p>
     Indique la profondeur maximale de la pile d'exécution du serveur. La
     configuration idéale pour ce paramètre est la limite réelle de la pile
     assurée par le noyau (configurée par <code class="literal">ulimit -s</code> ou
     équivalent local) à laquelle est soustraite une marge de sécurité d'un Mo
     environ. La marge de sécurité est nécessaire parce que la profondeur de la
     pile n'est pas vérifiée dans chaque routine du serveur mais uniquement dans
     les routines clés potentiellement récursives. Si cette valeur est indiquée
     sans unité, elle est considérée être en Ko. Le paramétrage par défaut est
     de 2 Mo, valeur faible qui implique peu de risques.  Néanmoins, elle
     peut s'avérer trop petite pour autoriser l'exécution de fonctions
     complexes. Seuls les superutilisateurs et les utilisateurs disposant des
     droits <code class="literal">SET</code> appropriés peuvent modifier ce paramètre.
    </p><p>
     Configurer ce paramètre à une valeur plus importante que la limite
     réelle du noyau signifie qu'une fonction récursive peut
     occasionner un arrêt brutal d'un processus serveur particulier.
     Sur les plateformes où
     <span class="productname">PostgreSQL</span> peut déterminer la limite du
     noyau, il interdit de positionner cette variable à une valeur
     inadéquate. Néanmoins, toutes les plateformes ne fournissent pas
     cette information, et une grande attention doit être portée au
     choix de cette valeur.
    </p></dd><dt id="GUC-SHARED-MEMORY-TYPE"><span class="term"><code class="varname">shared_memory_type</code> (<code class="type">enum</code>)
    <a id="id-1.6.6.7.2.2.20.1.3" class="indexterm"></a>
   </span> <a href="#GUC-SHARED-MEMORY-TYPE" class="id_link">#</a></dt><dd><p>
     Indique l'implémentation de mémoire partagée que le serveur doit utiliser
     pour la principale région de mémoire partagée contenant le cache disque
     de <span class="productname">PostgreSQL</span> et d'autres données partagées.
     Les valeurs possibles sont <code class="literal">mmap</code> (pour la mémoire
     partagée anonyme allouée en utilisant <code class="function">mmap</code>),
     <code class="literal">sysv</code> (pour la mémoire partagée System V allouée via
     <code class="function">shmget</code>) et <code class="literal">windows</code> (pour la
     mémoire partagée Windows). Toutes les valeurs ne sont pas forcément
     supportées sur toutes les plateformes ; la première option supportée
     est la valeur par défaut pour cette plateforme. L'utilisation de l'option
     <code class="literal">sysv</code>, qui n'est pas la valeur par défaut quelque soit
     la plateforme, est généralement non conseillée car elle nécessite
     habituellement une configuration du noyau différente de la configuration
     par défaut pour permettre de grosses allocations (voir <a class="xref" href="kernel-resources.html#SYSVIPC" title="18.4.1. Mémoire partagée et sémaphore">Section 18.4.1</a>). Ce paramètre est seulement configurable au démarrage
     du serveur.
    </p></dd><dt id="GUC-DYNAMIC-SHARED-MEMORY-TYPE"><span class="term"><code class="varname">dynamic_shared_memory_type</code> (<code class="type">enum</code>)
    <a id="id-1.6.6.7.2.2.21.1.3" class="indexterm"></a>
   </span> <a href="#GUC-DYNAMIC-SHARED-MEMORY-TYPE" class="id_link">#</a></dt><dd><p>
     Indique l'implémentation de mémoire partagée dynamique que le serveur
     doit utiliser. Les valeurs possibles sont <code class="literal">posix</code> (pour
     la mémoire partagée POSIX allouée en utilisant <code class="literal">shm_open</code>),
     <code class="literal">sysv</code> (pour la mémoire partagée System V allouée en*
     utilisant <code class="literal">shmget</code>), <code class="literal">windows</code> (pour la
     mémoire partagée Windows), <code class="literal">mmap</code> (pour simuler la mémoire
     partagée en utilisant les fichiers de mémoire enregistrés dans le
     répertoire des données). Toutes les valeurs ne sont pas forcément supportées
     sur toutes les plateformes ; la première option supportée est la
     valeur par défaut pour cette plateforme. L'utilisation de l'option
     <code class="literal">mmap</code>, qui n'est la valeur par défaut d'aucune plateforme,
     est généralement déconseillée car le système d'exploitation pourrait écrire
     des pages modifiées sur disque de manière répétée, augmentant la charge
     disque du système. Néanmoins, cela peut se révéler utile pour débugger, quand
     le répertoire <code class="literal">pg_dynshmem</code> est stocké dans un disque RAM ou
     quand les autres options de mémoire partagée ne sont pas disponibles.
     Ce paramètre est seulement configurable au démarrage du serveur.
    </p></dd><dt id="GUC-MIN-DYNAMIC-SHARED-MEMORY"><span class="term"><code class="varname">min_dynamic_shared_memory</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.2.2.22.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MIN-DYNAMIC-SHARED-MEMORY" class="id_link">#</a></dt><dd><p>
     Indique la quantité de mémoire qui doit être allouée au démarrage du
     serveur pour l'execution en parallèle de requêtes. Quand cette partie de
     la mémoire est insuffisante pour les requêtes concurrentes, de nouvelles
     requêtes parallèles essayent d'allouer temporairement plus de mémoire
     partagée en utilisant la méthode configurée avec
     <code class="varname">dynamic_shared_memory_type</code>, ce qui peut être plus
     lent à cause de la consommation de ressources de la gestion de la
     mémoire. La mémoire allouée au démarrage avec
     <code class="varname">min_dynamic_shared_memory</code> est affectée par le
     paramètre <code class="varname">huge_pages</code> au niveau du système
     d'exploitation lorsque c'est supporté et peut bénéficier de plus grandes
     pages sur les systèmes d'exploitation où c'est géré automatiquement. La
     valeur par défaut est <code class="literal">0</code> (aucune).
    </p></dd><dt id="GUC-FILE-EXTEND-METHOD"><span class="term"><code class="varname">file_extend_method</code> (<code class="type">enum</code>)
   <a id="id-1.6.6.7.2.2.23.1.3" class="indexterm"></a>
   </span> <a href="#GUC-FILE-EXTEND-METHOD" class="id_link">#</a></dt><dd><p>
     Indique la méthode utilisée pour étendre les fichiers de données lors
     d'opérations de masse telles que <code class="command">COPY</code>. La première
     option disponible est utilisée comme valeur par défaut, suivant le
     système d'exploitation :
     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
         <code class="literal">posix_fallocate</code> (Unix) utilise l'interface standard
         POSIX pour allouer de l'espace disque, mais elle n'existe pas sur
         certains systèmes. Si elle est présente mais que le système de fichiers
         sous-jacent ne l'accepte pas, cette option utilise silencieusement
         <code class="literal">write_zeros</code>. Les versions actuelles de BTRFS sont
         connues pour désactiver la compression quand cette option est utilisée.
         C'est la valeur par défaut sur les systèmes qui ont cette fonction.
        </p></li><li class="listitem"><p>
         <code class="literal">write_zeros</code> étend les fichiers en écrivant des blocs
         de zéro octet. C'est la valeur par défaut sur les systèmes qui n'ont
         pas la fonction <code class="function">posix_fallocate</code>.
       </p></li></ul></div><p>
     La méthode <code class="literal">write_zeros</code> est toujours utilisée quand les
     fichiers de données sont étendues par huit blocs ou moins.
    </p></dd></dl></div></div>

### 19\.4\.2\. Disque { id="RUNTIME-CONFIG-RESOURCE-DISK" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-TEMP-FILE-LIMIT"><span class="term"><code class="varname">temp_file_limit</code> (<code class="type">integer</code>)</span> <a href="#GUC-TEMP-FILE-LIMIT" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.3.2.1.2.1" class="indexterm"></a><p>
     Spécifie la quantité maximale d'espace disque qu'un processus peut
     utiliser pour les fichiers temporaires, comme par exemple ceux
     utilisés pour les tris et hachages, ou le fichier de stockage pour
     un curseur détenu. Une transaction tentant de dépasser cette limite
     sera annulée. La valeur a pour unité le ko. La valeur spéciale
     <code class="literal">-1</code> (valeur par défaut) signifie sans limite. Seuls
     les superutilisateurs et les utilisateurs disposant des droits
     <code class="literal">SET</code> appropriés peuvent modifier cette configuration.
    </p><p>
     Ce paramètre contraint l'espace total utilisé à tout instant par tous
     les fichiers temporaires utilisés pour un processus
     <span class="productname">PostgreSQL</span> donnée. Il doit être noté que
     l'espace disque utilisé pour les tables temporaires explicites, à
     l'opposé des fichiers temporaires utilisés implicitement pour
     l'exécution des requêtes, n'est <span class="emphasis"><em>pas</em></span> pris en
     compte pour cette limite.
    </p></dd><dt id="GUC-FILE-COPY-METHOD"><span class="term"><code class="varname">file_copy_method</code> (<code class="type">enum</code>)
   <a id="id-1.6.6.7.3.2.2.1.3" class="indexterm"></a>
   </span> <a href="#GUC-FILE-COPY-METHOD" class="id_link">#</a></dt><dd><p>
     Spécifie la méthode utilisée pour copier des fichiers. Les valeurs possibles
     sont <code class="literal">COPY</code> (la valeur par défaut) et
     <code class="literal">CLONE</code> (si le support au niveau système est disponible).
    </p><p>
     Ce paramètre affecte :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <code class="literal"><code class="command">CREATE DATABASE ... STRATEGY=FILE_COPY</code></code>
     </p></li><li class="listitem"><p>
      <code class="command">ALTER DATABASE ... SET TABLESPACE ...</code>
     </p></li></ul></div><p>
     <code class="literal">CLONE</code> utilise les appels systèmes
     <code class="function">copy_file_range()</code> (Linux, FreeBSD) ou
     <code class="function">copyfile</code> (macOS), donnant au noyau l'opportunité de
     partager les blocs disques ou de donner ce travail aux couches basses sur
     certains systèmes de fichiers.
    </p></dd><dt id="GUC-MAX-NOTIFY-QUEUE-PAGES"><span class="term"><code class="varname">max_notify_queue_pages</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.7.3.2.3.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MAX-NOTIFY-QUEUE-PAGES" class="id_link">#</a></dt><dd><p>
     Précise la quantité maximale de blocs alloués pour la queue
     <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a> / <a class="xref" href="sql-listen.html" title="LISTEN"><span class="refentrytitle">LISTEN</span></a>. La valeur par
     défaut est 1048576. Pour des blocs de 8 Ko, cela permet de consommer
     jusqu'à 8 Go d'espace disque. Ce paramètre peut seulement être configuré
     au démarrage du serveur.
    </p></dd></dl></div></div>

### 19\.4\.3\. Usage des ressources du noyau { id="RUNTIME-CONFIG-RESOURCE-KERNEL" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-MAX-FILES-PER-PROCESS"><span class="term"><code class="varname">max_files_per_process</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-FILES-PER-PROCESS" class="id_link">#</a></dt><dd><a id="id-1.6.6.7.4.2.1.2.1" class="indexterm"></a><p>
     Configure le nombre maximum de fichiers ouverts que chaque processus
     serveur se voit autoriser à ouvrir simultanément ; les fichiers déjà
     ouverts par postmaster ne sont pas comptés pour cette limite. La valeur
     par défaut est de mille fichiers.
    </p><p>
     Si le noyau assure une limite par processus, il n'est pas nécessaire de
     s'intéresser à ce paramètre. Toutefois, sur certaines plateformes
     (notamment les systèmes BSD) le noyau autorise les processus
     individuels à ouvrir plus de fichiers que le système ne peut
     effectivement en supporter lorsqu'un grand nombre de processus
     essayent tous d'ouvrir ce nombre de fichiers. Si le message
     <span class="quote">« <span class="quote">Too many open files</span> »</span> (<span class="quote">« <span class="quote">Trop de fichiers
      ouverts</span> »</span>) apparaît, il faut essayer de
     réduire ce paramètre. Ce paramètre ne peut être configuré qu'au
     lancement du serveur.
    </p></dd></dl></div></div>

### 19\.4\.4\. Background Writer { id="RUNTIME-CONFIG-RESOURCE-BACKGROUND-WRITER" }

<div class="pgContent"><p>
      Il existe un processus serveur séparé appelé le <em class="firstterm">background
      writer</em> (processus d'écriture en tâche de fond), dont la
      fonction est d'écrire les blocs modifiés (<span class="quote">« <span class="quote">dirty</span> »</span>) du cache
      disque de PostgreSQL. Quand le nombre de blocs non modifiés semble
      insuffisant, le <code class="literal">background writer</code> écrit quelques blocs
      modifiés dans le système de fichiers et les marque comme propre. Ceci
      réduit la probabilité que les processus serveur gérant les requêtes des
      utilisateurs se trouvent dans l'incapacité de trouver des blocs propres et
      doivent écrire eux-même quelques blocs modifiés. Néanmoins, le
      <code class="literal">background writer</code> augmente la charge globale des
      entrées/sorties disque parce qu'un bloc fréquemment mis à jour ne serait
      écrit qu'une fois par checkpoint, le <code class="literal">background writer</code>
      pourrait l'écrire plusieurs fois dans le même intervalle. Les paramètres
      discutés dans cette sous-section peuvent être utilisés pour configurer
      finement le comportement de ce processus pour les besoins du serveur.
     </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-BGWRITER-DELAY"><span class="term"><code class="varname">bgwriter_delay</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.5.3.1.1.3" class="indexterm"></a>
       </span> <a href="#GUC-BGWRITER-DELAY" class="id_link">#</a></dt><dd><p>
         Précise le délai de réveil du processus <code class="literal">background
         writer</code>. À chaque réveil, le processus écrit un certain nombre
         de blocs modifiés (nombre contrôlable par les paramètres qui suivent).
         Il dort ensuite pendant un délai configuré avec le paramètre
         <code class="varname">bgwriter_delay</code>, puis recommence. Quand il n'y a plus
         de blocs modifiés dans le cache disque de PostreSQL, il entre dans une
         phase de sommeil profond, qui ne dépend pas de la valeur de
         <code class="varname">bgwriter_delay</code>. Si la valeur de ce paramètre n'a pas
         d'unité, la valeur est prise pour des millisecondes. La valeur par
         défaut est de 200 millisecondes (<code class="literal">200ms</code>). Notez que
         sur certains systèmes, la résolution effective du délai
         d'endormissement est de 10 millisecondes ; une configuration de
         <code class="varname">bgwriter_delay</code> à une valeur qui n'est pas un
         multiple de 10 pourrait avoir le même résultat qu'une configuration à
         la dizaine supérieure. Ce paramètre peut seulement être configuré dans
         le fichier <code class="filename">postgresql.conf</code> ou sur la ligne de
         commande du serveur.
        </p></dd><dt id="GUC-BGWRITER-LRU-MAXPAGES"><span class="term"><code class="varname">bgwriter_lru_maxpages</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.5.3.2.1.3" class="indexterm"></a>
       </span> <a href="#GUC-BGWRITER-LRU-MAXPAGES" class="id_link">#</a></dt><dd><p>
         À chaque réveil, ce nombre maximum de blocs sera écrit par le processus
         <code class="literal">background writer</code>. Configurer ce paramètre à zéro
         désactive l'écriture en tâche de fond. (Notez que les checkpoints, qui
         sont gérés par un processus auxiliaire séparé, ne sont pas affectés.)
         La valeur par défaut est de 100 blocs. Ce paramètre peut seulement
         être configuré dans le fichier <code class="filename">postgresql.conf</code> ou
         sur la ligne de commande du serveur.
        </p></dd><dt id="GUC-BGWRITER-LRU-MULTIPLIER"><span class="term"><code class="varname">bgwriter_lru_multiplier</code> (<code class="type">floating point</code>)
       <a id="id-1.6.6.7.5.3.3.1.3" class="indexterm"></a>
       </span> <a href="#GUC-BGWRITER-LRU-MULTIPLIER" class="id_link">#</a></dt><dd><p>
         Le nombre de blocs modifiés écrits à chaque réveil est basé sur le
         nombre de nouveaux blocs qui ont été nécessaires aux processus serveur
         durant les réveils récents. Le besoin récent moyen est multiplié par
         <code class="varname">bgwriter_lru_multiplier</code> pour arriver à une estimation
         du nombre de blocs qui seront nécessaire jusqu'au prochain réveil. Les
         blocs modifiés sont écrits jusqu'à ce qu'il y ait de disponible ce
         nombre de blocs propres, réutilisables. (Néanmoins, pas plus de
         <code class="varname">bgwriter_lru_maxpages</code> ne seront écrits par réveil.)
         De ce fait, une configuration à 1.0 représente une politique d'écriture
         au minimum, correspondant à exactement le nombre de blocs supposés
         nécessaires. Des valeurs plus importantes fournissent une marge contre
         les pics de demande alors que des valeurs plus basses vont
         intentionnellement forcer les processus serveur à réaliser des
         écritures. La valeur par défaut est 2.0. Ce paramètre peut seulement
         être configuré dans le fichier <code class="filename">postgresql.conf</code> ou
         sur la ligne de commande du serveur.
        </p></dd><dt id="GUC-BGWRITER-FLUSH-AFTER"><span class="term"><code class="varname">bgwriter_flush_after</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.5.3.4.1.3" class="indexterm"></a>
       </span> <a href="#GUC-BGWRITER-FLUSH-AFTER" class="id_link">#</a></dt><dd><p>
         Quand plus de cette quantité de données a été écrit par le processus
         <code class="literal">background writer</code>, essaie de forcer le système
         d'exploitation à vider son cache sur disque. Faire cela limite la
         quantité de données modifiées dans le cache du système d'exploitation,
         réduisant la probabilité de blocage quand un <code class="function">fsync</code>
         est lancé à la fin d'un checkpoint ou quand le système d'exploitation
         écrit les données dans de gros batchs en tâche de fond. Souvent, cela
         résultera en une latence fortement réduite des transactions, mais il
         existe aussi certains, tout spécialement avec les charges de travail
         plus importantes que <a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a>, mais plus
         petite que le cache du système d'exploitation, où les performances
         pourraient être dégradées. Ce paramètre peut n'avoir aucun effet sur
         certaines plateformes. Si cette valeur est indiquée sans unité, elle
         est considérée comme un nombre de blocs (un bloc fait
         <code class="symbol">BLCKSZ</code> octets, typiquement 8 Ko). L'intervalle
         valide est entre <code class="literal">0</code>, qui désactive le vidage forcé,
         et <code class="literal">2MB</code>. La valeur par défaut est
         <code class="literal">512kB</code> sur Linux, <code class="literal">0</code> ailleurs. (Si
         <code class="symbol">BLCKSZ</code> ne vaut pas 8 Ko, les valeurs par défaut
         et maximale augmentent proportionnellement.) Ce paramètre peut
         seulement être configuré dans le fichier
         <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
         serveur.
        </p></dd></dl></div><p>
      Des valeurs plus petites de <code class="varname">bgwriter_lru_maxpages</code> et
      <code class="varname">bgwriter_lru_multiplier</code> réduisent la charge
      supplémentaire d'entrées/sorties disque causée par le processus
      <code class="literal">background writer</code>, mais rend plus probable le fait que
      les processus serveurs devront déclencher eux-mêmes des écritures,
      ajoutant ainsi une latence aux requêtes qu'ils traitaient.
     </p></div>

### 19\.4\.5\. I/O { id="RUNTIME-CONFIG-RESOURCE-IO" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-BACKEND-FLUSH-AFTER"><span class="term"><code class="varname">backend_flush_after</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.1.1.3" class="indexterm"></a>
       </span> <a href="#GUC-BACKEND-FLUSH-AFTER" class="id_link">#</a></dt><dd><p>
         Quand plus de cette quantité de données a été écrit par un seul
         processus serveur, essaie de forcer le système
         d'exploitation à vider son cache sur disque. Faire cela limite la
         quantité de données modifiées dans le cache du système d'exploitation,
         réduisant la probabilité de blocage quand un <code class="function">fsync</code>
         est lancé à la fin d'un checkpoint ou quand le système d'exploitation
         écrit les données dans de gros batchs en tâche de fond. Souvent, cela
         résultera en une latence fortement réduite des transactions, mais il
         existe aussi certains, tout spécialement avec les charges de travail
         plus importantes que <a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a>, mais plus
         petite que le cache du système d'exploitation, où les performances
         pourraient être dégradées. Ce paramètre peut n'avoir aucun effet sur
         certaines plateformes. Si cette valeur est indiquée sans unité, elle
         est considérée comme un nombre de blocs (un bloc fait
         <code class="symbol">BLCKSZ</code> octets, typiquement 8 Ko). L'intervalle
         valide est entre <code class="literal">0</code>, qui désactive le vidage forcé,
         et <code class="literal">2MB</code>. La valeur par défaut est
         <code class="literal">512kB</code> sur Linux, <code class="literal">0</code> ailleurs. (Si
         <code class="symbol">BLCKSZ</code> ne vaut pas 8 Ko, les valeurs par défaut
         et maximale augmentent proportionnellement.)
        </p></dd><dt id="GUC-EFFECTIVE-IO-CONCURRENCY"><span class="term"><code class="varname">effective_io_concurrency</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.2.1.3" class="indexterm"></a>
       </span> <a href="#GUC-EFFECTIVE-IO-CONCURRENCY" class="id_link">#</a></dt><dd><p>
         Configure le nombre d'opérations d'entrées/sorties disques concurrentes
         que <span class="productname">PostgreSQL</span> s'attend à voir exécuter
         simultanément. Augmenter cette valeur va accroître le nombre
         d'opérations d'entrées/sorties disques qu'une session
         <span class="productname">PostgreSQL</span> individuelle essaie de lancer en
         parallèle. L'intervalle autorisée va de <code class="literal">1</code> à
         <code class="literal">1000</code>, ou <code class="literal">0</code> pour désactiver
         l'envoi de demandes asynchrones d'entrées/sorties disques. La valeur
         par défaut est <code class="literal">16</code>.
        </p><p>
         Les valeurs hautes auront le plus d'impact sur des stockages dont la
         latence est haute (et donc où les demandes produisent sinon des
         blocages dans les accès au disque), ainsi que sur des périphériques
         dont l'IOPS est élevé. Des valeurs inutilement hautes augmenteront les
         latences sur les entrées/sorties disques pour toutes les demandes du
         système.
        </p><p>
         Sur les systèmes acceptant les demandes de lectures en avance,
         <code class="varname">effective_io_concurrency</code> contrôle aussi la distance
         du <span class="foreignphrase"><em class="foreignphrase">prefetch</em></span>.
        </p><p>
         Cette valeur peut être surchargée pour les tables d'un tablespace
         particulier avec le paramètre du même nom (voir <a class="xref" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="refentrytitle">ALTER TABLESPACE</span></a>).
        </p></dd><dt id="GUC-MAINTENANCE-IO-CONCURRENCY"><span class="term"><code class="varname">maintenance_io_concurrency</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.3.1.3" class="indexterm"></a>
       </span> <a href="#GUC-MAINTENANCE-IO-CONCURRENCY" class="id_link">#</a></dt><dd><p>
         Similaire à <code class="varname">effective_io_concurrency</code>, mais utilisé
         pour le travail de maintenance fait au nom de plusieurs autres sessions
         clients.
        </p><p>
         La valeur par défaut est <code class="literal">16</code>. Cette valeur peut être
         surchargée pour les tables d'un tablespace particulier avec le
         paramètre du même nom (voir <a class="xref" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="refentrytitle">ALTER TABLESPACE</span></a>).
        </p></dd><dt id="GUC-IO-MAX-COMBINE-LIMIT"><span class="term"><code class="varname">io_max_combine_limit</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.4.1.3" class="indexterm"></a>
       </span> <a href="#GUC-IO-MAX-COMBINE-LIMIT" class="id_link">#</a></dt><dd><p>
         Contrôle la plus grande taille d'entrée/sorties disque dans les
         opérations qui combinent les entrées/sorties disques, et limite
         silencieusement le paramètre <code class="varname">io_combine_limit</code>
         configurable par un utilisateur. Ce paramètre peut seulement être
         configuré au démarrage du serveur. La taille maximale possible dépend
         du système d'exploitation et de la taille d'un bloc, mais il est
         typiquement de 1 Mo sur Unix et de 128 Ko sur Windows. La
         valeur par défaut est 128 Ko.
        </p></dd><dt id="GUC-IO-COMBINE-LIMIT"><span class="term"><code class="varname">io_combine_limit</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.5.1.3" class="indexterm"></a>
       </span> <a href="#GUC-IO-COMBINE-LIMIT" class="id_link">#</a></dt><dd><p>
         Contrôle la plus grande taille des opérations d'entrées/sorties disques
         pour les opérations qui se combinent. Si configuré à une valeur plus
         haute que le paramètre <code class="varname">io_max_combine_limit</code>, la
         valeur la plus basse sera utilisée silencieusement à la place, donc
         les deux pourraient avoir besoin d'être augmentés pour accroître la
         taille des entrées/sorties disques. Si cette valeur est indiquée sans
         unité, il s'agit d'un nombre de blocs de <code class="symbol">BLCKSZ</code>
         octets, typiquement 8 Ko. La taille maximale possible
         dépend du système d'exploitation et de la taille d'un bloc, mais il
         est typiquement de 1 Mo sur Unix et de 128 Ko sur Windows.
         La valeur par défaut est 128 Ko.
        </p></dd><dt id="GUC-IO-MAX-CONCURRENCY"><span class="term"><code class="varname">io_max_concurrency</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.6.1.3" class="indexterm"></a>
       </span> <a href="#GUC-IO-MAX-CONCURRENCY" class="id_link">#</a></dt><dd><p>
         Contrôle le nombre maximum d'opérations d'entrées/sorties disques qu'un
         processus peut exécuter simultanément.
        </p><p>
         La configuration par défaut de <code class="literal">-1</code> sélectionne un
         nombre basé sur <a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a> et sur le
         nombre maximum de processus (<a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a>,
         <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-WORKER-SLOTS">autovacuum_worker_slots</a>, <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a> et <a class="xref" href="runtime-config-replication.html#GUC-MAX-WAL-SENDERS">max_wal_senders</a>), mais jamais plus de
         <code class="literal">64</code>.
        </p><p>
         Ce paramètre peut seulement être configuré au démarrage du serveur.
        </p></dd><dt id="GUC-IO-METHOD"><span class="term"><code class="varname">io_method</code> (<code class="type">enum</code>)
       <a id="id-1.6.6.7.6.2.7.1.3" class="indexterm"></a>
       </span> <a href="#GUC-IO-METHOD" class="id_link">#</a></dt><dd><p>
         Sélectionne la méthode pour exécuter des entrées/sorties disques
         asynchrones. Les valeurs possibles sont :
         </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
            <code class="literal">worker</code> (exécute des entrées/sorties disques
            asynchrones en utilisant des processus auxiliaires)
           </p></li><li class="listitem"><p>
            <code class="literal">io_uring</code> (exécute des entrées/sorties disques
            asynchrones en utilisant io_uring, nécessite une compilation avec
            <a class="link" href="install-make.html#CONFIGURE-OPTION-WITH-LIBURING"><code class="option">--with-liburing</code></a> /
            <a class="link" href="install-meson.html#CONFIGURE-WITH-LIBURING-MESON"><code class="option">-Dliburing</code></a>)
           </p></li><li class="listitem"><p>
            <code class="literal">sync</code> (exécute les entrées/sorties éligibles à
            l'asynchrone en synchrone)
           </p></li></ul></div><p>
         La valeur par défaut est <code class="literal">worker</code>.
        </p><p>
         Ce paramètre peut seulement être configuré au démarrage.
        </p></dd><dt id="GUC-IO-WORKERS"><span class="term"><code class="varname">io_workers</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.7.6.2.8.1.3" class="indexterm"></a>
       </span> <a href="#GUC-IO-WORKERS" class="id_link">#</a></dt><dd><p>
         Sélectionne le nombre de processus auxiliaires pour les entrées/sorties
         disques. La valeur par défaut est 3. Ce paramètre peut seulement être
         configuré dans le fichier <code class="filename">postgresql.conf</code> ou sur
         la ligne de commande du serveur.
        </p><p>
         Ce paramètre n'est pris en compte que si <a class="xref" href="runtime-config-resource.html#GUC-IO-METHOD">io_method</a>
         est configuré à <code class="literal">worker</code>.
        </p></dd></dl></div></div>

### 19\.4\.6\. Processus workers { id="RUNTIME-CONFIG-RESOURCE-WORKER-PROCESSES" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-MAX-WORKER-PROCESSES"><span class="term"><code class="varname">max_worker_processes</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.7.2.1.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MAX-WORKER-PROCESSES" class="id_link">#</a></dt><dd><p>
     Configure le nombre maximum de background workers acceptés par le
     système. Ce paramètre n'est configurable qu'au démarrage du serveur. La
     valeur par défaut est 8.
    </p><p>
     S'il s'agit de la configuration d'un serveur secondaire, vous devez
     configurer ce paramètre à une valeur supérieure ou égale à celui du
     serveur primaire. Dans le cas contraire, il ne sera pas possible d'exécuter
     des requêtes sur le serveur secondaire.
    </p></dd><dt id="GUC-MAX-PARALLEL-WORKERS-PER-GATHER"><span class="term"><code class="varname">max_parallel_workers_per_gather</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.7.2.2.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MAX-PARALLEL-WORKERS-PER-GATHER" class="id_link">#</a></dt><dd><p>
     Configure le nombre maximum de processus parallèles pouvant être lancé
     par un seul nœud <code class="literal">Gather</code> ou <code class="literal">Gather
      Merge</code>. Les processus parallèles sont pris dans l'ensemble de
     processus établi par <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>, limité par
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS">max_parallel_workers</a>. Notez que le nombre demandé de
     processus parallèles pourrait ne pas être disponible à l'exécution. Si
     cela survient, le plan s'exécutera avec moins de processus qu'attendu, ce
     qui pourrait être inefficace. La valeur par défaut est 2. Positionner
     cette valeur à 0 désactive l'exécution parallélisée de requête.
    </p><p>
     Notez que les requêtes parallélisées peuvent consommer considérablement
     plus de ressources que des requêtes non parallélisées parce que chaque
     processus parallèle est un processus totalement séparé qui a en gros le
     même impact sur le système qu'une session utilisateur supplémentaire.
     Ceci doit être pris en considération lors du choix d'une valeur pour ce
     paramètre, ainsi que lors de la configuration d'autres paramètres qui
     contrôlent l'utilisation des ressources, comme par exemple <a class="xref" href="runtime-config-resource.html#GUC-WORK-MEM">work_mem</a>. Les limites de ressources comme
     <code class="varname">work_mem</code> sont appliquées individuellement pour chaque
     processus, ce qui signifie que l'utilisation totale pourrait être bien
     plus importante que pour un seul processus. Par exemple, une requête
     parallélisée utilisant quatre processus pourrait utiliser jusqu'à cinq
     fois plus de CPU, de mémoire, de bande passante disque, et ainsi de suite
     qu'une requête non parallélisée.
    </p><p>
     Pour plus d'informations sur les requêtes parallélisées, voir <a class="xref" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées">Chapitre 15</a>.
    </p></dd><dt id="GUC-MAX-PARALLEL-MAINTENANCE-WORKERS"><span class="term"><code class="varname">max_parallel_maintenance_workers</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.7.2.3.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MAX-PARALLEL-MAINTENANCE-WORKERS" class="id_link">#</a></dt><dd><p>
     Indique le nombre maximum de workers parallèles qu'une commande utilitaire
     peut démarrer. Actuellement, les commandes utilitaires qui supportent
     les workers parallèles est <code class="command">CREATE INDEX</code> pour la création
     d'un index B-tree, GIN ou BRIN, et <code class="command">VACUUM</code> sans l'option
     <code class="literal">FULL</code>. Les workers parallèles sont déduits du
     pool de processus défini par <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>,
     dans la limite de <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS">max_parallel_workers</a>. Notez que le
     nombre de workers demandé peut ne pas être disponible lors de l'exécution.
     Si cela arrive, l'opération utilitaire fonctionnera avec moins de workers
     qu'attendu. Le défaut est de 2. Passer cette valeur à 0 désactive
     l'utilisation des workers parallèles par les commandes utilitaires.
    </p><p>
     Notez que les commandes utilitaires parallélisées ne devraient pas consommer
     beaucoup plus de mémoire que leur équivalent non parallélisé. Cette stratégie
     diffère de celle adoptée pour les requêtes parallélisées, où les limites
     de ressources s'appliquent généralement par processus (worker).
     Les commandes utilitaires parallélisées traitent la limite de ressource
     <code class="varname">maintenance_work_mem</code> comme une limite à appliquer à la
     commande entière, sans considération du nombre de workers parallèles.
     Cependant, les commandes utilitaires parallélisées peuvent consommer
     nettement plus de CPU et de bande passante.
    </p></dd><dt id="GUC-MAX-PARALLEL-WORKERS"><span class="term"><code class="varname">max_parallel_workers</code> (<code class="type">integer</code>)
    <a id="id-1.6.6.7.7.2.4.1.3" class="indexterm"></a>
   </span> <a href="#GUC-MAX-PARALLEL-WORKERS" class="id_link">#</a></dt><dd><p>
     Positionne le nombre maximum de workers que l'instance peut supporter pour
     le besoin des requêtes parallèles.  La valeur par défaut est 8.  Lorsque
     cette valeur est augmentée ou diminuée, pensez également à modifier
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-MAINTENANCE-WORKERS">max_parallel_maintenance_workers</a> et
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS-PER-GATHER">max_parallel_workers_per_gather</a>.
     De plus, veuillez noter que positionner cette valeur plus haut que
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a> n'aura pas d'effet puisque les
     workers parallèles sont pris de la réserve de processus établie par ce
     paramètre.
    </p></dd><dt id="GUC-PARALLEL-LEADER-PARTICIPATION"><span class="term">
    <code class="varname">parallel_leader_participation</code> (<code class="type">boolean</code>)
    <a id="id-1.6.6.7.7.2.5.1.3" class="indexterm"></a>
   </span> <a href="#GUC-PARALLEL-LEADER-PARTICIPATION" class="id_link">#</a></dt><dd><p>
     Permet au processus leader d'exécuter le plan de la requête sur les nœuds
     <code class="literal">Gather</code> et <code class="literal">Gather Merge</code> au lieu
     d'attendre le processus en cours. Positionner ce paramètre à
     <code class="literal">off</code> réduit la probabilité qu'un processus soit bloqué
     parce que le processus leader ne lit pas les données assez vite mais
     impose que le processus leader attende que les autres processus aient
     démarré avant que les premières lignes ne soient produites. Le degré à
     partir duquel le processus leader peut améliorer ou détériorer les
     performances dépend du type de plan d'exécution, du nombre de processus
     parallèles et de la durée d'exécution de la requête.
    </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config-connection.html" title="19.3. Connexions et authentification"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.3. Connexions et authentification</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/runtime-config-resource.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-wal.html" title="19.5. Journal des transactions (WAL)">19.5. Journal des transactions (WAL) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/runtime-config-resource.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
