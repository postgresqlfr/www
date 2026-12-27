---
title: "19.15. Options préconfigurées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Options préconfigurées</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/runtime-config-preset.html">17</a> / <a href="../16/runtime-config-preset.html">16</a> / <a href="../15/runtime-config-preset.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-error-handling.html" title="19.14. Gestion des erreurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-custom.html" title="19.16. Options personnalisées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.14. Gestion des erreurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.16. Options personnalisées</td></tr></table></div></div>

## 19\.15\. Options préconfigurées { id="RUNTIME-CONFIG-PRESET" }

<div class="pgContent"><p>
    Les <span class="quote">« <span class="quote">paramètres</span> »</span> suivants sont en lecture seule. De ce fait,
    ils sont exclus du fichier <code class="filename">postgresql.conf</code>
    d'exemple. Ces paramètres décrivent différents aspects du comportement de
    <span class="productname">PostgreSQL</span> qui peuvent s'avérer intéressants
    pour certaines applications, en particulier pour les interfaces
    d'administration. La plupart d'entre eux sont déterminés à la compilation
    ou à l'installation de <span class="productname">PostgreSQL</span>.
   </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-BLOCK-SIZE"><span class="term"><code class="varname">block_size</code> (<code class="type">integer</code>)</span> <a href="#GUC-BLOCK-SIZE" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.1.2.1" class="indexterm"></a><p>
       Informe sur la taille d'un bloc disque. Celle-ci est déterminée par la valeur
       de <code class="literal">BLCKSZ</code> à la construction du serveur. La valeur par
       défaut est de 8192 octets. La signification de diverses variables
       de configuration (<a class="xref" href="runtime-config-resource.html#GUC-SHARED-BUFFERS">shared_buffers</a>, par
       exemple) est influencée par <code class="varname">block_size</code>. Voir la
       <a class="xref" href="runtime-config-resource.html" title="19.4. Consommation des ressources">Section 19.4</a> pour plus d'informations.
      </p></dd><dt id="GUC-DATA-CHECKSUMS"><span class="term"><code class="varname">data_checksums</code> (<code class="type">boolean</code>)</span> <a href="#GUC-DATA-CHECKSUMS" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.2.2.1" class="indexterm"></a><p>
       Informe sur l'activation des sommes de contrôle sur cette instance.
       Voir <a class="xref" href="app-initdb.html#APP-INITDB-DATA-CHECKSUMS">data checksums</a> pour plus d'informations.
      </p></dd><dt id="GUC-DATA-DIRECTORY-MODE"><span class="term"><code class="varname">data_directory_mode</code> (<code class="type">integer</code>)
      <a id="id-1.6.6.18.3.3.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DATA-DIRECTORY-MODE" class="id_link">#</a></dt><dd><p>
       Sur les systèmes Unix, ce paramètre rapporte les droits sur
       le répertoire des données défini par <a class="xref" href="runtime-config-file-locations.html#GUC-DATA-DIRECTORY">data_directory</a>
       au démarrage. (Sur Microsoft Windows, ce paramètre sera toujours
       <code class="literal">0700</code>). Voir
       <a class="link" href="app-initdb.html#APP-INITDB-ALLOW-GROUP-ACCESS">l'option
       <code class="option">-g</code> de <span class="application">initdb</span></a>
       pour plus d'informations.
      </p></dd><dt id="GUC-DEBUG-ASSERTIONS"><span class="term"><code class="varname">debug_assertions</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.18.3.4.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DEBUG-ASSERTIONS" class="id_link">#</a></dt><dd><p>
       Indique si <span class="productname">PostgreSQL</span> a été
       compilé avec les assertions activées. C'est le cas si la
       macro <code class="symbol">USER_ASSERT_CHECKING</code> est définie lorsque
       <span class="productname">PostgreSQL</span> est compilé (réalisé
       par exemple par l'option <code class="option">--enable-cassert</code> de
       <code class="command">configure</code>). Par défaut,
       <span class="productname">PostgreSQL</span> est compilé sans les
       assertions.
      </p></dd><dt id="GUC-HUGE-PAGES-STATUS"><span class="term"><code class="varname">huge_pages_status</code> (<code class="type">enum</code>)
     <a id="id-1.6.6.18.3.5.1.3" class="indexterm"></a>
     </span> <a href="#GUC-HUGE-PAGES-STATUS" class="id_link">#</a></dt><dd><p>
       Indique le statut des huge pages dans l'instance actuelle :
       <code class="literal">on</code>, <code class="literal">off</code> ou
       <code class="literal">unknown</code> (si affiché avec
       <code class="literal">postgres -C</code>).
       Ce paramètre est utile pour déterminer si les huge pages ont été
       correctement allouées avec <code class="literal">huge_pages=try</code>. Voir
       <a class="xref" href="runtime-config-resource.html#GUC-HUGE-PAGES">huge_pages</a> pour plus d'informations.
      </p></dd><dt id="GUC-INTEGER-DATETIMES"><span class="term"><code class="varname">integer_datetimes</code> (<code class="type">boolean</code>)</span> <a href="#GUC-INTEGER-DATETIMES" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.6.2.1" class="indexterm"></a><p>
       Affiche si <span class="productname">PostgreSQL</span> a été compilé avec le
       support des date et heures en tant qu'entiers sur 64 bits.  Depuis
       <span class="productname">PostgreSQL</span> 10,
       la valeur est toujours à <code class="literal">on</code>.
      </p></dd><dt id="GUC-IN-HOT-STANDBY"><span class="term"><code class="varname">in_hot_standby</code> (<code class="type">boolean</code>)
     <a id="id-1.6.6.18.3.7.1.3" class="indexterm"></a>
     </span> <a href="#GUC-IN-HOT-STANDBY" class="id_link">#</a></dt><dd><p>
       Indique si le serveur est actuellement en mode hot standby. Quand ce
       paramètre est positionné sur  <code class="literal">on</code>, toutes les
       transactions sont forcées en mode lecture seule. Au sein d'une
       session, il est possible de repasser en lecture-écriture uniquement si
       le serveur est promu primaire. Voir <a class="xref" href="hot-standby.html" title="26.4. Hot Standby">Section 26.4</a> pour
       plus d'informations.
      </p></dd><dt id="GUC-MAX-FUNCTION-ARGS"><span class="term"><code class="varname">max_function_args</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-FUNCTION-ARGS" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.8.2.1" class="indexterm"></a><p>
       Affiche le nombre maximum d'arguments des fonctions. Ce nombre est
       déterminé par la valeur de <code class="literal">FUNC_MAX_ARGS</code> lors de la
       construction du serveur. La valeur par défaut est de 100 arguments.
      </p></dd><dt id="GUC-MAX-IDENTIFIER-LENGTH"><span class="term"><code class="varname">max_identifier_length</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-IDENTIFIER-LENGTH" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.9.2.1" class="indexterm"></a><p>
       Affiche la longueur maximale d'un identifiant. Elle est déterminée à
       <code class="literal">NAMEDATALEN</code> - 1 lors de la construction du
       serveur. La valeur par défaut de <code class="literal">NAMEDATALEN</code> est 64 ;
       la valeur par défaut de <code class="varname">max_identifier_length</code>
       est, de ce fait, de 63 octets mais peut être moins de 63 caractères
       lorsque des encodages multi-octets sont utilisés.
      </p></dd><dt id="GUC-MAX-INDEX-KEYS"><span class="term"><code class="varname">max_index_keys</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-INDEX-KEYS" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.10.2.1" class="indexterm"></a><p>
       Affiche le nombre maximum de clés d'index. Ce nombre est déterminé
       par la valeur de <code class="literal">INDEX_MAX_KEYS</code> lors de la construction
       du serveur. La valeur par défaut est de 32 clés.
      </p></dd><dt id="GUC-NUM-OS-SEMAPHORES"><span class="term"><code class="varname">num_os_semaphores</code> (<code class="type">integer</code>)
      <a id="id-1.6.6.18.3.11.1.3" class="indexterm"></a>
      </span> <a href="#GUC-NUM-OS-SEMAPHORES" class="id_link">#</a></dt><dd><p>
        Indique le nombre de sémaphores qui sont nécessaires pour le serveur,
        en se basant sur le nombre configuré de connexions permises
        (<a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a>), d'autovacuum workers
        (<a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MAX-WORKERS">autovacuum_max_workers</a>), de walsender
        (<a class="xref" href="runtime-config-replication.html#GUC-MAX-WAL-SENDERS">max_wal_senders</a>), et de processus en tâche de
        fond (<a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>), etc.
       </p></dd><dt id="GUC-SEGMENT-SIZE"><span class="term"><code class="varname">segment_size</code> (<code class="type">integer</code>)</span> <a href="#GUC-SEGMENT-SIZE" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.12.2.1" class="indexterm"></a><p>
       Indique la taille des segments de journaux de transactions. La valeur par
       défaut est 16 Mo. Voir <a class="xref" href="wal-configuration.html" title="28.5. Configuration des journaux de transaction">Section 28.5</a> pour plus
       d'informations.
      </p></dd><dt id="GUC-SERVER-ENCODING"><span class="term"><code class="varname">server_encoding</code> (<code class="type">string</code>)</span> <a href="#GUC-SERVER-ENCODING" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.13.2.1" class="indexterm"></a><a id="id-1.6.6.18.3.13.2.2" class="indexterm"></a><a id="id-1.6.6.18.3.13.2.3" class="indexterm"></a><p>
       Affiche l'encodage de la base de données (jeu de caractères).
       Celui-ci est déterminé lors de la création de la base de données.
       Les clients ne sont généralement concernés que par la valeur
       de <a class="xref" href="runtime-config-client.html#GUC-CLIENT-ENCODING">client_encoding</a>.
      </p></dd><dt id="GUC-SERVER-VERSION"><span class="term"><code class="varname">server_version</code> (<code class="type">string</code>)</span> <a href="#GUC-SERVER-VERSION" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.14.2.1" class="indexterm"></a><p>
       Affiche le numéro de version du serveur. Celui-ci est déterminé par la
       valeur de <code class="literal">PG_VERSION</code> lors de la construction du serveur.
      </p></dd><dt id="GUC-SERVER-VERSION-NUM"><span class="term"><code class="varname">server_version_num</code> (<code class="type">integer</code>)</span> <a href="#GUC-SERVER-VERSION-NUM" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.15.2.1" class="indexterm"></a><p>
       Affiche le numéro de version du serveur sous la forme d'un entier.
       Celui-ci est déterminé par la valeur de
       <code class="literal">PG_VERSION_NUM</code> lors de la construction du serveur.
      </p></dd><dt id="GUC-SHARED-MEMORY-SIZE"><span class="term"><code class="varname">shared_memory_size</code> (<code class="type">integer</code>)
     <a id="id-1.6.6.18.3.16.1.3" class="indexterm"></a>
     </span> <a href="#GUC-SHARED-MEMORY-SIZE" class="id_link">#</a></dt><dd><p>
       Indique la taille de la mémoire partagée principale, arrondie au Mo le
       plus proche.
      </p></dd><dt id="GUC-SHARED-MEMORY-SIZE-IN-HUGE-PAGES"><span class="term"><code class="varname">shared_memory_size_in_huge_pages</code> (<code class="type">integer</code>)
     <a id="id-1.6.6.18.3.17.1.3" class="indexterm"></a>
     </span> <a href="#GUC-SHARED-MEMORY-SIZE-IN-HUGE-PAGES" class="id_link">#</a></dt><dd><p>
       Indique le nombre de huge pages nécessaires pour la mémoire partagée
       principale, en se basant sur le paramètre <a class="xref" href="runtime-config-resource.html#GUC-HUGE-PAGE-SIZE">huge_page_size</a>.  Si les huge pages ne sont pas acceptés,
       cela vaudra <code class="literal">-1</code>.
      </p><p>
       Ce paramètre est uniquement accepté sur <span class="productname">Linux</span>.
       Il est toujours configuré à <code class="literal">-1</code> sur les autres
       plateformes. Pour plus de détails sur l'utilisation des huge pages on
       <span class="productname">Linux</span>, voir <a class="xref" href="kernel-resources.html#LINUX-HUGE-PAGES" title="18.4.5. Pages mémoire de grande taille (huge pages) sous Linux">Section 18.4.5</a>.
      </p></dd><dt id="GUC-SSL-LIBRARY"><span class="term"><code class="varname">ssl_library</code> (<code class="type">string</code>)
      <a id="id-1.6.6.18.3.18.1.3" class="indexterm"></a>
     </span> <a href="#GUC-SSL-LIBRARY" class="id_link">#</a></dt><dd><p>
       Rapporte le nom de la bibliothèque SSL qui a été utilisée pour
       construire ce serveur <span class="productname">PostgreSQL</span> (même si SSL
       n'est pas actuellement configuré ou utilisé sur cette instance), par
       exemple <code class="literal">OpenSSL</code> ou une chaîne vide si aucune.
      </p></dd><dt id="GUC-WAL-BLOCK-SIZE"><span class="term"><code class="varname">wal_block_size</code> (<code class="type">integer</code>)</span> <a href="#GUC-WAL-BLOCK-SIZE" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.19.2.1" class="indexterm"></a><p>
       Retourne la taille d'un bloc disque de WAL. C'est déterminé par la valeur
       <code class="literal">XLOG_BLCKSZ</code> à la compilation du serveur. La valeur
       par défaut est 8192 octets.
      </p></dd><dt id="GUC-WAL-SEGMENT-SIZE"><span class="term"><code class="varname">wal_segment_size</code> (<code class="type">integer</code>)</span> <a href="#GUC-WAL-SEGMENT-SIZE" class="id_link">#</a></dt><dd><a id="id-1.6.6.18.3.20.2.1" class="indexterm"></a><p>
       Retourne le nombre de blocs (pages) dans un fichier de segment WAL.
       La taille totale d'un fichier de segment WAL en octets est égale à
       <code class="varname">wal_segment_size</code> multiplié par
       <code class="varname">wal_block_size</code> ; Par défaut, c'est 16 Mo.
       Voir <a class="xref" href="wal-configuration.html" title="28.5. Configuration des journaux de transaction">Section 28.5</a> pour plus d'informations.
      </p></dd></dl></div></div>
