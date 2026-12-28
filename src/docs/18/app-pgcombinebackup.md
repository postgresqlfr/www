---
title: "pg_combinebackup"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_combinebackup</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgcombinebackup.html">17</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgbench.html" title="pgbench"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pgbench</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgcombinebackup.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgconfig.html" title="pg_config">pg_config <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGCOMBINEBACKUP"></a><div class="titlepage"></div><a id="id-1.9.4.12.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_combinebackup</span></span>

<div class="pgContent"><p>pg_combinebackup — reconstruit une sauvegarde complète à partir d'une sauvegarde incrémentale et de toutes celles dont elle dépend</p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.12.4.1"><code class="command">pg_combinebackup</code> [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>repertoire_de_sauvegarde</code></em>...]</p></div></div>

## Description { id="id-1.9.4.12.5" }

<div class="pgContent"><p>
   <span class="application">pg_combinebackup</span> est utilisé pour reconstruire une
   sauvegarde complète synthétique à partir d'une
   <a class="link" href="continuous-archiving.html#BACKUP-INCREMENTAL-BACKUP" title="25.3.3. Réaliser une sauvegarde incrémentale">sauvegarde incrémentale</a> et de toutes
   les sauvegardes précédentes dont celle-ci dépend.
  </p><p>
   Spécifier sur la ligne de commande toutes les sauvegardes requises, de la plus ancienne à la plus récente.
   Le premier répertoire de sauvegarde doit donc être le chemin vers la sauvegarde complète, et
   le dernier le chemin de la sauvegarde incrémentale finale
   que vous souhaitez restaurer. La sauvegarde ainsi reconstruite sera écrite dans le
   répertoire de sortie spécifié avec l'option <code class="option">-o</code>.
  </p><p>
   <span class="application">pg_combinebackup</span> essaiera de vérifier
   que les sauvegardes fournies forment une chaîne de sauvegardes valide, à partir desquelle
   une sauvegarde complète correcte peut être reconstruite. Cependant, il n'est pas conçu pour vous aider
   à suivre quelles sauvegardes dépendent de quelles autres sauvegardes. Si vous supprimez
   une ou plusieurs des sauvegardes précédentes dont dépend votre sauvegarde incrémentale,
   vous ne pourrez pas la restaurer. De plus,
   <span class="application">pg_combinebackup</span> tente seulement de vérifier que les
   sauvegardes sont correctement reliées entre elles, et pas que chaque
   sauvegarde individuelle est intacte ; pour cela, utilisez
   <a class="xref" href="app-pgverifybackup.html" title="pg_verifybackup"><span class="refentrytitle"><span class="application">pg_verifybackup</span></span></a>.
  </p><p>
   Puisque la sortie de <span class="application">pg_combinebackup</span> est une
   sauvegarde complète synthétique, elle peut elle-même être utilisée comme source d'une future invocation de
   <span class="application">pg_combinebackup</span>. La sauvegarde complète synthétique est à
   fournir sur la ligne de commande à la place de la chaîne de sauvegardes à partir de laquelle
   elle fut reconstruite.
  </p></div>

## Options { id="id-1.9.4.12.6" }

<div class="pgContent"><p>
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d</code><br /></span><span class="term"><code class="option">--debug</code></span></dt><dd><p>
        Affiche beaucoup de messages de debug sur <code class="filename">stderr</code>.
       </p></dd><dt><span class="term"><code class="option">-k</code><br /></span><span class="term"><code class="option">--link</code></span></dt><dd><p>
        Utilise des liens physiques au lieu de copier les fichiers vers la
        sauvegarde synthétique. La reconstruction d'une sauvegarde synthétique
        pourrait être plus rapide (pas de copie de fichiers) et utiliser moins
        d'espace disque, mais une attention doit être portée lors de
        l'utilisation du répertoire en sortie parce que toute modification dans
        ce répertoire (par exemple en redémarrant le serveur) peut aussi affecter
        les répertoires en entrée. De même, changer les répertoires en entrée
        (par exemple en démarrant le serveur sur la sauvegarde complète) pourrait
        affecter le répertoire en sortie. De ce fait, cette option est mieux
        utilisée quand les répertoires en entrée sont seulement des copies qui
        seront supprimées après la fin de
        <span class="application">pg_combinebackup</span>.
       </p><p>
        Cela nécessite que les sauvegardes en entrée et le répertoire en sortie
        soient dans le même système de fichiers.
       </p><p>
        Si un manifeste de sauvegarde n'est pas disponible ou s'il ne contient
        pas de sommes de contrôle du bon type, les liens physiques seront
        toujours créés mais le fichier sera aussi lu bloc par bloc lors du calcul
        de la somme de contrôle.
       </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--dry-run</code></span></dt><dd><p>
        L'option <code class="option">-n</code>/<code class="option">--dry-run</code> demande à
        <code class="command">pg_combinebackup</code> de déterminer ce qui serait fait,
        sans réellement créer le répertoire cible ou les fichiers de sortie éventuels.
        Elle est particulièrement utile en combinaison avec l'option <code class="option">--debug</code>.
       </p></dd><dt><span class="term"><code class="option">-N</code><br /></span><span class="term"><code class="option">--no-sync</code></span></dt><dd><p>
        Par défaut, <code class="command">pg_combinebackup</code> attend que tous les fichiers
        soient écrits et sécurisés sur le disque. Cette option lui permet
        de rendre la main sans attendre, ce qui est
        plus rapide, mais implique qu'un crash ultérieur du système d'exploitation peut
        corrompre la sauvegarde obtenue. De manière générale, cette option est utile durant les tests,
        mais ne devrait pas être utilisée dans un environnement de production.
       </p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>repertoire_de_sortie</code></em></code><br /></span><span class="term"><code class="option">--output=<em class="replaceable"><code>repertoire_de_sortie</code></em></code></span></dt><dd><p>
        Spécifie le répertoire de sortie dans lequel la sauvegarde complète synthétique
        doit être écrite. Pour le moment, cet argument est obligatoire.
       </p></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>ancien_repertoire</code></em>=<em class="replaceable"><code>nouveau_repertoire</code></em></code><br /></span><span class="term"><code class="option">--tablespace-mapping=<em class="replaceable"><code>ancien_repertoire</code></em>=<em class="replaceable"><code>nouveau_repertoire</code></em></code></span></dt><dd><p>
        Déplace le tablespace du répertoire <em class="replaceable"><code>ancien_repertoire</code></em>
        vers le répertoire <em class="replaceable"><code>nouveau_repertoire</code></em> pendant la sauvegarde.
        <em class="replaceable"><code>ancien_repertoire</code></em> est le chemin absolu du tablespace
        tel qu'il est défini dans la sauvegarde finale spécifiée sur la ligne de commande,
        et <em class="replaceable"><code>nouveau_repertoire</code></em> est le chemin absolu à utiliser pour le
        tablespace dans la sauvegarde reconstruite. Si l'un des chemin doit contenir
        un signe égal (<code class="literal">=</code>), échappez-le avec un anti-slash.
        Cette option peut être spécifiée plusieurs fois pour différents tablespaces.
       </p></dd><dt><span class="term"><code class="option">--clone</code></span></dt><dd><p>
        Utiliser le clonage de fichiers (également appelé <span class="quote">« <span class="quote">reflinks</span> »</span> sur
        certains systèmes), plus efficace que la copie des fichiers vers le nouveau
        répertoire de données ;
        cela peut permettre une copie quasi instantanée des fichiers de données.
       </p><p>
        Si un manifeste de sauvegarde n'est pas disponible, ou ne contient pas de somme de contrôle
        du bon type, le clonage de fichiers sera utilisé pour copier le fichier, mais le
        fichier sera également lu bloc par bloc pour le calcul de la somme de contrôle.
       </p><p>
        Le clonage de fichiers est uniquement supporté sur certains systèmes d'exploitation et
        systèmes de fichiers. Si cette option est sélectionnée mais non supportée,
        <span class="application">pg_combinebackup</span> se terminera avec une erreur. Actuellement,
        le clonage est supporté sur Linux (noyau 4.5 ou ultérieur) avec Btrfs et XFS (sur
        des systèmes de fichiers créés avec le support des reflinks), ainsi que sur macOS avec APFS.
       </p></dd><dt><span class="term"><code class="option">--copy</code></span></dt><dd><p>
        Réalise une copie standard de fichier. C'est l'option par défaut.
        (Voir aussi <code class="option">--copy-file-range</code>, <code class="option">--clone</code>
        et <code class="option">-k</code>/<code class="option">--link</code>.)
       </p></dd><dt><span class="term"><code class="option">--copy-file-range</code></span></dt><dd><p>
        Utiliser l'appel système <code class="function">copy_file_range</code> pour un clonage
        efficace. Sur certains systèmes de fichiers, cela donne des résultats similaires à
        <code class="option">--clone</code> en partageant les blocs physiques du disque, tandis que sur d'autres,
        cet appel pourrait toujours copier les blocs, mais de manière optimisée. Actuellement,
        ceci est supporté sur Linux et FreeBSD.
       </p><p>
        Si un manifeste de sauvegarde n'est pas disponible ou ne contient pas de somme de contrôle
        du bon type, <code class="function">copy_file_range</code> sera utilisé pour
        copier le fichier, mais le fichier sera également lu bloc par bloc pour le
        calcul de la somme de contrôle.
       </p></dd><dt><span class="term"><code class="option">--manifest-checksums=<em class="replaceable"><code>algorithme</code></em></code></span></dt><dd><p>
        Comme <a class="xref" href="app-pgbasebackup.html" title="pg_basebackup"><span class="refentrytitle"><span class="application">pg_basebackup</span></span></a>,
        <span class="application">pg_combinebackup</span> écrit un manifeste de sauvegarde
        dans le répertoire de sortie. Cette option spécifie l'algorithme des sommes de contrôle
        appliqué à chaque fichier inclus dans le manifeste de la sauvegarde.
        Pour le moment, les algorithmes disponibles sont <code class="literal">NONE</code>,
        <code class="literal">CRC32C</code>, <code class="literal">SHA224</code>,
        <code class="literal">SHA256</code>, <code class="literal">SHA384</code>,
        et <code class="literal">SHA512</code>. Le défaut est <code class="literal">CRC32C</code>.
       </p></dd><dt><span class="term"><code class="option">--no-manifest</code></span></dt><dd><p>
        Désactive la génération du manifeste de la sauvegarde. Si cette option n'est pas
        spécifiée, un manifeste pour la sauvegarde reconstruite sera
        écrit dans le répertoire de sortie.
       </p></dd><dt><span class="term"><code class="option">--sync-method=<em class="replaceable"><code>méthode</code></em></code></span></dt><dd><p>
        Pour la valeur <code class="literal">fsync</code>, qui est celle par défaut,
        <code class="command">pg_combinebackup</code> va ouvrir récursivement et synchroniser sur disque
        tous les fichiers présents dans le répertoire de la sauvegarde.
        Quand le format <span class="foreignphrase"><em class="foreignphrase">plain</em></span> est utilisé, la
        recherche des fichiers suit les liens symboliques du répertoire des journaux de transactions
        et de chaque tablespace en place.
       </p><p>
        Sous Linux, <code class="literal">syncfs</code> peut remplacer une demande au
        système d'exploitation de synchroniser l'ensemble du système de fichiers du
        répertoire de sauvegarde. Lorsque le format <span class="foreignphrase"><em class="foreignphrase">plain</em></span> est utilisé,
        <code class="command">pg_combinebackup</code> synchronise également les systèmes de fichiers
        contenant les journaux de transactions et chaque tablespace. Consulter
        <a class="xref" href="runtime-config-error-handling.html#GUC-RECOVERY-INIT-SYNC-METHOD">recovery_init_sync_method</a> pour obtenir des informations sur
        les mises en garde à prendre en compte lors de l'utilisation de <code class="literal">syncfs</code>.
       </p><p>
        Cette option n'a pas d'effet quand <code class="option">--no-sync</code> est utilisé.
       </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
        Affiche la version de <span class="application">pg_combinebackup</span>,
        puis quitte.
       </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
        Affiche l'aide sur les arguments en ligne de commande de
        <span class="application">pg_combinebackup</span>, puis quitte.
       </p></dd></dl></div><p>
   </p></div>

## Limitations { id="APP-PGCOMBINEBACKUP-LIMITATIONS" }

<div class="pgContent"><p>
   <code class="literal">pg_combinebackup</code> ne recalcule pas les sommes de contrôle des blocs lors de
   l'écriture du répertoire de sortie. Par conséquent, si l'une des sauvegardes utilisées pour
   la reconstruction a été effectuée avec les sommes de contrôle désactivées,
   mais que la sauvegarde finale l'a été
   avec les sommes de contrôle activées, le répertoire final peut contenir des blocs
   avec des sommes de contrôle invalides.
  </p><p>
   Pour éviter ce problème, il est recommandé de prendre une nouvelle sauvegarde complète après avoir modifié
   l'état des sommes de contrôle de l'instance en utilisant <a class="xref" href="app-pgchecksums.html" title="pg_checksums"><span class="refentrytitle"><span class="application">pg_checksums</span></span></a>.
   Sinon, vous pouvez désactiver puis, si nécessaire, réactiver
   les sommes de contrôle sur le répertoire produit par <code class="literal">pg_combinebackup</code>
   pour corriger le problème.
  </p></div>

## Environnement { id="id-1.9.4.12.8" }

<div class="pgContent"><p>
   Cet outil, comme la plupart des outils <span class="productname">PostgreSQL</span>,
   utilise les variables d'environnement supportées par la bibliothèque
   <span class="application">libpq</span>
   (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut utiliser
   les couleurs dans les messages de diagnostics. Les valeurs possibles sont
   <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div>

## Voir aussi { id="id-1.9.4.12.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgbasebackup.html" title="pg_basebackup"><span class="refentrytitle"><span class="application">pg_basebackup</span></span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgbench.html" title="pgbench"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pgbench</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgcombinebackup.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgconfig.html" title="pg_config">pg_config <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-pgcombinebackup.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_combinebackup.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
