<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.13. Traitement des messages</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-misc.html" title="34.12. Fonctions diverses" /><link rel="next" href="libpq-events.html" title="34.14. Système d'événements" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Traitement des messages</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-misc.html" title="34.12. Fonctions diverses">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-events.html" title="34.14. Système d'événements">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.12. Fonctions diverses </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.14. Système d'événements</td></tr></table></div><div class="sect1" id="LIBPQ-NOTICE-PROCESSING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.13. Traitement des messages <a href="#LIBPQ-NOTICE-PROCESSING" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.20.2" class="indexterm"></a><p>
   Les messages de note et d'avertissement générés par le serveur ne sont pas
   renvoyés par les fonctions d'exécution des requêtes car elles n'impliquent pas
   d'échec dans la requête. À la place, elles sont passées à la fonction de
   gestion des messages et l'exécution continue normalement après le retour du
   gestionnaire. La fonction par défaut de gestion des messages affiche le message
   sur <code class="filename">stderr</code> mais l'application peut surcharger ce
   comportement en proposant sa propre fonction de gestion.
  </p><p>
   Pour des raisons historiques, il existe deux niveaux de gestion de messages,
   appelés la réception des messages et le traitement. Pour la réception, le
   comportement par défaut est de formater le message et de passer une chaîne au
   traitement pour affichage. Néanmoins, une application qui choisit de
   fournir son propre receveur de messages ignorera typiquement la couche d'envoi
   de messages et effectuera tout le travail au niveau du receveur.
  </p><p>
   La fonction <code class="function" id="LIBPQ-PQSETNOTICERECEIVER">PQsetNoticeReceiver</code>
   <a id="id-1.7.3.20.5.2" class="indexterm"></a><a id="id-1.7.3.20.5.3" class="indexterm"></a>
   initialise ou examine le receveur actuel de messages pour un objet de
   connexion. De la même façon, <code class="function" id="LIBPQ-PQSETNOTICEPROCESSOR">PQsetNoticeProcessor</code>
   <a id="id-1.7.3.20.5.5" class="indexterm"></a><a id="id-1.7.3.20.5.6" class="indexterm"></a> initialise ou examine l'émetteur actuel de messages.

   </p><pre class="synopsis">typedef void (*PQnoticeReceiver) (void *arg, const PGresult *res);

    PQnoticeReceiver
    PQsetNoticeReceiver(PGconn *conn,
                        PQnoticeReceiver proc,
                        void *arg);

    typedef void (*PQnoticeProcessor) (void *arg, const char *message);

    PQnoticeProcessor
    PQsetNoticeProcessor(PGconn *conn,
                         PQnoticeProcessor proc,
                         void *arg);
   </pre><p>

   Chacune de ces fonctions reçoit le pointeur de fonction du précédent receveur
   ou émetteur de messages et configure la nouvelle valeur. Si vous fournissez un
   pointeur de fonction NULL, aucune action n'est réalisée mais le pointeur actuel
   est renvoyé.
  </p><p>
   Quand un message de note ou d'avertissement est reçu du serveur ou généré de
   façon interne par <span class="application">libpq</span>, la fonction de réception du
   message est appelée. Le message lui est passé sous la forme d'un
   <code class="structname">PGresult</code> <code class="symbol">PGRES_NONFATAL_ERROR</code> (ceci
   permet au receveur d'extraire les champs individuels en utilisant
   <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTERRORFIELD"><code class="function">PQresultErrorField</code></a> ou d'obtenir le message complet préformaté en utilisant
   <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTERRORMESSAGE"><code class="function">PQresultErrorMessage</code></a> ou <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTVERBOSEERRORMESSAGE"><code class="function">PQresultVerboseErrorMessage</code></a>). Le même pointeur void passé à
   <code class="function">PQsetNoticeReceiver</code> est aussi renvoyé (ce pointeur peut
   être utilisé pour accéder à un état spécifique de l'application si nécessaire).
  </p><p>
   Le receveur de messages par défaut extrait simplement le message (en utilisant
   <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTERRORMESSAGE"><code class="function">PQresultErrorMessage</code></a>) et le passe au système de traitement du
   message.
  </p><p>
   Ce dernier est responsable de la gestion du message de note ou d'avertissement,
   fourni au format texte. La chaîne texte du message est passée (avec un retour
   chariot final), plus un pointeur sur void identique à celui passé à
   <code class="function">PQsetNoticeProcessor</code> (ce pointeur est utilisé pour
   accéder à un état spécifique de l'application si nécessaire).
  </p><p>
   Le traitement des messages par défaut est simplement :
   </p><pre class="programlisting">static void
    defaultNoticeProcessor(void * arg, const char * message)
    {
        fprintf(stderr, "%s", message);
    }
   </pre><p>
  </p><p>
   Une fois que vous avez initialisé un receveur ou une fonction de traitement des
   messages, vous devez vous attendre à ce que la fonction soit appelée aussi
   longtemps que l'objet <code class="structname">PGconn</code> ou qu'un objet
   <code class="structname">PGresult</code> réalisé à partir de celle-ci existent. À la création
   d'un <code class="structname">PGresult</code>, les pointeurs de gestion courants de
   <code class="structname">PGconn</code> sont copiés dans <code class="structname">PGresult</code> pour une
   utilisation possible par des fonctions comme <a class="xref" href="libpq-exec.html#LIBPQ-PQGETVALUE"><code class="function">PQgetvalue</code></a>.
  </p></div></div></body></html>