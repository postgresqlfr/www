<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.1. adminpack -- outils pour pgAdmin</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis" /><link rel="next" href="amcheck.html" title="F.2. amcheck -- outils pour vérifier la cohérence des tables et index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">adminpack  --  outils pour pgAdmin</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="amcheck.html" title="F.2. amcheck  --  outils pour vérifier la cohérence des tables et index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe F. Modules et extensions supplémentaires fournis </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.2. amcheck  --  outils pour vérifier la cohérence des tables et index</td></tr></table></div><div class="sect1" id="ADMINPACK"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.1. adminpack  --  outils pour pgAdmin <a href="#ADMINPACK" class="id_link">#</a></h2></div></div></div><a id="id-1.11.7.12.2" class="indexterm"></a><p>
  L'<code class="filename">adminpack</code> fournit un certain nombre de fonctions de
  support que <span class="application">pgAdmin</span> ou d'autres outils de gestion
  et d'administration peuvent utiliser pour fournir des fonctionnalités
  supplémentaires, comme la gestion à distance de journaux applicatifs.
  L'utilisation de toutes ces fonctions est seulement autorisée aux
  superutilisateurs par défaut mais peut être autorisée à d'autres
  utilisateurs en utilisant la commande <code class="command">GRANT</code>.
 </p><p>
  Les fonctions affichées dans <a class="xref" href="adminpack.html#FUNCTIONS-ADMINPACK-TABLE" title="Tableau F.1. Fonctions de adminpack">Tableau F.1</a>
  fournissent des accès en écriture aux fichiers de la machine hébergeant le
  serveur. (Voir aussi les fonctions dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-GENFILE-TABLE" title="Tableau 9.101. Fonctions génériques d'accès aux fichiers">Tableau 9.101</a>, qui fournissent des accès en
  lecture seule.) Seuls les fichiers du répertoire principal de l'instance
  sont accessibles, sauf si l'utilisateur a l'attribut SUPERUSER ou fait
  partie des rôles <code class="literal">pg_read_server_files</code> ou
  <code class="literal">pg_write_server_files</code>, suivant la
  fonction. Les chemins relatifs et absolus sont permis.
 </p><div class="table" id="FUNCTIONS-ADMINPACK-TABLE"><p class="title"><strong>Tableau F.1. Fonctions de <code class="filename">adminpack</code></strong></p><div class="table-contents"><table class="table" summary="Fonctions de adminpack" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">pg_catalog.pg_file_write</code> ( <em class="parameter"><code>filename</code></em> <code class="type">text</code>, <em class="parameter"><code>data</code></em> <code class="type">text</code>, <em class="parameter"><code>append</code></em> <code class="type">boolean</code> )
       → <code class="returnvalue">bigint</code>
      </p>
      <p>
       Écrit dans un fichier
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">pg_catalog.pg_file_sync</code> ( <em class="parameter"><code>filename</code></em> <code class="type">text</code> )
       → <code class="returnvalue">void</code>
      </p>
      <p>
       Vide un fichier ou un répertoire sur disque.
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">pg_catalog.pg_file_rename</code> ( <em class="parameter"><code>oldname</code></em> <code class="type">text</code>, <em class="parameter"><code>newname</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>archivename</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Renomme un fichier
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">pg_catalog.pg_file_unlink</code> ( <em class="parameter"><code>filename</code></em> <code class="type">text</code> )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Supprime un fichier.
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">pg_catalog.pg_logdir_ls</code> ()
       → <code class="returnvalue">setof record</code>
      </p>
      <p>
       Liste les fichiers de trace du répertoire précisé par <code class="varname">log_directory</code>.
      </p></td></tr></tbody></table></div></div><br class="table-break" /><a id="id-1.11.7.12.6" class="indexterm"></a><p>
  <code class="function">pg_file_write</code> écrit les données indiquées par le
  paramètre <em class="parameter"><code>data</code></em> dans le fichier indiqué par le
  paramètre <em class="parameter"><code>filename</code></em>. Si le paramètre
  <em class="parameter"><code>append</code></em> vaut false, le fichier ne doit pas déjà
  exister. S'il vaut true, le fichier peut déjà exister et les données y
  seront ajoutées. Renvoit le nombre d'octets écrits.
 </p><a id="id-1.11.7.12.8" class="indexterm"></a><p>
  <code class="function">pg_file_sync</code> synchronise sur disque le fichier ou le
  répertoire indiqué d'après son <em class="parameter"><code>filename</code></em>. Une erreur
  est renvoyée en cas d'échec (par exemple si le fichier indiqué n'est pas
  présent). Notez que <a class="xref" href="runtime-config-error-handling.html#GUC-DATA-SYNC-RETRY">data_sync_retry</a> n'a pas d'effet
  sur cette fonction, et de ce fait, une erreur de niveau PANIC ne sera pas
  renvoyée même en cas d'échec pour synchroniser les fichiers de la base.
 </p><a id="id-1.11.7.12.10" class="indexterm"></a><p>
  <code class="function">pg_file_rename</code> renomme un fichier. Si
  <em class="parameter"><code>archivename</code></em> est omis ou vaut NULL, il renomme
  simplement <em class="parameter"><code>oldname</code></em> en <em class="parameter"><code>newname</code></em>
  (qui ne doit pas déjà exister). Si <em class="parameter"><code>archivename</code></em> est
  fourni, il renomme tout d'abord <em class="parameter"><code>newname</code></em> en
  <em class="parameter"><code>archivename</code></em> (qui ne doit pas déjà exister), puis il
  renomme <em class="parameter"><code>oldname</code></em> en <em class="parameter"><code>newname</code></em>. En
  cas d'échec à la deuxième étape, il essaiera de renommer
  <em class="parameter"><code>archivename</code></em> en <em class="parameter"><code>newname</code></em> avant
  de renvoyer l'erreur. Renvoit true en cas de succès, false si les fichiers
  sources ne sont pas présents ou modifiables. Dans tous les autres cas, elle
  renvoit une erreur.
 </p><a id="id-1.11.7.12.12" class="indexterm"></a><p>
  <code class="function">pg_file_unlink</code> supprime le fichier indiqué. Renvoit
  true en cas de succès, false si le fichier spécifié n'est pas présent ou si
  l'appel à <code class="function">unlink()</code> échoue. Dans tous les autres cas,
  elle renvoit une erreur.
 </p><a id="id-1.11.7.12.14" class="indexterm"></a><p>
  <code class="function">pg_logdir_ls</code> renvoit l'horodatage et le chemin de tous
  les journaux applicatifs stockés dans le répertoire indiqué par le
  paramètre <a class="xref" href="runtime-config-logging.html#GUC-LOG-DIRECTORY">log_directory</a>. Le paramètre <a class="xref" href="runtime-config-logging.html#GUC-LOG-FILENAME">log_filename</a> doit avoir sa configuration par défaut
  (<code class="literal">postgresql-%Y-%m-%d_%H%M%S.log</code>) pour utiliser cette
  fonction.
 </p></div></div></body></html>