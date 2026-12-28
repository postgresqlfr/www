---
title: "F.30. pg_prewarm -- précharger les données des relations dans le cache disque de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/pgprewarm.html">17</a> / <a href="../16/pgprewarm.html">16</a> / <a href="../15/pgprewarm.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgoverexplain.html" title="F.29. pg_overexplain  --  permet à EXPLAIN d&#x27;afficher encore plus de détails"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.29. pg_overexplain  --  permet à EXPLAIN d&#x27;afficher encore plus de détails</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgprewarm.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgrowlocks.html" title="F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table">F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.30\. pg\_prewarm \-\- précharger les données des relations dans le cache disque de PostgreSQL { id="PGPREWARM" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgprewarm.html#PGPREWARM-FUNCS">F.30.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgprewarm.html#PGPREWARM-CONFIG-PARAMS">F.30.2. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="pgprewarm.html#PGPREWARM-AUTHOR">F.30.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.41.2" class="indexterm"></a><p>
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
 </p></div>

### F\.30\.1\. Fonctions { id="PGPREWARM-FUNCS" }

<div class="pgContent"><pre class="synopsis">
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
  </p></div>

### F\.30\.2\. Paramètres de configuration { id="PGPREWARM-CONFIG-PARAMS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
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
  </pre></div>

### F\.30\.3\. Auteur { id="PGPREWARM-AUTHOR" }

<div class="pgContent"><p>
   Robert Haas <code class="email">&lt;<a class="email" href="mailto:rhaas@postgresql.org">rhaas@postgresql.org</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgoverexplain.html" title="F.29. pg_overexplain  --  permet à EXPLAIN d&#x27;afficher encore plus de détails"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.29. pg_overexplain  --  permet à EXPLAIN d&#x27;afficher encore plus de détails</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgprewarm.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgrowlocks.html" title="F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table">F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d&#x27;une table <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/pgprewarm.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgprewarm.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
