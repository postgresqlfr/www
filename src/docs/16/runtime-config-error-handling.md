---
title: "20.14. Gestion des erreurs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Gestion des erreurs</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-error-handling.html">18</a> / <a href="../17/runtime-config-error-handling.html">17</a> / <strong>16</strong> / <a href="../15/runtime-config-error-handling.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.13. Compatibilité de version et de plateforme</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 20. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/runtime-config-error-handling.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-preset.html" title="20.15. Options préconfigurées">20.15. Options préconfigurées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 20\.14\. Gestion des erreurs { id="RUNTIME-CONFIG-ERROR-HANDLING" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-EXIT-ON-ERROR"><span class="term"><code class="varname">exit_on_error</code> (<code class="type">boolean</code>)</span> <a href="#GUC-EXIT-ON-ERROR" class="id_link">#</a></dt><dd><a id="id-1.6.7.17.2.1.2.1" class="indexterm"></a><p>
       Si positionné à on, toute erreur terminera la session courante.
       Par défaut, ce paramètre est à off, pour que seules des erreurs
       de niveau FATAL puissent terminer la session.
      </p><p>
       Ce paramètre peut seulement être configuré dans le fichier
       <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
       serveur.
      </p></dd><dt id="GUC-RESTART-AFTER-CRASH"><span class="term"><code class="varname">restart_after_crash</code> (<code class="type">boolean</code>)</span> <a href="#GUC-RESTART-AFTER-CRASH" class="id_link">#</a></dt><dd><a id="id-1.6.7.17.2.2.2.1" class="indexterm"></a><p>
       Quand ce paramètre est configuré à on, ce qui est sa valeur
       par défaut, <span class="productname">PostgreSQL</span> redémarrera
       automatiquement après un arrêt brutal d'un processus serveur.
       Il est généralement préférable de laisser cette valeur à on
       car cela maximise la disponibilité de la base de données.
       Néanmoins, dans certaines circonstances, comme le fait que
       <span class="productname">PostgreSQL</span> soit lancé par un outil
       de clustering, il pourrait être utile de désactiver le
       redémarrage pour que l'outil puisse avoir le contrôle et
       prendre toute action qui lui semble approprié.
      </p></dd><dt id="GUC-DATA-SYNC-RETRY"><span class="term"><code class="varname">data_sync_retry</code> (<code class="type">boolean</code>)
      <a id="id-1.6.7.17.2.3.1.3" class="indexterm"></a>
     </span> <a href="#GUC-DATA-SYNC-RETRY" class="id_link">#</a></dt><dd><p>
       Lorsqu'il est configuré à off, ce qui est la valeur par défaut,
       <span class="productname">PostgreSQL</span> lèvera une erreur de niveau PANIC
       en cas d'échec de synchronisation des fichiers de données modifiés sur
       le système de fichiers. Ceci causera le crash du serveur de bases de
       données. Ce paramètre peut seulement être configuré au lancement du
       serveur.
      </p><p>
       Sur certains systèmes d'exploitation, le statut des données dans le
       cache disque du noyau n'est pas connu après un échec de synrhconisation.
       Dans certains cas, ce statut peut être entièrement oublié, rendant
       risquée toute nouvelle tentative. La deuxième tentative pourrait être
       rapportée comme réussi alors qu'en fait la donnée a été perdue. Dans ces
       circonstances, la seule façon d'éviter une perte de données est de
       rejouer les journaux de transactions après chaque statut d'échec, de
       préférence après une investigation sur la cause originale de l'échec et
       de remplacer tout matériel défectueux.
      </p><p>
       S'il est configuré à on, <span class="productname">PostgreSQL</span>
       renverra une erreur mais continuera à s'exécuter pour que l'opération de
       synchronisation sur disque soit tentée de nouveau au prochain checkpoint.
       Il faut le configurer à on après avoir investigué sur le traitement
       par le système d'exploitation des données en cache dans le cas d'un
       échec de synchronisation.
      </p></dd><dt id="GUC-RECOVERY-INIT-SYNC-METHOD"><span class="term"><code class="varname">recovery_init_sync_method</code> (<code class="type">enum</code>)
      <a id="id-1.6.7.17.2.4.1.3" class="indexterm"></a>
     </span> <a href="#GUC-RECOVERY-INIT-SYNC-METHOD" class="id_link">#</a></dt><dd><p>
       Quand configuré à <code class="literal">fsync</code>, qui est la valeur par
       défaut, <span class="productname">PostgreSQL</span> va ouvrir récursivement
       et synchroniser tous les fichiers du répertoire data avant de
       commencer la récupération après un crash. Les fichiers accessibles par
       des liens symboliques dans le répertoire des journaux de transactions
       et dans les tablespaces sont également concernés, mais pas les autres
       liens symboliques. Cette opération permet de s'assurer que tous les
       journaux de transactions et fichiers de données sont stockés de
       manière durable sur disque avant de rejouer les changements. Ce
       comportement s'applique dès que le serveur n'a pas été arrêté
       proprement, ce qui inclue les copies faites avec
       <span class="application">pg_basebackup</span>.
      </p><p>
       Sous Linux, <code class="literal">syncfs</code> peut être utilisé en lieu et
       place de <code class="literal">fsync</code> pour demander au système
       d'exploitation de synchroniser la totalité du système de fichiers qui
       contient le répertoire des données, des journaux de transactions et de
       chaque tablespace (mais pas d'autres systèmes de fichiers accessibles
       par des liens symboliques). Il est possible que cela soit beaucoup
       plus rapide que l'utilisation du paramètre <code class="literal">fsync</code>,
       car il n'est pas nécessaire d'ouvrir chaque fichier un par un. D'un
       autre côté, ce paramétrage pourra aussi être plus lent si le système
       de fichiers est partagé avec d'autres applications qui modifient
       beaucoup de fichiers, étant donné que ces fichiers seront aussi écrits
       sur le disque. De plus, sur les versions de Linux inférieure à la 5.8,
       les erreurs d'entrée/sortie rencontrées lors de l'écriture des données
       sur le disque peuvent ne pas être remontées à
       <span class="productname">PostgreSQL</span> et les messages d'erreurs
       correspondants pourraient n'apparaître que dans les fichiers de trace
       du noyau.
      </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.13. Compatibilité de version et de plateforme</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 20. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/runtime-config-error-handling.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-preset.html" title="20.15. Options préconfigurées">20.15. Options préconfigurées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/runtime-config-error-handling.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
