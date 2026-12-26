<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.4. auto_explain</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-delay.html" title="F.3. auth_delay" /><link rel="next" href="basebackup-to-shell.html" title="F.5. basebackup_to_shell -- module d'exemple &quot;shell&quot; pour pg_basebackup" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">auto_explain</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-delay.html" title="F.3. auth_delay">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="basebackup-to-shell.html" title="F.5. basebackup_to_shell  --  module d'exemple &quot;shell&quot; pour pg_basebackup">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.3. auth_delay </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.5. basebackup_to_shell  --  module d'exemple "shell" pour pg_basebackup</td></tr></table></div><div class="sect1" id="AUTO-EXPLAIN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.4. auto_explain <a href="#AUTO-EXPLAIN" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="auto-explain.html#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS">F.4.1. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="auto-explain.html#AUTO-EXPLAIN-EXAMPLE">F.4.2. Exemple</a></span></dt><dt><span class="sect2"><a href="auto-explain.html#AUTO-EXPLAIN-AUTHOR">F.4.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.15.2" class="indexterm"></a><p>
  Le module <code class="filename">auto_explain</code> fournit un moyen de tracer les
  plans d'exécution des requêtes lentes automatiquement, sans qu'il soit
  nécessaire de lancer <a class="xref" href="sql-explain.html" title="EXPLAIN"><span class="refentrytitle">EXPLAIN</span></a> manuellement. C'est
  particulièrement utile pour repérer les requêtes non optimisées sur de
  grosses applications.
 </p><p>
  Le module ne fournit pas de fonctions accessibles par SQL. Pour l'utiliser,
  il suffit de le charger sur le serveur. Il peut être chargé dans une session
  individuelle :

  </p><pre class="programlisting">
    LOAD 'auto_explain';
  </pre><p>

  (Seul le superutilisateur peut le faire.) Une utilisation plus commune est
  de le précharger dans certaines ou toutes les sessions, en incluant
  <code class="literal">auto_explain</code> dans <a class="xref" href="runtime-config-client.html#GUC-SESSION-PRELOAD-LIBRARIES">session_preload_libraries</a> ou dans <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a> dans le fichier
  <code class="filename">postgresql.conf</code>. Il est alors possible de récupérer les
  requêtes lentes non prévues, quel que soit le moment où elles se produisent.
  Évidemment, il y a un prix à payer pour cela.
 </p><div class="sect2" id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS"><div class="titlepage"><div><div><h3 class="title">F.4.1. Paramètres de configuration <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS" class="id_link">#</a></h3></div></div></div><p>
   Plusieurs paramètres de configuration contrôlent le comportement
   d'<code class="filename">auto_explain</code>. Le comportement par défaut est de ne
   rien faire. Il est donc nécessaire de préciser au minimum
   <code class="varname">auto_explain.log_min_duration</code> pour obtenir un résultat.
  </p><div class="variablelist"><dl class="variablelist"><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-MIN-DURATION"><span class="term">
     <code class="varname">auto_explain.log_min_duration</code> (<code class="type">integer</code>)
     <a id="id-1.11.7.15.5.3.1.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-MIN-DURATION" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_min_duration</code> est la durée minimale
      d'exécution d'une requête (en millisecondes) à partir de laquelle le
      plan d'exécution sera tracé. La positionner à <code class="literal">0</code> trace
      tous les plans. <code class="literal">-1</code> (la valeur par défaut) désactive
      l'écriture des plans. Par exemple, si vous la positionnez à
      <code class="literal">250ms</code>, tous les ordres qui durent 250 ms ou plus
      seront tracés. Seuls les superutilisateurs peuvent modifier ce
      paramétrage.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-PARAMETER-MAX-LENGTH"><span class="term">
     <code class="varname">auto_explain.log_parameter_max_length</code> (<code class="type">integer</code>)
     <a id="id-1.11.7.15.5.3.2.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-PARAMETER-MAX-LENGTH" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_parameter_max_length</code> contrôle la
      trace des valeurs des paramètres de la requête. Une valeur de
      <code class="literal">-1</code> (correspondant à la valeur par défaut) trace les
      valeurs en complet. <code class="literal">0</code> désactive la trace des valeurs
      des paramètres. Une valeur supérieure à zéro tronque chaque valeur de
      paramètre de ce nombre d'octets. Seuls les superutilisateurs peuvent
      modifier ce paramétrage.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-ANALYZE"><span class="term">
     <code class="varname">auto_explain.log_analyze</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.3.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-ANALYZE" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_analyze</code> entraîne l'écriture du
      résultat de <code class="command">EXPLAIN ANALYZE</code>, à la place du résultat
      de <code class="command">EXPLAIN</code>, lorsqu'un plan d'exécution est tracé. Ce
      paramètre est désactivé par défaut. Seuls les superutilisateurs peuvent
      modifier ce paramètre.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Lorsque ce paramètre est activé, un chronométrage par nœud du
       plan est calculé pour tous les ordres exécutés, qu'ils durent
       suffisamment longtemps pour être réellement tracés, ou non. Ceci peut
       avoir des conséquences très négatives sur les performances. Désactiver
       <code class="varname">auto_explain.log_timing</code> améliore les performances au
       prix d'une diminution des informations.
      </p></div></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-BUFFERS"><span class="term">
     <code class="varname">auto_explain.log_buffers</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.4.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-BUFFERS" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_buffers</code> contrôle l'affichage des
      statistiques d'utilisation du cache disque de PostgreSQL dans la trace
      d'un plan d'exécution ; il s'agit de l'équivalent de l'option
      <code class="literal">BUFFERS</code> de la commande <code class="command">EXPLAIN</code>. Ce
      paramètre n'a pas d'effet tant que
      <code class="varname">auto_explain.log_analyze</code> n'est pas activé. Il est
      désactivé par défaut.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-WAL"><span class="term">
     <code class="varname">auto_explain.log_wal</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.5.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-WAL" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_wal</code> contrôle l'affichage des
      statistiques d'utilisation des journaux de transaction  lorsqu'un plan
      d'exécution est tracé ; il s'agit de l'équivalent de l'option
      <code class="literal">WAL</code>  pour la commande <code class="command">EXPLAIN</code>. Ce
      paramètre n'a pas d'effet tant que
      <code class="varname">auto_explain.log_analyze</code> n'est pas activé. Ce
      paramètre est désactivé par défaut. Seuls les superutilisateurs peuvent
      modifier la valeur de ce paramètre.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-TIMING"><span class="term">
     <code class="varname">auto_explain.log_timing</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.6.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-TIMING" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_timing</code> contrôle l'affichage du
      chronométrage de chaque nœud lorsqu'un plan d'exécution est tracé ;
      il s'agit de l'équivalent de l'option <code class="literal">TIMING</code> pour la
      commande <code class="command">EXPLAIN</code>. La surcharge occasionnée par la
      lecture répétée de l'horloge système peut ralentir significativement
      l'exécution des requêtes sur certains systèmes. De ce fait, il peut être
      utile de désactiver ce paramètre quand seul le nombre de lignes exacts
      importe. Ce paramètre n'a pas d'effet tant que
      <code class="varname">auto_explain.log_analyze</code> n'est pas activé. Il est
      désactivé par défaut. Seuls les superutilisateurs peuvent modifier la
      valeur de ce paramètre.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-TRIGGERS"><span class="term">
     <code class="varname">auto_explain.log_triggers</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.7.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-TRIGGERS" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_triggers</code> entraîne la prise en compte
      des statistiques d'exécution des triggers quand un plan d'exécution est
      tracé. Ce paramètre n'a pas d'effet tant que
      <code class="varname">auto_explain.log_analyze</code> n'est pas activé. Il est
      désactivé par défaut. Seuls les superutilisateurs peuvent modifier la
      valeur de ce paramètre.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-VERBOSE"><span class="term">
     <code class="varname">auto_explain.log_verbose</code> (<code class="type">enum</code>)
     <a id="id-1.11.7.15.5.3.8.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-VERBOSE" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_verbose</code> contrôle l'affichage des
      détails quand un plan d'exécution est tracé ; il s'agit de
      l'équivalent de l'option <code class="literal">VERBOSE</code> pour la commande
      <code class="command">EXPLAIN</code>. Ce paramètre est désactivé par défaut.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-SETTINGS"><span class="term">
     <code class="varname">auto_explain.log_settings</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.9.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-SETTINGS" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_settings</code> contrôle quelles
      informations sont affichées à propos des options de configuration
      modifiées au moment où le plan est tracé. Ne sont incluses dans la sortie
      que les options impactant la planification de requêtes avec des valeurs
      différentes des défauts intégrés à PostgreSQL. Ce paramètre est
      désactivé par défaut. Seuls les superutilisateurs peuvent le changer.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-FORMAT"><span class="term">
     <code class="varname">auto_explain.log_format</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.10.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-FORMAT" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_format</code> sélectionne le format de
      sortie utilisé par la commande <code class="command">EXPLAIN</code>. Les valeurs
      autorisées sont <code class="literal">text</code>, <code class="literal">xml</code>,
      <code class="literal">json</code> et <code class="literal">yaml</code>. Le format par défaut
      est le texte brut.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-LEVEL"><span class="term">
     <code class="varname">auto_explain.log_level</code> (<code class="type">enum</code>)
     <a id="id-1.11.7.15.5.3.11.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-LEVEL" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_level</code> sélectionne le niveau de trace
      à partir duquel auto_explain va tracer le plan. Les valeurs valides sont
      <code class="literal">DEBUG5</code>, <code class="literal">DEBUG4</code>,
      <code class="literal">DEBUG3</code>, <code class="literal">DEBUG2</code>,
      <code class="literal">DEBUG1</code>, <code class="literal">INFO</code>,
      <code class="literal">NOTICE</code>, <code class="literal">WARNING</code>, et
      <code class="literal">LOG</code>. Le défaut est <code class="literal">LOG</code>. Seuls les
      superutilisateurs peuvent changer ce paramètre.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-NESTED-STATEMENTS"><span class="term">
     <code class="varname">auto_explain.log_nested_statements</code> (<code class="type">boolean</code>)
     <a id="id-1.11.7.15.5.3.12.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-LOG-NESTED-STATEMENTS" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.log_nested_statements</code> entraîne la prise
      en compte des ordres imbriqués (les requêtes exécutées dans une
      fonction) dans la trace. Quand il est désactivé, seuls les plans
      d'exécution de plus haut niveau sont tracés. Ce paramètre est désactivé
      par défaut. Seuls les superutilisateurs peuvent modifier ce paramètre.
     </p></dd><dt id="AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-SAMPLE-RATE"><span class="term">
     <code class="varname">auto_explain.sample_rate</code> (<code class="type">real</code>)
     <a id="id-1.11.7.15.5.3.13.1.3" class="indexterm"></a>
    </span> <a href="#AUTO-EXPLAIN-CONFIGURATION-PARAMETERS-SAMPLE-RATE" class="id_link">#</a></dt><dd><p>
      <code class="varname">auto_explain.sample_rate</code> force auto_explain à tracer
      le plan d'exécution que d'une fraction des requêtes de chaque session.
      La valeur par défaut est de 1, autrement dit toutes les requêtes. Dans
      le cas de requêtes imbriquées, soit toutes se voient tracées leur plan,
      soit aucune. Seuls les superutilisateurs peuvent modifier ce paramètre.
     </p></dd></dl></div><p>
   D'ordinaire, ces paramètres sont configurés dans le fichier
   <code class="filename">postgresql.conf</code> mais les superutilisateurs peuvent les
   modifier en ligne pour leur propres sessions. Voici un exemple typique
   d'utilisation :
  </p><pre class="programlisting">
# postgresql.conf
session_preload_libraries = 'auto_explain'

auto_explain.log_min_duration = '3s'
</pre></div><div class="sect2" id="AUTO-EXPLAIN-EXAMPLE"><div class="titlepage"><div><div><h3 class="title">F.4.2. Exemple <a href="#AUTO-EXPLAIN-EXAMPLE" class="id_link">#</a></h3></div></div></div><pre class="programlisting">
postgres=# LOAD 'auto_explain';
postgres=# SET auto_explain.log_min_duration = 0;
postgres=# SET auto_explain.log_analyze = true;
postgres=# SELECT count(*)
    FROM pg_class, pg_index
    WHERE oid = indrelid AND indisunique;
</pre><p>
   Ceci devrait produire un résultat de ce style dans les journaux applicatifs :
  </p><pre class="screen">
  LOG:  duration: 3.651 ms  plan:
    Query Text: SELECT count(*)
                FROM pg_class, pg_index
               WHERE oid = indrelid AND indisunique;
    Aggregate  (cost=16.79..16.80 rows=1 width=0) (actual time=3.626..3.627 rows=1 loops=1)
      -&gt;  Hash Join  (cost=4.17..16.55 rows=92 width=0) (actual time=3.349..3.594 rows=92 loops=1)
            Hash Cond: (pg_class.oid = pg_index.indrelid)
            -&gt;  Seq Scan on pg_class  (cost=0.00..9.55 rows=255 width=4) (actual time=0.016..0.140 rows=255 loops=1)
            -&gt;  Hash  (cost=3.02..3.02 rows=92 width=4) (actual time=3.238..3.238 rows=92 loops=1)
                  Buckets: 1024  Batches: 1  Memory Usage: 4kB
                  -&gt;  Seq Scan on pg_index  (cost=0.00..3.02 rows=92 width=4) (actual time=0.008..3.187 rows=92 loops=1)
                        Filter: indisunique
</pre></div><div class="sect2" id="AUTO-EXPLAIN-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.4.3. Auteur <a href="#AUTO-EXPLAIN-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Takahiro Itagaki <code class="email">&lt;<a class="email" href="mailto:itagaki.takahiro@oss.ntt.co.jp">itagaki.takahiro@oss.ntt.co.jp</a>&gt;</code>
  </p></div></div></div></body></html>