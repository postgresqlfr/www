<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>22.1. Rôles de la base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="user-manag.html" title="Chapitre 22. Rôles de la base de données" /><link rel="next" href="role-attributes.html" title="22.2. Attributs des rôles" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Rôles de la base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="role-attributes.html" title="22.2. Attributs des rôles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 22. Rôles de la base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 22.2. Attributs des rôles</td></tr></table></div><div class="sect1" id="DATABASE-ROLES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">22.1. Rôles de la base de données <a href="#DATABASE-ROLES" class="id_link">#</a></h2></div></div></div><a id="id-1.6.9.5.2" class="indexterm"></a><a id="id-1.6.9.5.3" class="indexterm"></a><a id="id-1.6.9.5.4" class="indexterm"></a><p>
   Conceptuellement, les rôles de la base sont totalement
   séparés des utilisateurs du système d'exploitation. En pratique,
   il peut être commode de maintenir une correspondance mais cela
   n'est pas requis. Les rôles sont globaux à toute une
   installation de groupe de bases de données (et non individuelle pour
   chaque base). Pour créer un rôle, utilisez la commande SQL
   <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a> :
   </p><pre class="synopsis">CREATE ROLE <em class="replaceable"><code>nom_utilisateur</code></em>;</pre><p>
   <em class="replaceable"><code>nom_utilisateur</code></em> suit les règles des
   identifiants SQL : soit sans guillemets et sans caractères spéciaux,
   soit entre double guillemets (en pratique, vous voudrez surtout ajouter
   des options supplémentaires, comme <code class="literal">LOGIN</code>, à cette commande.
   Vous trouverez plus de détails ci-dessous). Pour supprimer un rôle existant,
   utilisez la commande analogue <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP
   ROLE</code></a> :
</p><pre class="synopsis">DROP ROLE <em class="replaceable"><code>nom_utilisateur</code></em>;</pre><p>
  </p><a id="id-1.6.9.5.6" class="indexterm"></a><a id="id-1.6.9.5.7" class="indexterm"></a><p>
   Pour une certaine facilité d'utilisation, les programmes
   <a class="xref" href="app-createuser.html" title="createuser"><span class="refentrytitle"><span class="application">createuser</span></span></a> et <a class="xref" href="app-dropuser.html" title="dropuser"><span class="refentrytitle"><span class="application">dropuser</span></span></a> sont
   fournis comme emballage de ces commandes SQL et peuvent être appelés depuis
   la ligne de commande du shell :
</p><pre class="synopsis">createuser <em class="replaceable"><code>nom_utilisateur</code></em>
dropuser <em class="replaceable"><code>nom_utilisateur</code></em></pre><p>
  </p><p>
   Pour déterminer l'ensemble des rôles existants, examinez le catalogue
   système <code class="structname">pg_roles</code> existant, par exemple
</p><pre class="synopsis">SELECT rolname FROM pg_roles;</pre><p>
   pour voir uniquement ceux capables de se connecter :
</p><pre class="synopsis">SELECT rolname FROM pg_roles WHERE rolcanlogin;</pre><p>
   La méta-commande <code class="literal">\du</code> du programme <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> est
   aussi utile pour lister les rôles existants.
  </p><p>
   Afin d'amorcer le système de base de données, un système récemment
   installé contient toujours un rôle prédéfini capable de se connecter.
   Ce rôle est un
   superutilisateur et aura le même nom que l'utilisateur
   du système d'exploitation qui a initialisé le groupe de bases de
   données, à moins que cela ne soit modifié en lançant la commande
   <code class="command">initdb</code>. C'est habituel mais non requis de faire en
   sorte que ce rôle s'appelle
   <code class="literal">postgres</code>. Pour créer plus de rôles, vous devez
   d'abord vous connecter en tant que ce rôle initial.
  </p><p>
   Chaque connexion au serveur de la base de données est faite au nom d'un
   certain rôle et ce rôle détermine les droits d'accès initiaux pour les
   commandes lancées sur cette connexion. Le nom du rôle
   à employer pour une connexion à une base particulière est indiqué
   par le client initialisant la demande de connexion, et ce, de la
   manière qui lui est propre.  Par exemple, le programme
   <code class="command">psql</code> utilise l'option de ligne de commandes
   <code class="option">-U</code> pour préciser sous quel rôle il se
   connecte. Beaucoup d'applications (incluant <code class="command">createuser</code>
   et <code class="command">psql</code>) utilisent par défaut le nom courant de
   l'utilisateur du système d'exploitation. Par conséquence, il peut souvent
   être pratique de maintenir une correspondance de nommage entre les rôles et
   les utilisateurs du système d'exploitation.
  </p><p>
   La configuration de l'authentification du client détermine avec
   quel rôle de la base, la connexion cliente donnée se
   connectera, comme cela est expliqué dans le
   <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a> (donc, un client n'est pas
   obligé de se connecter avec le rôle du même nom que
   son nom d'utilisateur dans le système d'exploitation ; de la même
   façon que le nom de connexion d'un utilisateur peut ne pas correspondre à
   son vrai nom). Comme le rôle détermine l'ensemble des
   droits disponibles pour le client connecté, il est important de configurer
   soigneusement les droits quand un environnement multi-utilisateurs est mis en
   place.
  </p></div></div></body></html>