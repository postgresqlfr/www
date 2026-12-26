<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>52.2. Établissement des connexions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="query-path.html" title="52.1. Chemin d'une requête" /><link rel="next" href="parser-stage.html" title="52.3. Étape d'analyse" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Établissement des connexions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="query-path.html" title="52.1. Chemin d'une requête">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="parser-stage.html" title="52.3. Étape d'analyse">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">52.1. Chemin d'une requête </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 52.3. Étape d'analyse</td></tr></table></div><div class="sect1" id="CONNECT-ESTAB"><div class="titlepage"><div><div><h2 class="title" style="clear: both">52.2. Établissement des connexions <a href="#CONNECT-ESTAB" class="id_link">#</a></h2></div></div></div><p>
   <span class="productname">PostgreSQL</span> implémente un modèle client/serveur
   avec <span class="quote">« <span class="quote">un processus par utilisateur</span> »</span>. Dans ce modèle, chaque
   <a class="glossterm" href="glossary.html#GLOSSARY-CLIENT"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-CLIENT" title="Client (processus)">processus client</a></em></a> se
   connecte à exactement un <a class="glossterm" href="glossary.html#GLOSSARY-BACKEND"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BACKEND" title="Backend (processus)">processus
   moteur</a></em></a>. Comme il n'est pas possible de savoir à l'avance
   combien de connexions seront créées, il est nécessaire d'utiliser un
   <span class="quote">« <span class="quote">processus superviseur</span> »</span> qui génère un nouveau processus
   moteur à chaque fois qu'une connexion est demandée. Ce processus
   superviseur est appelé <a class="glossterm" href="glossary.html#GLOSSARY-POSTMASTER"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-POSTMASTER" title="Postmaster (processus)">postmaster</a></em></a> et écoute sur un port
   TCP/IP spécifique les connexions entrantes. Dès qu'il détecte une demande
   de connexion, il génère un nouveau processus moteur. Ces processus moteur
   communiquent entre eux et avec d'autres processus de l'<a class="glossterm" href="glossary.html#GLOSSARY-INSTANCE"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-INSTANCE" title="Instance">instance</a></em></a> en utilisant des
   <em class="firstterm">sémaphores</em> et la <a class="glossterm" href="glossary.html#GLOSSARY-SHARED-MEMORY"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-SHARED-MEMORY" title="Mémoire partagée">mémoire partagée</a></em></a> pour
   s'assurer de l'intégrité des données tout au long des accès concurrents
   aux données.
  </p><p>
   Le processus client est constitué de tout programme comprenant le protocole
   <span class="productname">PostgreSQL</span> décrit dans le
   <a class="xref" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend">Chapitre 55</a>. De nombreux clients s'appuient sur la
   bibliothèque C <span class="application">libpq</span>, mais il existe
   différentes implantations indépendantes du protocole, tel que le pilote Java
   <span class="application">JDBC</span>.
  </p><p>
   Une fois que la connexion est établie, le processus client envoie une
   requête au processus moteur auquel il est connecté. La requête est
   transmise en plein texte, c'est-à-dire qu'elle n'est pas analysée par le
   client. Le moteur effectue l'analyse de la requête, crée un
   <em class="firstterm">plan d'éxécution</em>, exécute le plan et retourne les
   enregistrements récupérés au client en les transmettant par la connexion
   établie.
  </p></div></div></body></html>