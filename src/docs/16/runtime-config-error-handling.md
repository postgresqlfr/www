<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>20.14. Gestion des erreurs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme" /><link rel="next" href="runtime-config-preset.html" title="20.15. Options préconfigurées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Gestion des erreurs</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-preset.html" title="20.15. Options préconfigurées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.13. Compatibilité de version et de plateforme </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.15. Options préconfigurées</td></tr></table></div><div class="sect1" id="RUNTIME-CONFIG-ERROR-HANDLING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">20.14. Gestion des erreurs <a href="#RUNTIME-CONFIG-ERROR-HANDLING" class="id_link">#</a></h2></div></div></div><div class="variablelist"><dl class="variablelist"><dt id="GUC-EXIT-ON-ERROR"><span class="term"><code class="varname">exit_on_error</code> (<code class="type">boolean</code>)</span> <a href="#GUC-EXIT-ON-ERROR" class="id_link">#</a></dt><dd><a id="id-1.6.7.17.2.1.2.1" class="indexterm"></a><p>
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
      </p></dd></dl></div></div></div></body></html>