<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.17. Fichier des services de connexion</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-pgpass.html" title="34.16. Fichier de mots de passe" /><link rel="next" href="libpq-ldap.html" title="34.18. Recherche LDAP des paramètres de connexion" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fichier des services de connexion</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-pgpass.html" title="34.16. Fichier de mots de passe">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-ldap.html" title="34.18. Recherche LDAP des paramètres de connexion">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.16. Fichier de mots de passe </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.18. Recherche LDAP des paramètres de connexion</td></tr></table></div><div class="sect1" id="LIBPQ-PGSERVICE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.17. Fichier des services de connexion <a href="#LIBPQ-PGSERVICE" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.24.2" class="indexterm"></a><a id="id-1.7.3.24.3" class="indexterm"></a><a id="id-1.7.3.24.4" class="indexterm"></a><p>
   Le fichier des services de connexion permet d'associer des paramètres de
   connexion à un nom de service unique. Ce nom de service peut ensuite être
   spécifié par une chaîne de connexion libpq et les paramétrages associés
   seront utilisés. On peut donc modifier les paramètres de connexion sans
   avoir à recompiler l'application utilisant la libpq. Le nom de service
   peut aussi être spécifié en utilisant la variable d'environnement
   <code class="envar">PGSERVICE</code>.
  </p><p>
   Les noms de service peuvent être définis soit comme un fichier par
   utilisateur soit comme un fichier du système. Si le même nom de service
   existe dans les deux cas, le fichier utilisateur a priorité. Par défaut,
   le fichier service de l'utilisateur s'appelle
   <code class="filename">~/.pg_service.conf</code> ; ce nom et ce chemin peuvent
   être surchargés en configurant la variable d'environnement
   <code class="envar">PGSERVICEFILE</code>. Le fichier du système est nommé
   <code class="filename">pg_service.conf</code>. Par défaut, il est recherché dans le
   répertoire <code class="filename">etc</code> de l'installation
   <span class="productname">PostgreSQL</span>
   (utilisez <code class="literal">pg_config --sysconfdir</code> pour identifier
   précisément ce répertoire). Il est aussi possible de configurer uniquement
   le nom du répertoire en utilisant la variable d'environnement
   <code class="envar">PGSYSCONFDIR</code>.
  </p><p>
   Chaque fichier service utilise le format des <span class="quote">« <span class="quote">fichiers INI</span> »</span> où
   le nom de section et les paramètres sont des paramètres de
   connexion ; voir <a class="xref" href="libpq-connect.html#LIBPQ-PARAMKEYWORDS" title="34.1.2. Mots clés de la chaîne de connexion">Section 34.1.2</a> pour une
   liste. Par exemple :
   </p><pre class="programlisting">
    # comment
    [mabase]
    host=unhote
    port=5433
    user=admin
   </pre><p>
   <code class="filename">share/pg_service.conf.sample</code> est fourni comme
   fichier d'exemple dans le répertoire d'installation de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Les paramètres de connexion obtenus à partir d'un fichier service sont
   combinés avec les paramètres obtenus autrement. La configuration réalisée
   par un fichier service surcharge les variables d'environnement
   correspondantes et peut elle-même être surchargée avec une valeur indiquée
   directement dans la chaîne de connexion. Par exemple, en utilisant le
   fichier service ci-dessus, une chaîne de connexion <code class="literal">service=mydb
   port=5434</code> utilisera l'hôte <code class="literal">somehost</code>, le port
   <code class="literal">5434</code>, l'utilisateur <code class="literal">admin</code>, et les
   autres paramètres tels qu'ils sont configurés par les variables
   d'environnement ou leurs valeurs par défaut.
  </p></div></div></body></html>