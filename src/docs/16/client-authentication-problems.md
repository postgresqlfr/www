<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.15. Problèmes d'authentification</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-bsd.html" title="21.14. Authentification BSD" /><link rel="next" href="user-manag.html" title="Chapitre 22. Rôles de la base de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Problèmes d'authentification</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-bsd.html" title="21.14. Authentification BSD">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.14. Authentification BSD </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 22. Rôles de la base de données</td></tr></table></div><div class="sect1" id="CLIENT-AUTHENTICATION-PROBLEMS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.15. Problèmes d'authentification <a href="#CLIENT-AUTHENTICATION-PROBLEMS" class="id_link">#</a></h2></div></div></div><p>
   Les erreurs et problèmes d'authentification se manifestent
   généralement par des messages d'erreurs tels que ceux qui suivent.
  </p><p>
   </p><pre class="programlisting">FATAL:  no pg_hba.conf entry for host "123.123.123.123", user "andym", database "testdb"</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  pas d'entrée pg_hba.conf pour l'hôte "123.123.123.123", utilisateur "andym", base "testdb"</pre><p>
    C'est le message le plus probable lorsque le contact peut être établi avec le
    serveur mais qu'il refuse de communiquer. Comme le suggère le message,
    le serveur a refusé la demande de connexion parce qu'il n'a trouvé aucune
    entrée correspondante dans son fichier de configuration
    <code class="filename">pg_hba.conf</code>.
   </p><p>
</p><pre class="programlisting">FATAL:  password authentication failed for user "andym"</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  l'authentification par mot de passe a échoué pour l'utilisateur "andym"</pre><p>
    Les messages de ce type indiquent que le serveur a été contacté et
    qu'il accepte la communication, mais pas avant que la méthode
    d'authentification indiquée dans le fichier
    <code class="filename">pg_hba.conf</code> n'ait été franchie avec succès.
    Le mot de passe fourni, le logiciel d'identification ou le logiciel
    Kerberos doivent être vérifiés en fonction du type d'authentification
    mentionné dans le message d'erreur.
   </p><p>
</p><pre class="programlisting">FATAL:  user "andym" does not exist</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  l'utilisateur "andym" n'existe pas</pre><p>
    Le nom d'utilisateur indiqué n'a pas été trouvé.
   </p><p>
</p><pre class="programlisting">FATAL:  database "testdb" does not exist</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  la base "testdb" n'existe pas</pre><p>
    La base de données utilisée pour la tentative de connexion n'existe pas.
    Si aucune base n'est précisée, le nom de la base par défaut est le
    nom de l'utilisateur.
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Les traces du serveur contiennent plus d'informations sur une erreur
     d'authentification que ce qui est rapporté au client. En cas de doute
     sur les raisons d'un échec, il peut s'avérer utile de les consulter.
    </p></div></div></div></body></html>