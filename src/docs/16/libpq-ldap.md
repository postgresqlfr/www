<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.18. Recherche LDAP des paramètres de connexion</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-pgservice.html" title="34.17. Fichier des services de connexion" /><link rel="next" href="libpq-ssl.html" title="34.19. Support de SSL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Recherche LDAP des paramètres de connexion</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-pgservice.html" title="34.17. Fichier des services de connexion">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-ssl.html" title="34.19. Support de SSL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.17. Fichier des services de connexion </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.19. Support de SSL</td></tr></table></div><div class="sect1" id="LIBPQ-LDAP"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.18. Recherche LDAP des paramètres de connexion <a href="#LIBPQ-LDAP" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.25.2" class="indexterm"></a><p>
   Si <span class="application">libpq</span> a été compilé avec le support de LDAP (option
   <code class="literal"><code class="option">--with-ldap</code></code> du script <code class="command">configure</code>),
   il est possible de récupérer les options de connexion comme <code class="literal">host</code>
   ou <code class="literal">dbname</code> via LDAP à partir d'un serveur central.
   L'avantage en est que, si les paramètres de connexion d'une base évolue,
   l'information de connexion n'a pas à être modifiée sur toutes les machines
   clientes.
  </p><p>
   La recherche LDAP des paramètres de connexion utilise le fichier service
   <code class="filename">pg_service.conf</code> (voir <a class="xref" href="libpq-pgservice.html" title="34.17. Fichier des services de connexion">Section 34.17</a>).
   Une ligne dans <code class="filename">pg_service.conf</code> commençant par
   <code class="literal">ldap://</code> sera reconnue comme une URL LDAP et une requête LDAP
   sera exécutée. Le résultat doit être une liste de paires <code class="literal">motclé =
   valeur</code> qui sera utilisée pour configurer les options de connexion.
   L'URL doit être conforme à la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc1959" target="_top">RFC
   1959</a> et être de la forme :
   </p><pre class="synopsis">
   ldap://[<em class="replaceable"><code>hôte</code></em>[:<em class="replaceable"><code>port</code></em>]]/<em class="replaceable"><code>base_recherche</code></em>?<em class="replaceable"><code>attribut</code></em>?<em class="replaceable"><code>étendue_recherche</code></em>?<em class="replaceable"><code>filtre</code></em>
   </pre><p>
   où <em class="replaceable"><code>hôte</code></em> vaut par défaut <code class="literal">localhost</code>
   et <em class="replaceable"><code>port</code></em> vaut par défaut 389.
  </p><p>
   Le traitement de <code class="filename">pg_service.conf</code> se termine après une
   recherche LDAP réussie, mais continue si le serveur LDAP ne peut pas
   être contacté. Cela fournit un moyen de préciser d'autres URL LDAP pointant
   vers d'autres serveurs LDAP, des paires classiques <code class="literal">motclé =
    valeur</code> ou les options de connexion par défaut. Si dans ce cas
   vous préférez avoir un message d'erreur, ajoutez une ligne syntaxiquement
   incorrecte après l'URL LDAP.
  </p><p>
   À titre d'exemple, une entrée LDAP créée à partir du fichier LDIF suivant
   </p><pre class="programlisting">
version:1
dn:cn=mydatabase,dc=mycompany,dc=com
changetype:add
objectclass:top
objectclass:device
cn:mydatabase
description:host=dbserver.mycompany.com
description:port=5439
description:dbname=mydb
description:user=mydb_user
description:sslmode=require
   </pre><p>
   peut être retrouvée avec l'URL LDAP suivante :
   </p><pre class="programlisting">
ldap://ldap.mycompany.com/dc=mycompany,dc=com?description?one?(cn=mydatabase)
   </pre><p>
  </p><p>
   Dans le fichier de service, vous pouvez mélanger des entrées standards avec
   des recherches LDAP. Voici un exemple complet d'un bloc dans
   <code class="filename">pg_service.conf</code> :
   </p><pre class="programlisting">
    # seuls l'hôte et le port sont stockés dans LDAP,
    # spécifiez explicitement le nom de la base et celui de l'utilisateur
    [customerdb]
    dbname=clients
    user=utilisateurappl
    ldap://ldap.acme.com/cn=serveur,cn=hosts?pgconnectinfo?base?(objectclass=*)
   </pre><p>
  </p></div></div></body></html>