<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>25.3. Maintenance du fichier de traces</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="routine-reindex.html" title="25.2. Ré-indexation régulière" /><link rel="next" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="maintenance.html">Planifier les tâches de maintenance</a></span> » <span class="breadcrumb-node">Maintenance du fichier de traces</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="routine-reindex.html" title="25.2. Ré-indexation régulière">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="maintenance.html" title="Chapitre 25. Planifier les tâches de maintenance">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">25.2. Ré-indexation régulière </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 26. Sauvegardes et restaurations</td></tr></table></div><div class="sect1" id="LOGFILE-MAINTENANCE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">25.3. Maintenance du fichier de traces <a href="#LOGFILE-MAINTENANCE" class="id_link">#</a></h2></div></div></div><a id="id-1.6.12.12.2" class="indexterm"></a><p>
   Sauvegarder les journaux de trace du serveur de bases de données dans un
   fichier plutôt que dans <code class="filename">/dev/null</code> est une bonne idée.
   Les journaux sont d'une utilité incomparable lorsqu'arrive le moment où
   des problèmes surviennent.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les traces peuvent contenir des informations sensibles et doivent donc être
    protégées, peu importe où et comment ils sont enregistrées, ou la
    destination où ils sont envoyés. Par exemple, certaines requêtes DDL
    pourraient contenir des mots de passe en clair ou d'autres informations
    d'authentification. Les requêtes tracées au niveau <code class="literal">ERROR</code>
    pourraient afficher le source SQL des applications et pourraient aussi
    contenir certaines parties des lignes de données. Enregistrer les données,
    événements et les informations relatives est la fonction souhaitée de cette
    fonctionnalité, donc ce n'est ni une information affichée sans raison ni un
    bug. Merci de vous assurer que les traces du serveur sont visibles
    uniquement aux personnes dûment autorisées.
   </p></div><p>
   Néanmoins, les journaux ont tendance à être
   volumineux (tout spécialement à des niveaux de débogage importants) et
   vous ne voulez pas les sauvegarder indéfiniment. Vous avez besoin de faire
   une <span class="quote">« <span class="quote">rotation</span> »</span> des journaux pour que les nouveaux journaux
   soient commencés et que les anciens soient supprimés après une période de
   temps raisonnable.
  </p><p>
   Si vous redirigez simplement la sortie <span class="systemitem">stderr</span> du
   processus <code class="command">postgres</code> dans un fichier, vous aurez un
   journal des traces mais la seule façon de le tronquer sera d'arrêter et de
   relancer le serveur. Ceci peut convenir si vous utilisez
   <span class="productname">PostgreSQL</span> dans un environnement de
   développement mais peu de serveurs de production trouveraient ce
   comportement acceptable.
  </p><p>
   Une meilleure approche est d'envoyer la sortie
   <span class="systemitem">stderr</span> du serveur dans un programme de rotation
   de journaux. Il existe un programme interne de rotation que vous pouvez
   utiliser en configurant le paramètre <code class="varname">logging_collector</code>
   à <code class="literal">true</code> dans <code class="filename">postgresql.conf</code>. Les
   paramètres de contrôle pour ce programme sont décrits dans <a class="xref" href="runtime-config-logging.html#RUNTIME-CONFIG-LOGGING-WHERE" title="20.8.1. Où tracer">Section 20.8.1</a>. Vous pouvez aussi utiliser cette
   approche pour capturer les données des journaux applicatifs dans un format
   <acronym class="acronym">CSV</acronym> (valeurs séparées par des virgules) lisible par une
   machine
  </p><p>
   Sinon, vous pourriez préférer utiliser un programme externe de rotation de
   journaux si vous en utilisez déjà un avec d'autres serveurs. Par exemple,
   l'outil <span class="application">rotatelogs</span> inclus dans la distribution
   <span class="productname">Apache</span> peut être utilisé avec
   <span class="productname">PostgreSQL</span>. Pour cela, envoyez via un tube la
   sortie <span class="systemitem">stderr</span> du serveur dans le programme
   désiré. Si vous lancez le serveur avec <code class="command">pg_ctl</code>, alors
   <span class="systemitem">stderr</span> est déjà directement renvoyé dans
   <span class="systemitem">stdout</span>, donc vous avez juste besoin d'ajouter la
   commande via un tube, par exemple :
  </p><pre class="programlisting">pg_ctl start | rotatelogs /var/log/pgsql_log 86400</pre><p>
   Vous pouvez combiner ces approches en configurant
   <span class="application">logrotate</span> pour qu'il récupère les fichiers de
   trace produits par le collecteur de trace de
   <span class="productname">PostgreSQL</span>. Dans ce cas, le collecteur définit
   les noms et emplacement des fichiers de trace, alors que
   <span class="application">logrotate</span> les archive périodiquement. Lors
   d'une rotation de fichier de traces, <span class="application">logrotate</span>
   doit s'assurer que l'application envoie les nouvelles traces dans le
   nouveau fichier. Ceci se fait habituellement avec un script
   <code class="literal">postrotate</code> qui envoie un signal
   <code class="literal">SIGHUP</code> à l'application, qui ouvre ensuite de nouveau le
   fichier de traces. Dans <span class="productname">PostgreSQL</span>, vous pouvez
   exécuter <code class="command">pg_ctl</code> avec l'option
   <code class="literal">logrotate</code>. Quand le serveur reçoit cette commande, soit
   le serveur bascule vers un nouveau fichier de trace soit il ré-ouvre le
   fichier existant, suivant la configuration des traces (voir <a class="xref" href="runtime-config-logging.html#RUNTIME-CONFIG-LOGGING-WHERE" title="20.8.1. Où tracer">Section 20.8.1</a>).
  </p><div class="note"><h3 class="title">Note</h3><p>
    Lors de l'utilisation de noms de fichier statique, le serveur pourrait
    échouer lors de la réouverture du fichier de trace si la limite du nombre
    maximum de fichiers ouvert est atteint ou qu'un dépassement de la table
    de fichiers survient. Dans ce cas, les traces sont envoyées à l'ancien
    fichier de traces jusqu'à la réussite de la rotation du fichier de trace.
    Si <span class="application">logrotate</span> est configuré pour compresser le
    fichier de trace et le supprimer, le serveur pourrait perdre les messages
    tracées pendant cette fenêtre de temps. Pour éviter ce problème, vous
    pouvez configurer le collecteur de traces pour qu'il affecte
    dynamiquement les noms des fichiers de trace et utilise un script
    <code class="literal">prerotate</code> pour ignorer les fichiers de trace ouverts.
   </p></div><p>
   Une autre approche de production pour la gestion des journaux de trace est
   de les envoyer à <span class="application">syslog</span> et de laisser
   <span class="application">syslog</span> gérer la rotation des fichiers. Pour
   cela, initialisez le paramètre de configuration
   <code class="varname">log_destination</code> à <code class="literal">syslog</code>(pour tracer
   uniquement via <span class="application">syslog</span>) dans
   <code class="filename">postgresql.conf</code>. Ensuite, vous pouvez envoyer un
   signal <code class="literal">SIGHUP</code> au démon
   <span class="application">syslog</span> quand vous voulez le forcer à écrire
   dans un nouveau fichier. Si vous voulez automatiser la rotation des
   journaux, le programme <span class="application">logrotate</span> peut être
   configuré pour fonctionner avec les journaux de traces provenant de
   <span class="application">syslog</span>.
  </p><p>
   Néanmoins, sur beaucoup de systèmes, <span class="application">syslog</span>
   n'est pas très fiable, particulièrement avec les messages très gros ;
   il pourrait tronquer ou supprimer des messages au moment où vous en aurez
   le plus besoin. De plus, sur <span class="productname">Linux</span>,
   <span class="application">syslog</span> synchronisera tout message sur disque,
   amenant à des performances assez pauvres. (Vous pouvez utiliser un
   <span class="quote">« <span class="quote"><code class="literal">-</code></span> »</span> au début du nom de fichier dans le
   fichier de configuration <span class="application">syslog</span> pour désactiver
   la synchronisation.)
  </p><p>
   Notez que toutes les solutions décrites ci-dessus font attention à lancer
   de nouveaux journaux de traces à des intervalles configurables mais ils ne
   gèrent pas la suppression des vieux fichiers de traces, qui ne sont
   probablement plus très utiles. Vous voudrez probablement configurer un
   script pour supprimer périodiquement les anciens journaux. Une autre
   possibilité est de configurer le programme de rotation pour que les
   anciens journaux de traces soient écrasés de façon cyclique.
  </p><p>
   <a class="ulink" href="https://pgbadger.darold.net/" target="_top"><span class="productname">pgBadger</span></a>
   est un projet externe qui analyse les journaux applicatifs d'une façon
   très poussée. <a class="ulink" href="https://bucardo.org/check_postgres/" target="_top"><span class="productname">check_postgres</span></a>
   fournit des alertes Nagios quand des messages importants apparaissent dans
   les journaux applicatifs, mais détecte aussi de nombreux autres cas.
  </p></div></div></body></html>