---
title: "19.10. Nettoyage (vacuum)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Nettoyage (<code class="command">vacuum</code>)</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config-statistics.html" title="19.9. Statistiques d&#x27;exécution"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.9. Statistiques d&#x27;exécution</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/runtime-config-vacuum.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-client.html" title="19.11. Valeurs par défaut des connexions client">19.11. Valeurs par défaut des connexions client <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.10\. Nettoyage (<code class="command">vacuum</code>) { id="RUNTIME-CONFIG-VACUUM" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="runtime-config-vacuum.html#RUNTIME-CONFIG-AUTOVACUUM">19.10.1. Nettoyage automatique par VACUUM</a></span></dt><dt><span class="sect2"><a href="runtime-config-vacuum.html#RUNTIME-CONFIG-RESOURCE-VACUUM-COST">19.10.2. Pause du VACUUM basée sur les coûts</a></span></dt><dt><span class="sect2"><a href="runtime-config-vacuum.html#RUNTIME-CONFIG-VACUUM-DEFAULT">19.10.3. Comportement par défaut</a></span></dt><dt><span class="sect2"><a href="runtime-config-vacuum.html#RUNTIME-CONFIG-VACUUM-FREEZING">19.10.4. Gel</a></span></dt></dl></div><a id="id-1.6.6.13.2" class="indexterm"></a><p>
     Ces paramètres contrôlent le comportement du VACUUM. Pour plus
     d'informations sur le but et les responsabilités du VACUUM, voir <a class="xref" href="routine-vacuuming.html" title="24.1. Nettoyages réguliers">Section 24.1</a>.
    </p></div>

### 19\.10\.1\. Nettoyage automatique par VACUUM { id="RUNTIME-CONFIG-AUTOVACUUM" }

<div class="pgContent"><p>
 Ces paramètres contrôlent le comportement de la fonctionnalité appelée
 <em class="firstterm">autovacuum</em>. Se référer à la
 <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a> pour plus de détails.
 Notez que beaucoup de ces paramètres peuvent être surchargés au niveau
 de chaque table ; voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-STORAGE-PARAMETERS" title="Paramètres de stockage">Paramètres de stockage</a>.
</p><div class="variablelist"><dl class="variablelist"><dt id="GUC-AUTOVACUUM"><span class="term"><code class="varname">autovacuum</code> (<code class="type">boolean</code>)</span> <a href="#GUC-AUTOVACUUM" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.1.2.1" class="indexterm"></a><p>
    Contrôle si le serveur doit démarrer le démon d'autovacuum.
    Celui-ci est activé par défaut. <a class="xref" href="runtime-config-statistics.html#GUC-TRACK-COUNTS">track_counts</a>
    doit aussi être activé pour que ce
    démon soit démarré. Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande;
    cependant, le processus d'autovacuum peut être désactivé au niveau
    de chaque table en modifiant les paramètres de stockage de la table.
   </p><p>
    Même si ce paramètre est désactivé, le système lance
    les processus autovacuum nécessaires pour empêcher le bouclage
    des identifiants de transaction. Voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a> pour plus d'informations.
   </p></dd><dt id="GUC-AUTOVACUUM-WORKER-SLOTS"><span class="term"><code class="varname">autovacuum_worker_slots</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.4.3.2.1.3" class="indexterm"></a>
       </span> <a href="#GUC-AUTOVACUUM-WORKER-SLOTS" class="id_link">#</a></dt><dd><p>
         Indique le nombre de slots de processus serveur à réserver pour les
         processus autovacuum worker. Par défaut, il y a 16 slots mais cela
         pourrait être moins si la configuration du noyau ne l'accepte pas
         (comme déterminé lors de l'initdb). Ce paramètre peut seulement être
         configuré au démarrage du serveur.
        </p><p>
         Lors de la modification de cette valeur, pensez à ajuster
         <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MAX-WORKERS">autovacuum_max_workers</a>.
        </p></dd><dt id="GUC-AUTOVACUUM-MAX-WORKERS"><span class="term"><code class="varname">autovacuum_max_workers</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-MAX-WORKERS" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.3.2.1" class="indexterm"></a><p>
    Indique le nombre maximum de processus autovacuum (autre que le lanceur
    d'autovacuum) qui peuvent être exécutés simultanément. La valeur par défaut
    est <code class="literal">3</code>. Ce paramètre peut seulement être configuré dans
    le fichier <code class="filename">postgresql.conf</code> ou sur la ligne de commande
    du serveur.
   </p><p>
    Notez qu'une valeur de ce paramètre plus haute que la valeur de
    <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-WORKER-SLOTS">autovacuum_worker_slots</a> n'aura pas d'effet car les
    autovacuum workers sont pris dans l'ensemble de slots établis par ce
    paramètre.
   </p></dd><dt id="GUC-AUTOVACUUM-NAPTIME"><span class="term"><code class="varname">autovacuum_naptime</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-NAPTIME" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.4.2.1" class="indexterm"></a><p>
    Indique le délai minimum entre les tours d'activité du démon autovacuum sur
    une base. À chaque tour, le démon examine une base de données et lance les
    commandes <code class="command">VACUUM</code> et <code class="command">ANALYZE</code>
    nécessaires aux tables de cette base. Si cette valeur est indiquée sans
    unité, elle est comprise comme un nombre de secondes. Il vaut, par défaut,
    une minute (<code class="literal">1min</code>). Ce paramètre ne peut être configuré
    que dans le fichier <code class="filename">postgresql.conf</code> ou indiqué sur la
    ligne de commande.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-THRESHOLD"><span class="term"><code class="varname">autovacuum_vacuum_threshold</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-VACUUM-THRESHOLD" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.5.2.1" class="indexterm"></a><p>
    Indique le nombre minimum de lignes mises à jour ou supprimées
    nécessaire pour déclencher un <code class="command">VACUUM</code> sur une table.
    La valeur par défaut est de 50 lignes.
    Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande
    mais il est possible de surcharger ce paramètre pour toute table en
    modifiant les paramètres de stockage de la table.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-INSERT-THRESHOLD"><span class="term"><code class="varname">autovacuum_vacuum_insert_threshold</code> (<code class="type">integer</code>)
   <a id="id-1.6.6.13.4.3.6.1.3" class="indexterm"></a>
  </span> <a href="#GUC-AUTOVACUUM-VACUUM-INSERT-THRESHOLD" class="id_link">#</a></dt><dd><p>
    Indique le nombre de lignes enregistrées avant de déclencher un
    <code class="command">VACUUM</code> sur une table. La valeur par défaut est 1000
    lignes. Si -1 est indiqué, autovacuum ne déclenchera pas d'opération
    <code class="command">VACUUM</code> sur une table en se basant sur le nombre
    d'insertions. Ce paramètre peut seulement être configuré dans le fichier
    <code class="filename">postgresql.conf</code> et sur la ligne de commande du
    serveur ; mais la configuration peut être surchargée par des tables
    individuelles en modifiant leur paramètres de stockage.
   </p></dd><dt id="GUC-AUTOVACUUM-ANALYZE-THRESHOLD"><span class="term"><code class="varname">autovacuum_analyze_threshold</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-ANALYZE-THRESHOLD" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.7.2.1" class="indexterm"></a><p>
    Indique le nombre minimum de lignes insérées, mises à jour ou supprimées
    nécessaire pour déclencher un <code class="command">ANALYZE</code> sur une table. La valeur
    par défaut est de 50 lignes.
    Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande
    mais il est possible de surcharger ce paramètre pour toute table en
    modifiant les paramètres de stockage de la table.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-INSERT-SCALE-FACTOR"><span class="term"><code class="varname">autovacuum_vacuum_insert_scale_factor</code> (<code class="type">floating point</code>)
   <a id="id-1.6.6.13.4.3.8.1.3" class="indexterm"></a>
  </span> <a href="#GUC-AUTOVACUUM-VACUUM-INSERT-SCALE-FACTOR" class="id_link">#</a></dt><dd><p>
    Indique une fraction des blocs non gelés dans la table à ajouter à
    <code class="varname">autovacuum_vacuum_insert_threshold</code> avant de décider de
    déclencher un <code class="command">VACUUM</code> sur une table. La valeur par défaut
    est <code class="literal">0,2</code> (soit 20% des pages non gelées de la table). Ce paramètre peut seulement être configuré
    dans le fichier <code class="filename">postgresql.conf</code> et sur la ligne de
    commande du serveur ; mais la configuration peut être surchargée par
    des tables individuelles en modifiant leur paramètres de stockage.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-SCALE-FACTOR"><span class="term"><code class="varname">autovacuum_vacuum_scale_factor</code> (<code class="type">floating point</code>)</span> <a href="#GUC-AUTOVACUUM-VACUUM-SCALE-FACTOR" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.9.2.1" class="indexterm"></a><p>
    Indique la fraction de taille de la table à ajouter à
    <code class="varname">autovacuum_vacuum_threshold</code> pour décider du moment
    auquel déclencher un <code class="command">VACUUM</code>. La valeur par défaut
    est <code class="literal">0,2</code> (20 % de la taille de la table).
    Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande
    mais il est possible de surcharger ce paramètre pour toute table en
    modifiant les paramètres de stockage de la table.
   </p></dd><dt id="GUC-AUTOVACUUM-ANALYZE-SCALE-FACTOR"><span class="term"><code class="varname">autovacuum_analyze_scale_factor</code> (<code class="type">floating point</code>)</span> <a href="#GUC-AUTOVACUUM-ANALYZE-SCALE-FACTOR" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.10.2.1" class="indexterm"></a><p>
    Indique la fraction de taille de la table à ajouter à
    <code class="varname">autovacuum_analyze_threshold</code> pour décider du
    moment auquel déclencher une commande <code class="command">ANALYZE</code>.
    La valeur par défaut est <code class="literal">0,1</code> (10 % de la taille de la table).
    Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande
    mais il est possible de surcharger ce paramètre pour toute table en
    modifiant les paramètres de stockage de la table.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-MAX-THRESHOLD"><span class="term"><code class="varname">autovacuum_vacuum_max_threshold</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.4.3.11.1.3" class="indexterm"></a>
       </span> <a href="#GUC-AUTOVACUUM-VACUUM-MAX-THRESHOLD" class="id_link">#</a></dt><dd><p>
         Spécifie le nombre maximum de lignes mises à jour ou supprimées
         nécessaires pour déclencher un <code class="command">VACUUM</code> dans toute
         table, donc une limite sur la valeur calculée avec
         <code class="varname">autovacuum_vacuum_threshold</code> et
         <code class="varname">autovacuum_vacuum_scale_factor</code>. La valeur par
         défaut est de 100 millions de lignes. S'il vaut -1, autovacuum ne
         forcera par un nombre maximum de lignes mises à jour ou supprimées qui
         déclencheront une opération <code class="command">VACUUM</code>. Ce paramètre
         peut seulement être configuré dans le fichier
         <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
         serveur ; le paramètre peut être surchargé pour les tables
         individuelles en changeant leurs paramètres de stockage.
        </p></dd><dt id="GUC-AUTOVACUUM-FREEZE-MAX-AGE"><span class="term"><code class="varname">autovacuum_freeze_max_age</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-FREEZE-MAX-AGE" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.12.2.1" class="indexterm"></a><p>
    Indique l'âge maximum (en transactions) que le champ
    <code class="structname">pg_class</code>.<code class="structfield">relfrozenxid</code>
    d'une table peut atteindre avant qu'une opération
    <code class="command">VACUUM</code> ne soit forcée pour empêcher la réinitialisation
    de l'ID de transaction sur cette table. Le système lance les
    processus autovacuum pour éviter ce bouclage même si l'autovacuum est désactivé.
   </p><p>
    L'opération VACUUM supprime aussi les anciens fichiers du
    sous-répertoire <code class="filename">pg_xact</code>, ce qui explique pourquoi
    la valeur par défaut est relativement basse (200 millions de transactions).
    Ce paramètre
    n'est lu qu'au démarrage du serveur, mais il peut être diminué pour
    toute table en modifiant les paramètres de stockage de la table. Pour plus
    d'informations, voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a>.
   </p></dd><dt id="GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE"><span class="term"><code class="varname">autovacuum_multixact_freeze_max_age</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.13.2.1" class="indexterm"></a><p>
    Indique l'âge maximum (en multixacts) que le champ
    <code class="structname">pg_class</code>.<code class="structfield">relminmxid</code>
    d'une table peut atteindre avant qu'une opération
    <code class="command">VACUUM</code> ne soit forcé pour empêcher une réutilisation
    des identifiants multixact dans la table. Notez que le système lancera
    les processus autovacuum pour empêcher la réutilisation même si
    l'autovacuum est normalement désactivé.
   </p><p>
    Un VACUUM des multixacts s'occupe aussi de la suppression des anciens
    fichiers à partir des sous-répertoires <code class="filename">pg_multixact/members</code>
    et <code class="filename">pg_multixact/offsets</code>, ce qui explique pourquoi
    la valeur par défaut est relativement basse (400 million de multixacts).
    Ce paramètre est seulement configurable au démarrage du serveur mais sa
    valeur peut être réduite pour des tables individuelles en modifiant les
    paramètres de stockage de la table. Pour plus d'informations, voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-MULTIXACT-WRAPAROUND" title="24.1.5.1. Multixacts et cycle">Section 24.1.5.1</a>.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-COST-DELAY"><span class="term"><code class="varname">autovacuum_vacuum_cost_delay</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-VACUUM-COST-DELAY" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.14.2.1" class="indexterm"></a><p>
    Indique la valeur du coût de délai utilisée dans les opérations de
    <code class="command">VACUUM</code>. Si -1 est indiqué,
    la valeur habituelle de <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-COST-DELAY">vacuum_cost_delay</a> est
    utilisée. Si cette valeur est spécifiée sans unité, elle est comprise
    comme un nombre de millisecondes. La valeur par défaut est 2 millisecondes.
    Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande
    mais il est possible de le surcharger pour toute table en
    modifiant les paramètres de stockage de la table.
   </p></dd><dt id="GUC-AUTOVACUUM-VACUUM-COST-LIMIT"><span class="term"><code class="varname">autovacuum_vacuum_cost_limit</code> (<code class="type">integer</code>)</span> <a href="#GUC-AUTOVACUUM-VACUUM-COST-LIMIT" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.4.3.15.2.1" class="indexterm"></a><p>
    Indique la valeur de coût limite utilisée dans les opérations de
   <code class="command">VACUUM</code> automatiques. Si <code class="literal">-1</code> est
    indiqué (valeur par défaut), la valeur courante de
    <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-COST-LIMIT">vacuum_cost_limit</a> est utilisée. La
    valeur est distribuée proportionnellement entre les processus
    autovacuum en cours d'exécution, s'il y en a plus d'un, de sorte que la
    somme des limites de chaque processus ne dépasse jamais la valeur de
    cette variable.
    Ce paramètre ne peut être configuré que dans le fichier
    <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de commande
    mais il est possible de le surcharger pour toute table en modifiant les
    paramètres de stockage.
   </p></dd></dl></div></div>

### 19\.10\.2\. Pause du VACUUM basée sur les coûts { id="RUNTIME-CONFIG-RESOURCE-VACUUM-COST" }

<div class="pgContent"><p>
      Lors de l'exécution des commandes <a class="xref" href="sql-vacuum.html" title="VACUUM"><span class="refentrytitle">VACUUM</span></a> et <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle">ANALYZE</span></a>, le système maintient un compteur interne qui
      garde trace du coût estimé des différentes opérations d'entrées/sorties
      disques réalisées. Quand le coût accumulé atteint une limite (configurée
      par <code class="varname">vacuum_cost_limit</code>), le processus réalisant
      l'opération s'endort pour une courte période de temps, configurée par
      <code class="varname">vacuum_cost_delay</code>. Puis il réinitialise le compteur et
      continue l'opération.
     </p><p>
      Le but de cette fonctionnalité est de permettre aux administrateurs de
      réduire l'impact sur les entrées/sorties disques de ces commandes sur le
      reste de l'activité de l'instance. Il est de nombreuses situations où il
      n'est pas important que les commandes de maintenance comme
      <code class="command">VACUUM</code> et <code class="command">ANALYZE</code> finissent
      rapidement. Néanmoins, il est habituellement très important que ces
      commandes n'interfèrent pas significativement avec les capacités du
      serveur à réaliser d'autres opérations sur l'instance. La pause du VACUUM
      basée sur les coûts de celui-ci fournit un moyen pour que les
      administrateurs y parviennent.
     </p><p>
      Cette fonctionnalité est désactivée par défaut pour les commandes
      manuelles de <code class="command">VACUUM</code>. Pour l'activer, configurez le
      paramètre <code class="varname">vacuum_cost_delay</code> à une valeur différente de
      zéro.
     </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-VACUUM-COST-DELAY"><span class="term"><code class="varname">vacuum_cost_delay</code> (<code class="type">floating point</code>)
       <a id="id-1.6.6.13.5.5.1.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-COST-DELAY" class="id_link">#</a></dt><dd><p>
         La durée d'endormissement du processus une fois la limite de coût
         atteinte. Si cette valeur est indiquée sans unité, elle est prise pour
         des millisecondes. La valeur par défaut est <code class="literal">0</code>, ce
         qui désactive la fonctionnalité. Les valeurs positives activent les
         VACUUM basés sur le coût.
        </p><p>
         Si la fonctionnalité est activée, les valeurs adéquates pour
         <code class="varname">vacuum_cost_delay</code> sont habituellement basses,
         peut-être même inférieures à la milliseconde. Bien que
         <code class="varname">vacuum_cost_delay</code> puisse être configuré à des
         valeurs en dessous de la milliseconde, de tels délais peuvent ne pas
         être mesurés précisément sur les anciennes plateformes. Dans ce cas,
         augmenter la consommation des ressources du <code class="command">VACUUM</code>
         au dessus de ce qu'on va obtenir à 1 milliseconde demandera de
         modifier les autres paramètres de coût. Néanmoins, vous pouvez
         conserver <code class="varname">vacuum_cost_delay</code> aussi bas que ce que
         votre plateforme est capable de mesurer correctement ; de gros
         délais ne sont pas utiles.
        </p></dd><dt id="GUC-VACUUM-COST-PAGE-HIT"><span class="term"><code class="varname">vacuum_cost_page_hit</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.5.5.2.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-COST-PAGE-HIT" class="id_link">#</a></dt><dd><p>
         Le coût estimé pour traiter un bloc trouvé dans le cache disque de
         PostgreSQL. Plus exactement, c'est le coût pour verrouiller le cache,
         rechercher dans la table de hachage et parcourir le contenu de ce bloc.
         La valeur par défaut est <code class="literal">1</code>.
        </p></dd><dt id="GUC-VACUUM-COST-PAGE-MISS"><span class="term"><code class="varname">vacuum_cost_page_miss</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.5.5.3.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-COST-PAGE-MISS" class="id_link">#</a></dt><dd><p>
         Le coût estimé pour traiter un bloc lu sur disque. Plus exactement,
         c'est le coût pour verrouiller le cache, rechercher dans la table de
         hachage, lire le bloc sur disque et parcourir le contenu de ce bloc. La
         valeur par défaut est <code class="literal">2</code>.
        </p></dd><dt id="GUC-VACUUM-COST-PAGE-DIRTY"><span class="term"><code class="varname">vacuum_cost_page_dirty</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.5.5.4.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-COST-PAGE-DIRTY" class="id_link">#</a></dt><dd><p>
         Le coût estimé pour modifier un bloc auparavant propre. Plus
         exactement, c'est le coût de l'entrée/sortie disque supplémentaire
         requise pour vider le bloc modifiée sur disque. La valeur par défaut
         est <code class="literal">20</code>.
        </p></dd><dt id="GUC-VACUUM-COST-LIMIT"><span class="term"><code class="varname">vacuum_cost_limit</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.5.5.5.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-COST-LIMIT" class="id_link">#</a></dt><dd><p>
         C'est le coût accumulé qui forcera le processus à s'endormir pendant
         <code class="varname">vacuum_cost_delay</code>. La valeur par défaut est
         <code class="literal">200</code>.
        </p></dd></dl></div><div class="note"><h3 class="title">Note</h3><p>
       Il existe quelques opérations qui détiennent des verrous critiques et
       qui, de ce fait, doivent se terminer le plus rapidement possible. Les
       délais sur le VACUUM ne surviennent pas lors de ce type d'opérations.
       De ce fait, il est possible que le coût accumulé dépasse fortement la
       limite configurée. Pour éviter de longs délais inutiles, le délai réel
       est calculé ainsi :
       <code class="varname">vacuum_cost_delay</code> *
       <code class="varname">accumulated_balance</code> /
       <code class="varname">vacuum_cost_limit</code> avec un maximum de
       <code class="varname">vacuum_cost_delay</code> * 4.
      </p></div></div>

### 19\.10\.3\. Comportement par défaut { id="RUNTIME-CONFIG-VACUUM-DEFAULT" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-VACUUM-TRUNCATE"><span class="term"><code class="varname">vacuum_truncate</code> (<code class="type">boolean</code>)
       <a id="id-1.6.6.13.6.2.1.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-TRUNCATE" class="id_link">#</a></dt><dd><p>
         Active ou désactive la suppression des blocs vides en fin de table. La
         valeur par défaut est <code class="literal">true</code>. Si
         <code class="literal">true</code>, <code class="command">VACUUM</code> et autovacuum
         supprimeront les blocs vides en fin de table pour que l'espace disque
         des blocs vidés soit rendu disponible au système d'exploitation. Notez
         que cette suppression nécessite un verrou <code class="literal">ACCESS
         EXCLUSIVE</code> sur la table.  Le paramètre
         <code class="literal">TRUNCATE</code> de <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>, si précisé,
         surcharge la valeur de ce paramètre. Cette configuration peut aussi
         être surchargée suivant les paramètres de stockage individuels des
         tables.
        </p></dd></dl></div></div>

### 19\.10\.4\. Gel { id="RUNTIME-CONFIG-VACUUM-FREEZING" }

<div class="pgContent"><p>
      Pour maintenir la fiabilité y compris après un bouclage des identifiants
      de transaction, <span class="productname">PostgreSQL</span> marque les lignes
      qui sont suffisamment anciennes comme <span class="emphasis"><em>gelées</em></span>. Ces
      lignes sont visibles à tout le monde ; les autres transactions n'ont
      pas besoin d'examiner leur identifiants de transaction d'insertion pour
      déterminer la visibilité. <code class="command">VACUUM</code> est responsable du
      gel des lignes. Les paramètres suivants contrôlent le comportement de
      gel du <code class="command">VACUUM</code> et doivent être configurés basés sur le
      taux de consommation des identifiants de transaction du système et les
      types d'accès aux données de la charge de travail dominante. Voir
      <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a> pour plus d'informations sur le
      bouclage des identifiants de transactions et sur la configuration de ces
      paramètres.
     </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-VACUUM-FREEZE-TABLE-AGE"><span class="term"><code class="varname">vacuum_freeze_table_age</code> (<code class="type">integer</code>)</span> <a href="#GUC-VACUUM-FREEZE-TABLE-AGE" class="id_link">#</a></dt><dd><a id="id-1.6.6.13.7.3.1.2.1" class="indexterm"></a><p>
         <code class="command">VACUUM</code> effectuera un parcours agressif de la table
         si le champ
         <code class="structname">pg_class</code>.<code class="structfield">relfrozenxid</code>
         de la table a atteint l'âge spécifié par ce paramètre. Un parcours
         agressif diffère d'un <code class="command">VACUUM</code> standard dans le sens
         où il visite chaque bloc qui pourrait contenir des XID ou MXID non
         gelés, pas seulement ceux qui pourraient contenir des lignes mortes. La
         valeur par défaut est 150 millions de transactions. Même si les
         utilisateurs peuvent positionner cette valeur à n'importe quelle valeur
         comprise entre zéro et 2 milliards, <code class="command">VACUUM</code> limitera
         silencieusement la valeur effective à 95% de <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-FREEZE-MAX-AGE">autovacuum_freeze_max_age</a>, afin qu'un vacuum périodique
         manuel ait une chance de s'exécuter avant un autovacuum anti-bouclage
         ne soit lancé pour la table. Pour plus d'informations voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a>.
        </p></dd><dt id="GUC-VACUUM-FREEZE-MIN-AGE"><span class="term"><code class="varname">vacuum_freeze_min_age</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.7.3.2.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-FREEZE-MIN-AGE" class="id_link">#</a></dt><dd><p>
         Précise l'âge limite (en transactions) que <code class="command">VACUUM</code>
         doit utiliser pour décider le déclenchement du gel des blocs qui ont un
         identifiant de transaction plus ancien. La valeur par défaut est de 50
         million transactions. Bien que les utilisateurs peuvent configurer
         cette valeur de 0 à un milliard, <code class="command">VACUUM</code> limitera
         silencieusement la valeur réelle à la moitié de la valeur de <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-FREEZE-MAX-AGE">autovacuum_freeze_max_age</a>, pour qu'il n'y ait pas un
         temps trop court entre des autovacuums forcés. Pour plus
         d'informations, voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a>.
        </p></dd><dt id="GUC-VACUUM-FAILSAFE-AGE"><span class="term"><code class="varname">vacuum_failsafe_age</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.7.3.3.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-FAILSAFE-AGE" class="id_link">#</a></dt><dd><p>
         Indique l'âge maximum (en transactions) que le champ
         <code class="structname">pg_class</code>.<code class="structfield">relfrozenxid</code>
         d'une table peut atteindre avant que <code class="command">VACUUM</code> ne
         prenne de mesures extraordinaires pour éviter un échec du bouclage des
         identifiants de transaction. C'est la stratégie de dernier ressort du
         <code class="command">VACUUM</code>. Ce paramètre se déclenche typiquement quand
         un autovacuum pour éviter que le bouclage des identifiants de
         transaction a déjà été déclenché depuis quelques temps, bien qu'il soit
         possible que ce paramètre se déclenche pendant tout type de
         <code class="command">VACUUM</code>.
        </p><p>
         Quand il est déclenché, tout délai basé sur le coût ne sera pas
         appliqué, les tâches de maintenance non essentielles (tels que le
         nettoyage d'index) sont ignorés, et toute stratégie d'accès aux blocs
         (<a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BUFFER-ACCESS-STRATEGY" title="Stratégie d'accès aux buffers (Buffer Access Strategy">Buffer Access
         Strategy</a></em></a>) en cours d'utilisation sera désactivée laissant
         <code class="command">VACUUM</code> libre d'utiliser tout le <a class="glossterm" href="glossary.html#GLOSSARY-SHARED-MEMORY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-SHARED-MEMORY" title="Mémoire partagée">cache disque</a></em></a> de
         PostgreSQL.
        </p><p>
         La valeur par défaut est de 1,6 milliards de transactions. Bien que les
         utilisateurs peuvent configurer cette valeur de zéro à 2,1 milliards,
         <code class="command">VACUUM</code> ajustera silencieusement la valeur réelle à
         au moins 105 % de <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-FREEZE-MAX-AGE">autovacuum_freeze_max_age</a>.
        </p></dd><dt id="GUC-VACUUM-MULTIXACT-FREEZE-TABLE-AGE"><span class="term"><code class="varname">vacuum_multixact_freeze_table_age</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.7.3.4.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-MULTIXACT-FREEZE-TABLE-AGE" class="id_link">#</a></dt><dd><p>
         <code class="command">VACUUM</code> réalise un parcours agressif si le champ
         <code class="structname">pg_class</code>.<code class="structfield">relminmxid</code>
         de la table a atteint l'âge indiqué par ce paramètre. Un parcours
         agressif diffère d'un <code class="command">VACUUM</code> standard dans le fait
         qu'il visite chaque bloc qui pourrait contenir des identifiants de
         transactions XID ou MXID non gelés, pas uniquement celles qui
         pourraient contenir des lignes mortes. La valeur par défaut est de 150
         MultiXact. Bien que les utilisateurs peuvent configurer cette valeur de
         zéro à deux milliards, <code class="command">VACUUM</code> limitera
         silencieusement la valeur réelle à 95 % de <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE">autovacuum_multixact_freeze_max_age</a>, pour qu'un
         <code class="command">VACUUM</code> manuel périodique ait une chance de
         s'exécuter avant qu'un bouclage ne soit lancé pour la table. Pour plus
         d'informations, voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-MULTIXACT-WRAPAROUND" title="24.1.5.1. Multixacts et cycle">Section 24.1.5.1</a>.
        </p></dd><dt id="GUC-VACUUM-MULTIXACT-FREEZE-MIN-AGE"><span class="term"><code class="varname">vacuum_multixact_freeze_min_age</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.7.3.5.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-MULTIXACT-FREEZE-MIN-AGE" class="id_link">#</a></dt><dd><p>
         Indique l'âge limite (en multixacts) que <code class="command">VACUUM</code> doit
         utiliser pour décider s'il doit déclencher le gel des blocs ayant un
         identifiant multixact plus ancien. La valeur par défaut est de 5
         millions de multixacts. Bien que les utilisateurs peuvent configurer
         cette valeur de zéro à un milliard, <code class="command">VACUUM</code> limitera
         silencieusement la valeur réelle à la moitié de la valeur de <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE">autovacuum_multixact_freeze_max_age</a>, pour qu'il n'y ait
         pas un temps trop court entre deux autovacuums forcés. Pour plus
         d'informations, voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-MULTIXACT-WRAPAROUND" title="24.1.5.1. Multixacts et cycle">Section 24.1.5.1</a>.
        </p></dd><dt id="GUC-VACUUM-MULTIXACT-FAILSAFE-AGE"><span class="term"><code class="varname">vacuum_multixact_failsafe_age</code> (<code class="type">integer</code>)
       <a id="id-1.6.6.13.7.3.6.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-MULTIXACT-FAILSAFE-AGE" class="id_link">#</a></dt><dd><p>
         Indique l'âge maximum (en multixacts) que le champ
         <code class="structname">pg_class</code>.<code class="structfield">relminmxid</code>
         d'une table peut atteindre avant que <code class="command">VACUUM</code> ne
         prenne de mesure extraordinaires pour éviter un échec du bouclage des
         identifiants MultiXact globaux. C'est une mesure de dernier ressort
         pour le <code class="command">VACUUM</code>. Cette mesure se déclenche typiquement
         quand un autovacuum pour éviter une bascule des identifiants de
         transaction a déjà été exécuté il y a quelques temps, bien qu'il soit
         possible qu'elle se déclenche lors de tout type de
         <code class="command">VACUUM</code>.
        </p><p>
         Quand cette méthode est déclenchée, tout délai basé sur le coût ne
         sera plus appliqué, et toute tâche de maintenance non essentielle
         (comme le nettoyage des index) est ignorée.
        </p><p>
         La valeur par défaut est de 1,6 milliards de MultiXact. Bien que les
         utilisateurs peuvent configurer cette valeur de zéro à 2,1 milliards,
         <code class="command">VACUUM</code> ajustera silencieusement la valeur réelle
         à au moins 105 % de <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE">autovacuum_multixact_freeze_max_age</a>.
        </p></dd><dt id="GUC-VACUUM-MAX-EAGER-FREEZE-FAILURE-RATE"><span class="term"><code class="varname">vacuum_max_eager_freeze_failure_rate</code> (<code class="type">floating point</code>)
       <a id="id-1.6.6.13.7.3.7.1.3" class="indexterm"></a>
       </span> <a href="#GUC-VACUUM-MAX-EAGER-FREEZE-FAILURE-RATE" class="id_link">#</a></dt><dd><p>
         Indique le nombre maximum de blocs (sous la forme d'une fraction du
         nombre de blocs total de la relation) que <code class="command">VACUUM</code>
         peut parcourir et <span class="emphasis"><em>échouer</em></span> à configurer le drapeau
         tout-gelé dans la carte de visibilité avant de désactiver le parcours
         en avance. Une valeur de <code class="literal">0</code> le désactive complètement.
         La valeur par défaut est de <code class="literal">0.03</code> (3 %).
        </p><p>
         Notez que, quand le parcours en avance est activé, seuls les échecs
         de gel compte, pas les gels réussis. Les gels de bloc réussis sont
         bloqués en interne à 20 % des blocs tout-visible, mais pas
         tout-gelé, de la relation. Limiter les gels réussis de blocs aide à
         amortir la surcharge entre plusieurs VACUUM normaux et limite
         l'inconvénient potentiel des gels en avant perdus de blocs qui sont
         modifiés de nouveau avant le prochain VACUUM agressif.
        </p><p>
         Ce paramètre peut seulement être configuré dans le fichier
         <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
         serveur ; mais ce paramètre peut être surchargé par une
         configuration table par table en modifiant le paramètre de stockage
         <a class="link" href="sql-createtable.html#RELOPTION-VACUUM-MAX-EAGER-FREEZE-FAILURE-RATE">???</a>.
         Pour plus d'informations sur la configuration fine du comportement du
         gel de ligne par le VACUUM, voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a>.
        </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config-statistics.html" title="19.9. Statistiques d&#x27;exécution"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.9. Statistiques d&#x27;exécution</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/runtime-config-vacuum.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-client.html" title="19.11. Valeurs par défaut des connexions client">19.11. Valeurs par défaut des connexions client <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/runtime-config-vacuum.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
