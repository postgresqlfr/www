<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>31.11. Démarrage rapide</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logical-replication-config.html" title="31.10. Paramètres de configuration" /><link rel="next" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Démarrage rapide</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-config.html" title="31.10. Paramètres de configuration">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">31.10. Paramètres de configuration </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 32. <acronym class="acronym">JIT</acronym> (compilation à la volée)</td></tr></table></div><div class="sect1" id="LOGICAL-REPLICATION-QUICK-SETUP"><div class="titlepage"><div><div><h2 class="title" style="clear: both">31.11. Démarrage rapide <a href="#LOGICAL-REPLICATION-QUICK-SETUP" class="id_link">#</a></h2></div></div></div><p>
   En premier, définissez les options de configurations dans le fichier
   <code class="filename">postgresql.conf</code> :
   </p><pre class="programlisting">wal_level = logical</pre><p>
   La valeur par défaut des autres paramètres est suffisante pour une mise en
   place de base.
  </p><p>
   Le fichier <code class="filename">pg_hba.conf</code> doit être mis à jour pour
   autoriser la réplication (les valeurs dépendent de la configuration réelle de
   votre réseau et de l'utilisateur dont vous disposerez pour vous
   connecter) :
   </p><pre class="programlisting">host     all     repuser     0.0.0.0/0     md5</pre><p>
  </p><p>
   Ensuite sur la base du publieur :
   </p><pre class="programlisting">
CREATE PUBLICATION mypub FOR TABLE users, departments;
   </pre><p>
  </p><p>
   Et sur la base abonnée :
   </p><pre class="programlisting">
CREATE SUBSCRIPTION mysub CONNECTION 'dbname=foo host=bar user=repuser' PUBLICATION mypub;
   </pre><p>
  </p><p>
   Les instructions précédentes vont démarrer le processus de réplication, qui
   va réaliser la synchronisation initiale du contenu des tables
   <code class="literal">users</code> et <code class="literal">departments</code> et qui commencera
   ensuite à répliquer les changements de manière incrémentale sur ces tables.
  </p></div></div></body></html>