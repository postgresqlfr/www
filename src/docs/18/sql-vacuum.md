---
title: "VACUUM"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">VACUUM</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-vacuum.html">17</a> / <a href="../16/sql-vacuum.html">16</a> / <a href="../15/sql-vacuum.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-update.html" title="UPDATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> UPDATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-vacuum.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-values.html" title="VALUES">VALUES <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-VACUUM"></a><div class="titlepage"></div><a id="id-1.9.3.184.1" class="indexterm"></a></div>

## <span class="refentrytitle">VACUUM</span>

<div class="pgContent"><p>VACUUM — récupère l'espace inutilisé et, optionnellement, analyse une
   base</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
VACUUM [ ( <em class="replaceable"><code>option</code></em> [, ...] ) ] [ <em class="replaceable"><code>table_et_colonnes</code></em> [, ...] ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> fait partie de :</span>

    FULL [ <em class="replaceable"><code>boolean</code></em> ]
    FREEZE [ <em class="replaceable"><code>boolean</code></em> ]
    VERBOSE [ <em class="replaceable"><code>boolean</code></em> ]
    ANALYZE [ <em class="replaceable"><code>boolean</code></em> ]
    DISABLE_PAGE_SKIPPING [ <em class="replaceable"><code>boolean</code></em> ]
    SKIP_LOCKED [ <em class="replaceable"><code>boolean</code></em> ]
    INDEX_CLEANUP [ AUTO | ON | OFF ]
    PROCESS_MAIN [ <em class="replaceable"><code>boolean</code></em> ]
    PROCESS_TOAST [ <em class="replaceable"><code>boolean</code></em> ]
    TRUNCATE [ <em class="replaceable"><code>boolean</code></em> ]
    PARALLEL <em class="replaceable"><code>integer</code></em>
    SKIP_DATABASE_STATS [ <em class="replaceable"><code>boolean</code></em> ]
    ONLY_DATABASE_STATS [ <em class="replaceable"><code>boolean</code></em> ]
    BUFFER_USAGE_LIMIT <em class="replaceable"><code>taille</code></em>

<span class="phrase">et <em class="replaceable"><code>table_et_colonnes</code></em> est :</span>

    [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
  </pre></div>

## Description { id="id-1.9.3.184.5" }

<div class="pgContent"><p>
   <code class="command">VACUUM</code> récupère l'espace de stockage occupé par des
   lignes mortes.
   Lors des opérations normales de <span class="productname">PostgreSQL</span>,
   les lignes supprimées ou rendues obsolètes par une mise à jour
   ne sont pas physiquement supprimées de leur table. Elles restent présentes
   jusqu'à ce qu'un <code class="command">VACUUM</code> soit lancé.
   C'est pourquoi, il est nécessaire de faire un <code class="command">VACUUM</code>
   régulièrement, spécialement sur les tables fréquemment mises à jour.
  </p><p>
   Sans une liste <em class="replaceable"><code>table_et_colonnes</code></em>,
   <code class="command">VACUUM</code> traite chaque table et vue matérialisée que
   l'utilisateur actuel a le droit de traiter ainsi. Avec une liste,
   <code class="command">VACUUM</code> ne traite que ces tables.
  </p><p>
   <code class="command">VACUUM ANALYZE</code> fait un <code class="command">VACUUM</code>,
   puis un <code class="command">ANALYZE</code> sur chaque table sélectionnée.
   C'est une combinaison pratique pour les scripts de maintenance de
   routine. Voir la description d'<a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a> pour avoir
   plus de détails sur ce qu'il traite.
  </p><p>
   Le <code class="command">VACUUM</code> standard (sans <code class="literal">FULL</code>)
   récupère simplement l'espace et le rend disponible pour une réutilisation.
   Cette forme de la commande peut opérer en parallèle avec les opérations
   normales de lecture et d'écriture de la table, car elle n'utilise pas de
   verrou exclusif. Néanmoins, l'espace récupéré n'est pas renvoyé au système
   de fichiers dans la plupart des cas ; il est conservé pour être
   réutilisé dans la même table. Elle nous permet aussi d'exploiter plusieurs
   CPU pour traiter les index. Cette fonctionnalité est connue sous le nom
   <em class="firstterm">vacuum parallélisé</em>. Pour désactiver cette
   fonctionnalité, l'option <code class="literal">PARALLEL</code> peut être utilisée en
   spécifiant le nombre de workers à zéro. <code class="command">VACUUM FULL</code>
   réécrit le contenu entier d'une table dans un nouveau fichier sur disque
   sans espace supplémentaire, permettant ainsi à l'espace non utilisé d'être
   retourné au système d'exploitation. Cette forme est bien plus lente et
   requiert un verrou de type <code class="literal">ACCESS EXCLUSIVE</code> sur chaque
   table pendant qu'elle s'exécute.
  </p></div>

## Paramètres { id="id-1.9.3.184.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">FULL</code></span></dt><dd><p>
      Choisit un vacuum <span class="quote">« <span class="quote">full</span> »</span>, qui récupère plus d'espace,
      mais est beaucoup plus long et prend un verrou exclusif sur la table.
      Cette méthode requiert aussi un espace disque supplémentaire car il
      écrit une nouvelle copie de la table et ne supprime l'ancienne copie
      qu'à la fin de l'opération. Habituellement, cela doit seulement être
      utilisé quand une quantité importante d'espace doit être récupérée de
      la table.
     </p></dd><dt><span class="term"><code class="literal">FREEZE</code></span></dt><dd><p>
      Choisit un <span class="quote">« <span class="quote">gel</span> »</span> agressif des lignes. Indiquer
      <code class="literal">FREEZE</code> est équivalent à réaliser un
      <code class="command">VACUUM</code> avec les paramètres <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-FREEZE-MIN-AGE">vacuum_freeze_min_age</a> et <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-FREEZE-TABLE-AGE">vacuum_freeze_table_age</a> configurés à zéro. Un gel
      agressif est toujours effectué quand la table est réécrite, cette option
      est donc redondante quand <code class="literal">FULL</code> est spécifié.
     </p></dd><dt><span class="term"><code class="literal">VERBOSE</code></span></dt><dd><p>
      Affiche un rapport détaillé de l'activité de vacuum sur chaque table
      au niveau <code class="literal">INFO</code>.
     </p></dd><dt><span class="term"><code class="literal">ANALYZE</code></span></dt><dd><p>
      Met à jour les statistiques utilisées par l'optimiseur pour
      déterminer la méthode la plus efficace pour exécuter une
      requête.
     </p></dd><dt><span class="term"><code class="literal">DISABLE_PAGE_SKIPPING</code></span></dt><dd><p>
      Habituellement, <code class="command">VACUUM</code> ignorera certains blocs en se
      basant sur la <a class="link" href="routine-vacuuming.html#VACUUM-FOR-VISIBILITY-MAP" title="24.1.4. Mettre à jour la carte de visibilité">carte de
       visibilité</a>. Les blocs connues pour être entièrement gelés peuvent
      toujours être ignorés, et ceux où toutes les lignes sont connues pour
      être visibles par toutes les transactions peuvent être ignorées sauf
      lors de l'exécution d'un vacuum agressif. De plus, en dehors d'un vacuum
      agressif, certains blocs peuvent être ignorés pour éviter d'attendre la
      fin de leur utilisation par d'autres sessions. Cette option désactive
      entièrement ce comportement permettant d'ignorer certains blocs, et a
      pour but d'être utilisé uniquement quand le contenu de la carte de
      visibilité semble suspect, ce qui peut arrive seulement s'il y a un
      problème matériel ou logiciel causant une corruption de la base de
      données.
     </p></dd><dt><span class="term"><code class="literal">SKIP_LOCKED</code></span></dt><dd><p>
      Indique que <code class="command">VACUUM</code> ne doit pas attendre la
      disponibilité d'un verrou en conflit sur une table : si une table
      ne peut pas être verrouillée immédiatement sans attente, la table est
      ignorée. Notez que, même avec cette option, <code class="command">VACUUM</code>
      pourrait toujours être bloqué lors de l'ouverture des index de la table.
      De plus, <code class="command">VACUUM ANALYZE</code> pourrait toujours être bloqué
      lors de l'accès aux lignes de l'échantillon pour les partitions, les
      enfants dans le cadre d'un héritage de tables, et certains types de
      tables distantes. De plus, alors que <code class="command">VACUUM</code> traite de
      façon standard toutes les partitions des tables partitionnées
      spécifiées, cette option fera en sorte que <code class="command">VACUUM</code>
      ignorera toutes les partitions s'il y a un verrou en conflit sur la
      table partitionnée.
     </p></dd><dt><span class="term"><code class="literal">INDEX_CLEANUP</code></span></dt><dd><p>
      Habituellement, <code class="command">VACUUM</code> ignorera le traitement des
      index quand il y a très peu de lignes mortes dans la table. Quand cela
      arrive, le coût de traitement de tous les index de la table devrait
      dépasser fortement l'intérêt de supprimer les lignes mortes de l'index.
      Cette option peut être utilisée pour forcer un
      <code class="command">VACUUM</code> à traiter les index quand il y a plus de zéro
      ligne morte. La valeur par défaut est <code class="literal">AUTO</code>, ce qui
      permet au <code class="command">VACUUM</code> d'ignorer le traitement des index
      quand il estime que c'est approprié. Si
      <code class="literal">INDEX_CLEANUP</code> est configuré à <code class="literal">ON</code>,
      <code class="command">VACUUM</code> supprimera de façon conservatrice toutes les
      lignes mortes des index. Ceci pourrait être utile pour une
      compatibilité descendante avec les anciennes versions de
      <span class="productname">PostgreSQL</span> pour lesquelles ceci était le
      comportement par défaut.
     </p><p>
      <code class="literal">INDEX_CLEANUP</code> peut aussi être configuré à
      <code class="literal">OFF</code> pour forcer <code class="command">VACUUM</code> à
      <span class="emphasis"><em>toujours</em></span> ignorer le traitement des index, même
      s'il y a un grand nombre de lignes mortes dans la table. Ceci pourrait
      être utile quand il est nécessaire que <code class="command">VACUUM</code>
      termine aussi rapidement que possible pour éviter une réutilisation des
      identifiants de transaction(voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a>). Néanmoins, le mécanisme de sécurité
      du wraparound contrôlé par <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-FAILSAFE-AGE">vacuum_failsafe_age</a> se
      déclenchera automatiquement pour éviter un échec de la réutilisation
      des identifiants. Si le nettoyage des index n'est pas réalisé
      régulièrement, les performances pourraient en souffrir car, comme la
      table est modifiée, les index accumuleraient des lignes mortes et la
      table elle-même accumulerait des pointeurs des pointeurs de lignes
      mortes qui ne peuvent être supprimés jusqu'au nettoyage de l'index.
     </p><p>
      Cette option n'a pas d'effet pour les tables qui n'ont pasd'index et est
      ignoré si l'option <code class="literal">FULL</code> est utilisée. Elle n'a aussi
      aucun effet sur le mécanisme de sécurité sur la réutilisation ds
      identifiants de transactions. Lorsqu'elle est déclenchée, le traitement
      des indexsera ignoré même si <code class="literal">INDEX_CLEANUP</code> est
      configuré à <code class="literal">ON</code>.
     </p></dd><dt><span class="term"><code class="literal">PROCESS_MAIN</code></span></dt><dd><p>
      Indique que la commande <code class="command">VACUUM</code> doit tenter de traiter
      la relation principale. Ceci est habituellement le comportement souhaité
      se trouve donc être le comportement par défaut. Configurer cette option à
      false pourrait être utile quand il est nécessaire de traiter la
      table <code class="literal">TOAST</code> correspondante de cette relation.
     </p></dd><dt><span class="term"><code class="literal">PROCESS_TOAST</code></span></dt><dd><p>
      Indique que <code class="command">VACUUM</code> doit tenter de traiter la table
      <code class="literal">TOAST</code> correspondante pour chaque relation, si cette
      table existe. Ceci est normalement le comportement désiré et c'est de ce
      fait le comportement par défaut. Configurer cette option à false peut
      être utile quand il est seulement nécessaire de traiter la table
      principale. Cette option est requise quand l'option
      <code class="literal">FULL</code> est utilisée.
     </p></dd><dt><span class="term"><code class="literal">TRUNCATE</code></span></dt><dd><p>
      Indique que <code class="command">VACUUM</code> doit tenter de tronquer toute page
      vide en fin de table et permettre que l'espace disque des pages
      tronquées soit rendu au système d'exploitation. Ceci est le comportement
      désiré habituellement et est le comportement par défaut sauf si
      <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-TRUNCATE">vacuum_truncate</a> est configuré à false ou si l'option
      <code class="literal">vacuum_truncate</code> a été désactivée pour la table en
      cours de traitement. Configurer cette option à false peut être utile
      pour éviter un verrou <code class="literal">ACCESS EXCLUSIVE</code> sur la table
      que le troncage requiert. Cette option est ignorée si l'option
      <code class="literal">FULL</code> est utilisée.
     </p></dd><dt><span class="term"><code class="literal">PARALLEL</code></span></dt><dd><p>
      Effectue les phases de vacuum et de nettoyage d'index lors d'un
      <code class="command">VACUUM</code> en parallèle en utilisant <em class="replaceable"><code>integer</code></em> processus en tâche de fond (pour
      les détails de chaque phase de vacuum, référez-vous au <a class="xref" href="progress-reporting.html#VACUUM-PHASES" title="Tableau 27.46. Phases du VACUUM">Tableau 27.46</a>). Le nombre de workers utilisés pour réaliser
      l'opération est égal au nombre d'index sur la relation qui supporte le
      vacuum parallélisé, qui est limité par le nombre de workers spécifiés
      avec la clause <code class="literal">PARALLEL</code> qui est elle-même limitée par
      le paramètre <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-MAINTENANCE-WORKERS">max_parallel_maintenance_workers</a>. Un
      index peut participer à un vacuum parallélisé si et seulement si la
      taille de l'index est supérieur à la valeur du paramètre <a class="xref" href="runtime-config-query.html#GUC-MIN-PARALLEL-INDEX-SCAN-SIZE">min_parallel_index_scan_size</a>. Notez qu'il n'est pas
      garanti que le nombre de workers parallélisés indiqué dans <em class="replaceable"><code>integer</code></em> sera utilisé lors de
      l'exécution. Il est possible qu'un vacuum s'exécute avec moins de
      workers que spécifié, voire sans workers du tout. Seul un worker peut
      être utilisé par index. Donc les workers de parallélisation sont lancés
      seulement quand il y a au moins <code class="literal">2</code> index dans la
      table. Les workers pour le vacuum sont lancés avant le début de chaque
      phase et se terminent à la fin de la phase. Ces comportements pourraient
      changer dans une version future. Cette option ne peut pas être utilisée
      avec l'option <code class="literal">FULL</code>.
     </p></dd><dt><span class="term"><code class="literal">SKIP_DATABASE_STATS</code></span></dt><dd><p>
      Indique que <code class="command">VACUUM</code> doit ignorer la mise à jour
      des statistiques sur la base à propos des identifiants de transactions
      non gelés les plus anciens. Normalement,
      <code class="command">VACUUM</code> met à jour ces statistiques une fois arrivé
      à la fin de la commande. Néanmoins, ceci peut prendre du temps sur une
      base de données avec un grand nombre de tables, et cela n'accomplirait
      rien sauf si la table qui contient l'identifiant de transaction non
      gelé le plus ancien fait partie des tables traitées. De plus, si plusieurs
      commandes <code class="command">VACUUM</code> sont exécutées en parallèle, seule
      une d'entre elles à la fois peut mettre à jour les statistiques. De ce
      fait, si une application doit lancer plusieurs commandes
      <code class="command">VACUUM</code>, il peut être utile de configurer cette option
      dans toutes les commandes sauf la dernière ou de la configurer dans toutes
      les commandes, puis de lancer séparément une commande <code class="literal">VACUUM
      (ONLY_DATABASE_STATS)</code> à la fin.
     </p></dd><dt><span class="term"><code class="literal">ONLY_DATABASE_STATS</code></span></dt><dd><p>
      Indique que <code class="command">VACUUM</code> ne devrait rien faire à part
      mettre à jour les statistiques sur la base à propos des identifiants
      de transaction non gelés les plus anciens. Quand cette option est
      indiqué, la liste <em class="replaceable"><code>table_et_colonnes</code></em> doit être vide et
      aucune autre option ne doit être activée, à l'exception de
      <code class="literal">VERBOSE</code>.
     </p></dd><dt><span class="term"><code class="literal">BUFFER_USAGE_LIMIT</code></span></dt><dd><p>
      Indique la taille du buffer de la commande <code class="command">VACUUM</code> dans
      le contexte du
      <a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY" title="Stratégie d'accès aux buffers (Buffer Access Strategy">Buffer Access Strategy</a></em></a>.
      Cette taille est utilisé pour calculer le nombre de blocs du cache
      disque de PostgreSQL qui seront ré-utilisés dans le cadre de cette
      stratégie. <code class="literal">0</code> désactive l'utilisation du
      <code class="literal">Buffer Access Strategy</code>. Si <code class="option">ANALYZE</code>
      est aussi indiquée, la valeur de <code class="option">BUFFER_USAGE_LIMIT</code> est
      utilisé pour les deux opérations : nettoyage et calcul des statistiques.
      Cette option ne peut pas être utilisée avec l'option
      <code class="option">FULL</code> sauf si <code class="option">ANALYZE</code> est aussi indiqué.
      Quand cette option n'est pas indiquée, <code class="command">VACUUM</code> utilise
      la valeur provenant du paramètre
      <a class="xref" href="runtime-config-resource.html#GUC-VACUUM-BUFFER-USAGE-LIMIT">vacuum_buffer_usage_limit</a>. Des valeurs hautes peuvent
      permettre à <code class="command">VACUUM</code> de s'exécuter plus rapidement, mais
      une valeur trop haute peut causer l'éviction du cache d'un trop grand
      nombre de blocs utiles. La valeur minimale est <code class="literal">128 kB</code>
      et la valeur maximale est <code class="literal">16 GB</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>boolean</code></em></span></dt><dd><p>
      Indique si l'option sélectionnée doit être activée ou désactivée. Vous
      pouvez écrire <code class="literal">TRUE</code>, <code class="literal">ON</code> ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur <em class="replaceable"><code>boolean</code></em> peut aussi
      être omise, auquel cas <code class="literal">TRUE</code> est supposé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>integer</code></em></span></dt><dd><p>
      Spécifie une valeur entière non négative passée à l'option sélectionnée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>taille</code></em></span></dt><dd><p>
      Indique une quantité de mémoire en kilooctets. Les tailles peuvent aussi
      être indiquées comme une chaîne contenant la taille numérique suivie d'une
      unité parmi :: <code class="literal">B</code> (octets),
      <code class="literal">kB</code> (kilo-octets),
      <code class="literal">MB</code> (mega-octets), <code class="literal">GB</code> (giga-octets)
      ou <code class="literal">TB</code> (tera-octets).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (optionnellement qualifié par le nom d'un schéma) d'une table ou
      d'une vue matérialisée à traiter par vacuum. If <code class="literal">ONLY</code> est
      indiqué avant le nom de la table, alors seule cette table est nettoyée. Si
      <code class="literal">ONLY</code> n'est pas indiqué, la table et ses enfants
      (héritage) ou ses partitions sont aussi nettoyées. En option,
      <code class="literal">*</code> peut être indiqué après le nom de la table pour
      indiquer explicitement que les tables enfants et les partitions sont à
      nettoyer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne spécifique à analyser. Par défaut, toutes les
      colonnes. Si une liste de colonnes est spécifiée,
      <code class="literal">ANALYZE</code> en est déduit.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.184.7" }

<div class="pgContent"><p>
   Lorsque <code class="literal">VERBOSE</code> est précisé, <code class="command">VACUUM</code> indique sa
   progression par des messages indiquant la table en cours
   de traitement. Différentes statistiques sur les tables sont aussi
   affichées.
  </p></div>

## Notes { id="id-1.9.3.184.8" }

<div class="pgContent"><p>
   Pour exécuter un VACUUM sur une table, vous devez habituellement avoir le droit
   <code class="literal">MAINTAIN</code>. Néanmoins, les
   propriétaires de la base de données sont autorisés à exécuter VACUUM sur
   toutes les tables de leurs bases de données, sauf sur les catalogues
   partagés.
   <code class="command">VACUUM</code> ignorera toutes les tables pour lesquelles
   l'utilisateur n'a pas le droit d'exécuter un VACUUM.
  </p><p>
    Lors de l'exécution de <code class="command">VACUUM</code>, le paramètre <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié temporairement en
    <code class="literal">pg_catalog, pg_temp</code>.
   </p><p>
   <code class="command">VACUUM</code> ne peut pas être exécuté à l'intérieur
   d'un bloc de transactions.
  </p><p>
   Pour les tables ayant des index <acronym class="acronym">GIN</acronym>, <code class="command">VACUUM</code>
   (sous n'importe quelle forme) termine aussi toutes les insertions d'index en
   attente, en déplaçant les entrées d'index aux bons endroits dans la structure
   d'index <acronym class="acronym">GIN</acronym> principale. Voir la <a class="xref" href="gin.html#GIN-FAST-UPDATE" title="65.4.4.1. Technique GIN de mise à jour rapide">Section 65.4.4.1</a> pour les détails.
  </p><p>
   Nous recommandons que toutes les bases de données soient
   traitées par vacuum fréquemment pour supprimer
   les lignes mortes.
   <span class="productname">PostgreSQL</span> inclut un outil appelé
   <span class="quote">« <span class="quote">autovacuum</span> »</span> qui peut automatiser une maintenance
   de routine avec VACUUM. Pour plus d'informations sur ce
   traitement manuel et automatique, voir
   <a class="xref" href="routine-vacuuming.html" title="24.1. Nettoyages réguliers">Section 24.1</a>.
  </p><p>
   L'option <code class="option">FULL</code> n'est pas recommandée en usage normal, mais
   elle peut être utile dans certains cas. Par exemple, si vous avez supprimé
   ou mis à jour l'essentiel des lignes d'une table et si vous voulez que la table diminue
   physiquement sur le disque pour n'occuper que l'espace réellement
   nécessaire et pour que les parcours de table soient plus rapides.
   Généralement, <code class="command">VACUUM FULL</code> réduit plus la table qu'un
   simple <code class="command">VACUUM</code>.
  </p><p>
   L'option <code class="option">PARALLEL</code> est utilisée seulement pour le vacuum.
   Si cette option est spécifiée avec l'option <code class="option">ANALYZE</code>, elle
   n'affecte pas <code class="option">ANALYZE</code>.
  </p><p>
   <code class="command">VACUUM</code> peut engendrer une
   augmentation substantielle du trafic en entrées/sorties pouvant causer
   des performances diminuées pour les autres sessions actives. Du coup,
   il est quelque fois conseillé d'utiliser la fonctionnalité du délai du
   vacuum basé sur le coût. Pour un vacuum en parallèle, chaque processus
   dort proportionnellement au travail effectué par ce processus. Voir la <a class="xref" href="runtime-config-vacuum.html#RUNTIME-CONFIG-RESOURCE-VACUUM-COST" title="19.10.2. Pause du VACUUM basée sur les coûts">Section 19.10.2</a>
   pour des informations supplémentaires.
  </p><p>
   Chaque processus exécutant <code class="command">VACUUM</code> sans l'option
   <code class="literal">FULL</code> indiquera sa progression dans la vue
   <code class="structname">pg_stat_progress_vacuum</code>. Les processus exécutant
   <code class="command">VACUUM FULL</code> indiqueront leur progression dans la vue
   <code class="structname">pg_stat_progress_cluster</code>. Voir
   <a class="xref" href="progress-reporting.html#VACUUM-PROGRESS-REPORTING" title="27.4.5. Rapporter la progression du VACUUM">Section 27.4.5</a> et
   <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="27.4.2. Rapporter la progression de CLUSTER">Section 27.4.2</a> pour les détails.
  </p></div>

## Exemples { id="id-1.9.3.184.9" }

<div class="pgContent"><p>
   Pour nettoyer une seule table <code class="literal">onek</code>, l'analyser pour
   l'optimiseur et afficher un rapport détaillé de l'activité du VACUUM :

   </p></div>

```sql
VACUUM (VERBOSE, ANALYZE) onek;
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.184.10" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">VACUUM</code> dans le standard SQL.
  </p><p>
   La syntaxe suivant était utilisée avant la version 9.0 de
   <span class="productname">PostgreSQL</span> mais est toujours acceptée :
</p><pre class="synopsis">
VACUUM [ FULL ] [ FREEZE ] [ VERBOSE ] [ ANALYZE ] [ <em class="replaceable"><code>table_and_columns</code></em> [, ...] ]
</pre><p>
   Notez que, dans cette syntaxe, les options doivent être indiquées
   exactement dans l'ordre affiché.
  </p></div>

## Voir aussi { id="id-1.9.3.184.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-vacuumdb.html" title="vacuumdb"><span class="refentrytitle"><span class="application">vacuumdb</span></span></a>, <a class="xref" href="runtime-config-vacuum.html#RUNTIME-CONFIG-RESOURCE-VACUUM-COST" title="19.10.2. Pause du VACUUM basée sur les coûts">Section 19.10.2</a>, <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a>, <a class="xref" href="progress-reporting.html#VACUUM-PROGRESS-REPORTING" title="27.4.5. Rapporter la progression du VACUUM">Section 27.4.5</a>, <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="27.4.2. Rapporter la progression de CLUSTER">Section 27.4.2</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-update.html" title="UPDATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> UPDATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-vacuum.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-values.html" title="VALUES">VALUES <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-vacuum.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/vacuum.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
