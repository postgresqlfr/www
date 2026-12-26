<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.5. basebackup_to_shell -- module d'exemple "shell" pour pg_basebackup</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auto-explain.html" title="F.4. auto_explain" /><link rel="next" href="basic-archive.html" title="F.6. basic_archive -- module d'exemple pour l'archivage des journaux de transactions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">basebackup_to_shell  --  module d'exemple "shell" pour pg_basebackup</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auto-explain.html" title="F.4. auto_explain">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="basic-archive.html" title="F.6. basic_archive  --  module d'exemple pour l'archivage des journaux&#10;  de transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.4. auto_explain </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.6. basic_archive  --  module d'exemple pour l'archivage des journaux
  de transactions</td></tr></table></div><div class="sect1" id="BASEBACKUP-TO-SHELL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.5. basebackup_to_shell  --  module d'exemple "shell" pour pg_basebackup <a href="#BASEBACKUP-TO-SHELL" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="basebackup-to-shell.html#BASEBACKUP-TO-SHELL-CONFIGURATION-PARAMETERS">F.5.1. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="basebackup-to-shell.html#BASEBACKUP-TO-SHELL-AUTHOR">F.5.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.16.2" class="indexterm"></a><p>
  <code class="filename">basebackup_to_shell</code> ajoute une méthode de sauvegarde
  personnalisée nommée <code class="literal">shell</code>. Elle permet de lancer
  <code class="command">pg_basebackup --target=shell</code> ou, selon la configuration
  du module, <code class="command">pg_basebackup
  --target=shell:<em class="replaceable"><code>CHAINE_DETAILS</code></em></code>,
  ce qui provoquera l'exécution sur le serveur, pour chaque archive tar
  générée par la sauvegarde, d'une commande choisie par l'administrateur.
  La commande recevra le contenu de l'archive sur son entrée standard.
 </p><p>
  Ce module est d'abord un exemple de la manière de créer de nouvelles
  cibles de sauvegarde par un module d'extension ; mais, dans certains
  scénarios, il peut avoir son utilité propre.
  Pour fonctionner, ce module doit être chargé via
  <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a> ou
  <a class="xref" href="runtime-config-client.html#GUC-LOCAL-PRELOAD-LIBRARIES">local_preload_libraries</a>.
 </p><div class="sect2" id="BASEBACKUP-TO-SHELL-CONFIGURATION-PARAMETERS"><div class="titlepage"><div><div><h3 class="title">F.5.1. Paramètres de configuration <a href="#BASEBACKUP-TO-SHELL-CONFIGURATION-PARAMETERS" class="id_link">#</a></h3></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">basebackup_to_shell.command</code> (<code class="type">string</code>)
     <a id="id-1.11.7.16.5.2.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      La commande à exécuter par le serveur, pour chaque archive générée
      par le processus de sauvegarde.
      Si <code class="literal">%f</code> apparaît dans la chaîne de la commande,
      il sera remplacé par le nom de l'archive (par exemple
      <code class="literal">base.tar</code>).
      Si <code class="literal">%d</code> apparaît,
      il sera remplacé par la cible précisée par l'utilisateur.
      Une cible est requise si <code class="literal">%d</code> apparaît dans la
      chaîne, et interdite sinon.
      Pour des raisons de sécurité, elle ne peut contenir que des
      caractères alphanumériques.
      Si <code class="literal">%%</code> apparaît dans la chaîne,
      il sera remplacé par un seul <code class="literal">%</code>.
      Une erreur est levée si un <code class="literal">%</code> apparaît
      suivi d'un autre caractère que ceux ci-dessus, ou en bout de chaîne.
     </p></dd><dt><span class="term">
     <code class="varname">basebackup_to_shell.required_role</code> (<code class="type">string</code>)
     <a id="id-1.11.7.16.5.2.2.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      Le rôle nécessaire pour utiliser la cible
      <code class="literal">shell</code>. S'il n'est pas précisé, n'importe quel utilisateur
      de réplication peut utiliser cette cible de sauvegarde.
     </p></dd></dl></div></div><div class="sect2" id="BASEBACKUP-TO-SHELL-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.5.2. Auteur <a href="#BASEBACKUP-TO-SHELL-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Robert Haas <code class="email">&lt;<a class="email" href="mailto:rhaas@postgresql.org">rhaas@postgresql.org</a>&gt;</code>
  </p></div></div></div></body></html>