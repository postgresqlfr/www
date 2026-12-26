<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.30. pg_prewarm -- précharger les données des relations dans le cache disque de PostgreSQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pgfreespacemap.html" title="F.29. pg_freespacemap -- examiner la carte des espaces libres" /><link rel="next" href="pgrowlocks.html" title="F.31. pgrowlocks -- afficher des informations sur le verrouillage d'une table" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgfreespacemap.html" title="F.29. pg_freespacemap  --  examiner la carte des espaces libres">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgrowlocks.html" title="F.31. pgrowlocks  --  afficher des informations sur le verrouillage&#10;  d'une table">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.29. pg_freespacemap  --  examiner la carte des espaces libres </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d'une table</td></tr></table></div><div class="sect1" id="PGPREWARM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL <a href="#PGPREWARM" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgprewarm.html#PGPREWARM-FUNCS">F.30.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgprewarm.html#PGPREWARM-CONFIG-PARAMS">F.30.2. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="pgprewarm.html#PGPREWARM-AUTHOR">F.30.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.41.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_prewarm</code> fournit un moyen pratique
  de charger des données des relations dans le cache de données du système
  d'exploitation ou dans le cache de données de
  <span class="productname">PostgreSQL</span>. Ce préchargement
  peut être lancé manuellement avec la fonction <code class="filename">pg_prewarm</code>,
  ou automatiquement en incluant <code class="literal">pg_prewarm</code> dans
  <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a>.
  Dans ce dernier cas, le système exécutera un processus d'arrière-plan
  (<span class="foreignphrase"><em class="foreignphrase">background worker</em></span>)
  qui enregistrera périodiquement le contenu des shared buffers
  dans un fichier nommé <code class="filename">autoprewarm.blocks</code> puis,
  après un redémarrage rechargera ces blocs en utilisant deux
  <span class="foreignphrase"><em class="foreignphrase">background workers</em></span>.
 </p><div class="sect2" id="PGPREWARM-FUNCS"><div class="titlepage"><div><div><h3 class="title">F.30.1. Fonctions <a href="#PGPREWARM-FUNCS" class="id_link">#</a></h3></div></div></div><pre class="synopsis">
pg_prewarm(regclass, mode text default 'buffer', fork text default 'main',
           first_block int8 default null,
           last_block int8 default null) RETURNS int8
  </pre><p>
   Le premier argument est la relation qui doit être préchargée. Le
   second est la méthode de préchargement à utiliser,
   comme décrit plus bas. Le troisième argument correspond au type de
   fichier à précharger (généralement <code class="literal">main</code>). Le quatrième
   argument est le numéro du premier bloc à précharger
   (<code class="literal">NULL</code> est accepté comme synonyme de zéro). Le cinquième
   argument correspond au dernier numéro de bloc à précharger
   (<code class="literal">NULL</code> signifie que l'on précharge jusqu'au dernier bloc
   dans la relation). La valeur retournée correspond au nombre de blocs
   préchargés.
  </p><p>
   Il y a trois méthodes de préchargement disponibles.
   <code class="literal">prefetch</code> envoie une requête de prélecture asynchrone au
   système d'exploitation si celui-ci le supporte ou sinon renvoie une erreur.
   <code class="literal">read</code> lit l'intervalle de blocs demandé. Contrairement à
   <code class="literal">prefetch</code>, toutes les plateformes et options de compilation
   le supportent, mais cette méthode peut être plus lente.
   <code class="literal">buffer</code> lit l'intervalle de blocs demandé pour le charger
   dans le cache de données de la base.
  </p><p>
   Il est à noter qu'avec n'importe laquelle de ces méthodes, tenter de
   précharger plus de blocs qu'il n'est possible de mettre en cache  --  par
   le système d'exploitation en utilisant <code class="literal">prefetch</code> ou
   <code class="literal">read</code>, ou par <span class="productname">PostgreSQL</span> en
   utilisant <code class="literal">buffer</code>  --  aura probablement pour effet
   d'expulser du cache les blocs des numéros inférieurs au fur et à mesure que
   les blocs des numéros supérieurs seront lus. De plus, les données
   préchargées ne bénéficient d'aucune protection spécifique contre l'éviction
   du cache. Il est donc possible que d'autres activités du
   système d'exploitation puissent évincer du cache les données fraîchement
   préchargées peu après leur lecture. Pour toutes ces
   raisons, le préchargement est typiquement plus utile au démarrage, quand
   les caches sont majoritairement vides.
  </p><pre class="synopsis">
autoprewarm_start_worker() RETURNS void
  </pre><p>
   Lance autoprewarm, le worker principal. Normalement cela est automatique,
   mais ce peut être utile si le préchauffage automatique n'était pas configuré au
   démarrage du serveur et que vous voulez démarrer le worker plus tard.
  </p><pre class="synopsis">
autoprewarm_dump_now() RETURNS int8
  </pre><p>
   Met à jour <code class="filename">autoprewarm.blocks</code> immédiatement. Ce peut
   être utile si le worker autoprewarm worker ne fonctionne pas mais que vous
   prévoyez de le lancer après le prochain redémarrage.
   La valeur retournée est le nombre d'enregistrements écrits dans
   <code class="filename">autoprewarm.blocks</code>.
  </p></div><div class="sect2" id="PGPREWARM-CONFIG-PARAMS"><div class="titlepage"><div><div><h3 class="title">F.30.2. Paramètres de configuration <a href="#PGPREWARM-CONFIG-PARAMS" class="id_link">#</a></h3></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">pg_prewarm.autoprewarm</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.41.5.2.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      Contrôle si le serveur doit lancer le worker autoprewarm.
      La valeur par défaut est « on ». Ce paramètre ne peut être positionné
      qu'au démarrage du serveur.
     </p></dd></dl></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">pg_prewarm.autoprewarm_interval</code> (<code class="type">integer</code>)
     <a id="id-1.11.7.41.5.3.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      Il s'agit de l'intervalle entre les mises à jour de
      <code class="literal">autoprewarm.blocks</code>.
      La valeur par défaut est de 300 secondes. Si la valeur est 0, le fichier
      ne sera pas écrit à intervalles réguliers, mais seulement à l'extinction
      du serveur.
     </p></dd></dl></div><p>
   Ces paramètres doivent être configurés dans le fichier
   <code class="filename">postgresql.conf</code>. Un cas d'usage typique serait :
  </p><pre class="programlisting">
# postgresql.conf
shared_preload_libraries = 'pg_prewarm'

pg_prewarm.autoprewarm = true
pg_prewarm.autoprewarm_interval = 300s
  </pre></div><div class="sect2" id="PGPREWARM-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.30.3. Auteur <a href="#PGPREWARM-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Robert Haas <code class="email">&lt;<a class="email" href="mailto:rhaas@postgresql.org">rhaas@postgresql.org</a>&gt;</code>
  </p></div></div></div></body></html>