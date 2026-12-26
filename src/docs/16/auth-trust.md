<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.4. Authentification trust</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-methods.html" title="21.3. Méthodes d'authentification" /><link rel="next" href="auth-password.html" title="21.5. Authentification par mot de passe" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification trust</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-methods.html" title="21.3. Méthodes d'authentification">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-password.html" title="21.5. Authentification par mot de passe">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.3. Méthodes d'authentification </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.5. Authentification par mot de passe</td></tr></table></div><div class="sect1" id="AUTH-TRUST"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.4. Authentification trust <a href="#AUTH-TRUST" class="id_link">#</a></h2></div></div></div><p>
   Quand l'authentification <code class="literal">trust</code> est utilisée,
   <span class="productname">PostgreSQL</span> considère que quiconque peut se
   connecter au serveur est autorisé à accéder à la base de données quel que
   soit le nom d'utilisateur de bases de données qu'il fournit (même les noms
   des superutilisateurs). Les restrictions apportées dans les
   colonnes <code class="literal">database</code> et <code class="literal">user</code>
   continuent évidemment de s'appliquer. Cette méthode ne doit être utilisée
   que si le système assure un contrôle adéquat des connexions au serveur.
  </p><p>
   L'authentification <code class="literal">trust</code> est appropriée et très pratique
   pour les connexions locales sur une station de travail mono-utilisateur. Elle
   n'est généralement <span class="emphasis"><em>pas</em></span> appropriée en soi sur une machine
   multi-utilisateur. Cependant, <code class="literal">trust</code> peut tout de même
   être utilisé sur une machine multi-utilisateur, si l'accès au fichier
   socket de domaine Unix est restreint par les permissions du système de
   fichiers. Pour ce faire, on peut positionner les paramètres de configuration
   <code class="varname">unix_socket_permissions</code> (et au besoin
   <code class="varname">unix_socket_group</code>) comme cela est décrit dans la
   <a class="xref" href="runtime-config-connection.html" title="20.3. Connexions et authentification">Section 20.3</a>.
   On peut également positionner le paramètre de configuration
   <code class="varname">unix_socket_directories</code> pour placer le fichier de socket
   dans un répertoire à l'accès convenablement restreint.
  </p><p>
   Le réglage des droits du système de fichiers n'a d'intérêt que le cas de
   connexions par les sockets Unix. Les droits du système de fichiers ne
   restreignent pas les connexions TCP/IP locales. Ainsi, pour utiliser les
   droits du système de
   fichiers pour assurer la sécurité locale, il faut supprimer la ligne
   <code class="literal">host ...127.0.0.1 ...</code> de
   <code class="filename">pg_hba.conf</code> ou la modifier pour utiliser une méthode
   d'authentification différente de <code class="literal">trust</code>.
  </p><p>
   L'authentification <code class="literal">trust</code> n'est envisageable, pour les
   connexions TCP/IP, que si chaque utilisateur de chaque machine autorisée
   à se connecter au serveur par les lignes <code class="literal">trust</code> du
   fichier <code class="filename">pg_hba.conf</code> est digne de confiance. Il est
   rarement raisonnable d'utiliser <code class="literal">trust</code> pour les
   connexions autres que celles issues de
   <span class="systemitem">localhost</span> (127.0.0.1).
  </p></div></div></body></html>