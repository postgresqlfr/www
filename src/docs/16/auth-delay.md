<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.3. auth_delay</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="amcheck.html" title="F.2. amcheck -- outils pour vérifier la cohérence des tables et index" /><link rel="next" href="auto-explain.html" title="F.4. auto_explain" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">auth_delay</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="amcheck.html" title="F.2. amcheck  --  outils pour vérifier la cohérence des tables et index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auto-explain.html" title="F.4. auto_explain">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.2. amcheck  --  outils pour vérifier la cohérence des tables et index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.4. auto_explain</td></tr></table></div><div class="sect1" id="AUTH-DELAY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.3. auth_delay <a href="#AUTH-DELAY" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="auth-delay.html#AUTH-DELAY-CONFIGURATION-PARAMETERS">F.3.1. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="auth-delay.html#AUTH-DELAY-AUTHOR">F.3.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.14.2" class="indexterm"></a><p>
  <code class="filename">auth_delay</code> demande au serveur d'observer une brève pause
  avant de rapporter une erreur d'authentification. Cela rend les attaques par
  force brute plus difficiles. Notez que cela n'empêche en rien les attaques
  par déni de service et pourrait même les exacerber car les processus
  qui attendent de rapporter l'échec d'authentification consomment toujours des
  connexions.
 </p><p>
  Pour fonctionner, ce module doit être chargé via le paramètre
  <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a> dans <code class="filename">postgresql.conf</code>.
 </p><div class="sect2" id="AUTH-DELAY-CONFIGURATION-PARAMETERS"><div class="titlepage"><div><div><h3 class="title">F.3.1. Paramètres de configuration <a href="#AUTH-DELAY-CONFIGURATION-PARAMETERS" class="id_link">#</a></h3></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">auth_delay.milliseconds</code> (<code class="type">integer</code>)
     <a id="id-1.11.7.14.5.2.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      Le nombre de millisecondes à attendre avant de rapporter une erreur
      d'authentification. La valeur par défaut est 0.
     </p></dd></dl></div><p>
   Ces paramètres doivent être configurés dans le fichier
   <code class="filename">postgresql.conf</code>.
   Voici un exemple typique d'utilisation :
  </p><pre class="programlisting">
# postgresql.conf
shared_preload_libraries = 'auth_delay'

auth_delay.milliseconds = '500'
  </pre></div><div class="sect2" id="AUTH-DELAY-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.3.2. Auteur <a href="#AUTH-DELAY-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   KaiGai Kohei <code class="email">&lt;<a class="email" href="mailto:kaigai@ak.jp.nec.com">kaigai@ak.jp.nec.com</a>&gt;</code>
  </p></div></div></div></body></html>