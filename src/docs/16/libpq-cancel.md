<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.7. Annuler des requêtes en cours d'exécution</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-single-row-mode.html" title="34.6. Récupérer le résultats des requêtes ligne par ligne" /><link rel="next" href="libpq-fastpath.html" title="34.8. Interface rapide (Fast Path)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Annuler des requêtes en cours d'exécution</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-single-row-mode.html" title="34.6. Récupérer le résultats des requêtes ligne par ligne">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-fastpath.html" title="34.8. Interface rapide (Fast Path)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.6. Récupérer le résultats des requêtes ligne par ligne </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.8. Interface rapide (Fast Path)</td></tr></table></div><div class="sect1" id="LIBPQ-CANCEL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.7. Annuler des requêtes en cours d'exécution <a href="#LIBPQ-CANCEL" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.14.2" class="indexterm"></a><p>
   Une application client peut demander l'annulation d'une commande qui est
   toujours en cours d'exécution par le serveur en utilisant les fonctions
   décrites dans cette section.

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQGETCANCEL"><span class="term"><code class="function">PQgetCancel</code>
      <a id="id-1.7.3.14.3.1.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETCANCEL" class="id_link">#</a></dt><dd><p>
       Crée une structure de données contenant les informations
       nécessaires à l'annulation d'une commande lancée sur une
       connexion particulière à la base de données.
       </p><pre class="synopsis">PGcancel *PQgetCancel(PGconn *conn);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQGETCANCEL"><code class="function">PQgetCancel</code>
      </a> crée un objet
       <code class="structname">PGcancel</code><a id="id-1.7.3.14.3.1.1.2.2.3" class="indexterm"></a>
       à partir d'un objet connexion <code class="structname">PGconn</code>. Il renverra
       <code class="symbol">NULL</code> si le paramètre <em class="parameter"><code>conn</code></em>
       donné est <code class="symbol">NULL</code> ou est une connexion
       invalide. L'objet <code class="structname">PGcancel</code> est une structure opaque
       qui n'a pas pour but d'être accédé directement par
       l'application ; elle peut seulement être passée à
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCEL"><code class="function">PQcancel</code>
      </a> ou <a class="xref" href="libpq-cancel.html#LIBPQ-PQFREECANCEL"><code class="function">PQfreeCancel</code>
      </a>.
      </p></dd><dt id="LIBPQ-PQFREECANCEL"><span class="term"><code class="function">PQfreeCancel</code>
      <a id="id-1.7.3.14.3.1.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQFREECANCEL" class="id_link">#</a></dt><dd><p>
       Libère une structure de données créée par
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQGETCANCEL"><code class="function">PQgetCancel</code>
      </a>.
       </p><pre class="synopsis">void PQfreeCancel(PGcancel *cancel);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQFREECANCEL"><code class="function">PQfreeCancel</code>
      </a> libère un objet donné par
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQGETCANCEL"><code class="function">PQgetCancel</code>
      </a>.
      </p></dd><dt id="LIBPQ-PQCANCEL"><span class="term"><code class="function">PQcancel</code>
      <a id="id-1.7.3.14.3.1.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCANCEL" class="id_link">#</a></dt><dd><p>
       Demande que le serveur abandonne l'exécution de la commande en
       cours.
       </p><pre class="synopsis">int PQcancel(PGcancel *cancel, char *errbuf, int errbufsize);
       </pre><p>
      </p><p>
       La valeur renvoyée est 1 si la demande d'annulation a été
       correctement envoyée et 0 sinon. Si non, <em class="parameter"><code>errbuf</code></em>
       contient un message d'erreur expliquant pourquoi.
       <em class="parameter"><code>errbuf</code></em> doit être un tableau de caractères d'une
       taille de <em class="parameter"><code>errbufsize</code></em> octets (la taille
       recommandée est de 256 octets).
      </p><p>
       Un envoi réussi ne garantit pas que la demande aura un quelconque
       effet. Si l'annulation est réelle, la commande en cours terminera
       plus tôt et renverra une erreur. Si l'annulation échoue (disons,
       parce que le serveur a déjà exécuté la commande), alors il n'y
       aura aucun résultat visible.
      </p><p>
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCEL"><code class="function">PQcancel</code>
      </a> peut être invoqué de façon sûre
       par le gestionnaire de signaux si <em class="parameter"><code>errbuf</code></em> est une
       variable locale dans le gestionnaire de signaux. L'objet
       <code class="structname">PGcancel</code> est en lecture seule en ce qui
       concerne <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCEL"><code class="function">PQcancel</code>
      </a>, pour qu'il puisse aussi
       être appelé à partir d'un thread séparé de celui manipulant
       l'objet <code class="structname">PGconn</code>.
      </p></dd></dl></div><p>

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQREQUESTCANCEL"><span class="term"><code class="function">PQrequestCancel</code>
      <a id="id-1.7.3.14.3.2.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQREQUESTCANCEL" class="id_link">#</a></dt><dd><p>
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQREQUESTCANCEL"><code class="function">PQrequestCancel</code>
      </a> est une variante obsolète de
       <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCEL"><code class="function">PQcancel</code>
      </a>.
       </p><pre class="synopsis">int PQrequestCancel(PGconn *conn);
       </pre><p>
      </p><p>
       Demande au serveur l'abandon du traitement de la commande en cours
       d'exécution. Elle opère directement sur l'objet
       <code class="structname">PGconn</code> et, en cas d'échec, stocke le message d'erreur
       dans l'objet <code class="structname">PGconn</code> (d'où il peut être récupéré avec
       <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE"><code class="function">PQerrorMessage</code></a>). Bien qu'il s'agisse de la même
       fonctionnalité, cette approche n'est pas sûre dans les programmes
       multi-threads et les gestionnaires de
       signaux car il est possible que la surcharge du message d'erreur de
       <code class="structname">PGconn</code> gênera l'opération en cours sur la connexion.
      </p></dd></dl></div><p>
  </p></div></div></body></html>