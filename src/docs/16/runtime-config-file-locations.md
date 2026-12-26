<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>20.2. Emplacement des fichiers</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="config-setting.html" title="20.1. Paramètres de configuration" /><link rel="next" href="runtime-config-connection.html" title="20.3. Connexions et authentification" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Emplacement des fichiers</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="config-setting.html" title="20.1. Paramètres de configuration">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-connection.html" title="20.3. Connexions et authentification">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.1. Paramètres de configuration </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.3. Connexions et authentification</td></tr></table></div><div class="sect1" id="RUNTIME-CONFIG-FILE-LOCATIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">20.2. Emplacement des fichiers <a href="#RUNTIME-CONFIG-FILE-LOCATIONS" class="id_link">#</a></h2></div></div></div><p>
 En plus du fichier <code class="filename">postgresql.conf</code> déjà mentionné,
 <span class="productname">PostgreSQL</span> utilise deux autres fichiers de
 configuration éditables manuellement. Ces fichiers contrôlent
 l'authentification du client (leur utilisation est discutée dans le
 <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a>). Par défaut, les trois fichiers de
 configuration sont stockés dans le répertoire data du cluster de bases
 de données. Les paramètres décrits dans cette section permettent de
 déplacer les fichiers de configuration. Ce qui peut en faciliter
 l'administration. Il est, en particulier, souvent plus facile de
 s'assurer que les fichiers de configuration sont correctement sauvegardés
 quand ils sont conservés à part.
</p><div class="variablelist"><dl class="variablelist"><dt id="GUC-DATA-DIRECTORY"><span class="term"><code class="varname">data_directory</code> (<code class="type">string</code>)</span> <a href="#GUC-DATA-DIRECTORY" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.1.2.1" class="indexterm"></a><p>
    Indique le répertoire à utiliser pour le stockage des données.
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd><dt id="GUC-CONFIG-FILE"><span class="term"><code class="varname">config_file</code> (<code class="type">string</code>)</span> <a href="#GUC-CONFIG-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.2.2.1" class="indexterm"></a><p>
    Indique le fichier de configuration principal du serveur
    (appelé <code class="filename">postgresql.conf</code>). Ce paramètre
    ne peut être initialisé que sur la ligne de commande de
    <code class="command">postgres</code>.
   </p></dd><dt id="GUC-HBA-FILE"><span class="term"><code class="varname">hba_file</code> (<code class="type">string</code>)</span> <a href="#GUC-HBA-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.3.2.1" class="indexterm"></a><p>
    Indique le fichier de configuration de l'authentification
    fondée sur l'hôte (appelé <code class="filename">pg_hba.conf</code>).
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd><dt id="GUC-IDENT-FILE"><span class="term"><code class="varname">ident_file</code> (<code class="type">string</code>)</span> <a href="#GUC-IDENT-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.4.2.1" class="indexterm"></a><p>
    Indique le fichier de configuration pour la correspondance des
    noms d'utilisateurs, fichier appelé
    <code class="filename">pg_ident.conf</code>). Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour plus de détails.
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd><dt id="GUC-EXTERNAL-PID-FILE"><span class="term"><code class="varname">external_pid_file</code> (<code class="type">string</code>)</span> <a href="#GUC-EXTERNAL-PID-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.5.2.1" class="indexterm"></a><p>
    Indique le nom d'un fichier supplémentaire d'identifiant de
    processus (PID) créé par le serveur à l'intention des
    programmes d'administration du serveur.
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd></dl></div><p>
 Dans une installation par défaut, aucun des paramètres ci-dessus n'est
 configuré explicitement. À la place, le répertoire des données est
 indiqué par l'option <code class="option">-D</code> en ligne de commande ou par
 la variable d'environnement <code class="envar">PGDATA</code>. Les fichiers de
 configuration sont alors tous disponibles dans le répertoire des données.
</p><p>
 Pour conserver les fichiers de configuration dans un répertoire
 différent de data, l'option <code class="option">-D</code> de la ligne de
 commande <code class="command">postgres</code>
 ou la variable d'environnement <code class="envar">PGDATA</code> doit pointer sur le
 répertoire contenant les fichiers de configuration. Le paramètre
 <code class="varname">data_directory</code> doit alors être configuré dans le
 fichier <code class="filename">postgresql.conf</code> (ou sur la ligne de commande) pour
 préciser où est réellement situé le répertoire des données.
 <code class="varname">data_directory</code> surcharge <code class="option">-D</code> et
 <code class="envar">PGDATA</code> pour l'emplacement du répertoire des données,
 mais pas pour l'emplacement des fichiers de configuration.
</p><p>
 les noms des fichiers de configuration et leur emplacement peuvent
 être indiqués individuellement en utilisant les
 paramètres <code class="varname">config_file</code>, <code class="varname">hba_file</code> et/ou
 <code class="varname">ident_file</code>. <code class="varname">config_file</code> ne peut être
 indiqué que sur la ligne de commande de <code class="command">postgres</code>
 mais les autres peuvent être placés dans le fichier de configuration
 principal. Si les trois paramètres et <code class="varname">data_directory</code> sont
 configurés explicitement, alors il n'est pas nécessaire d'indiquer
 <code class="option">-D</code> ou <code class="envar">PGDATA</code>.
</p><p>
 Lors de la configuration de ces paramètres, un chemin relatif est
 interprété d'après le répertoire d'où est lancé <code class="command">postgres</code>.
</p></div></div></body></html>