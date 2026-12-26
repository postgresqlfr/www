<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.20. Comportement des programmes threadés</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-ssl.html" title="34.19. Support de SSL" /><link rel="next" href="libpq-build.html" title="34.21. Construire des applications avec libpq" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Comportement des programmes threadés</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-ssl.html" title="34.19. Support de SSL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-build.html" title="34.21. Construire des applications avec&#10;   libpq">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.19. Support de SSL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.21. Construire des applications avec
   <span class="application">libpq</span></td></tr></table></div><div class="sect1" id="LIBPQ-THREADING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.20. Comportement des programmes threadés <a href="#LIBPQ-THREADING" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.27.2" class="indexterm"></a><p>
   <span class="application">libpq</span> est réentrante et compatible avec les threads par
   défaut. Vous pourriez avoir besoin d'utiliser des options de
   compilation supplémentaires en ligne lorsque vous compilez le code de votre
   application. Référez-vous à la documentation de votre système pour savoir
   comment construire des applications avec threads ou recherchez
   <code class="literal">PTHREAD_CFLAGS</code> et <code class="literal">PTHREAD_LIBS</code> dans
   <code class="filename">src/Makefile.global</code>. Cette fonction permet d'interroger
   le statut de compatibilité de <span class="application">libpq</span> avec les
   threads :
  </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQISTHREADSAFE"><span class="term"><code class="function">PQisthreadsafe</code><a id="id-1.7.3.27.4.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQISTHREADSAFE" class="id_link">#</a></dt><dd><p>
      Renvoie le statut de compatibilité avec les threads pour <span class="application">libpq</span>
      library.
      </p><pre class="synopsis">
      int PQisthreadsafe();
      </pre><p>
     </p><p>
      Renvoie 1 si <span class="application">libpq</span> supporte les threads,
      0 dans le cas contraire.
     </p></dd></dl></div><p>
   Une restriction : il ne doit pas y avoir deux threads
   manipulant le même objet <code class="structname">PGconn</code> à la fois. En particulier, vous
   ne pouvez pas lancer des commandes concurrentes depuis des threads
   différents à travers le même objet de connexion (si vous avez besoin de lancer des
   commandes concurrentes, utilisez plusieurs connexions).
  </p><p>
   Les objets <code class="structname">PGresult</code> sont normalement en lecture seule
   après leur création et, du coup, peuvent être passés librement entre les
   threads. Néanmoins, si vous utilisez une des fonctions
   décrites dans <a class="xref" href="libpq-misc.html" title="34.12. Fonctions diverses">Section 34.12</a> ou <a class="xref" href="libpq-events.html" title="34.14. Système d'événements">Section 34.14</a>
   qui modifient <code class="structname">PGresult</code>, il est de votre responsabilité
   d'éviter des opérations concurrentes sur le même
   <code class="structname">PGresult</code>.
  </p><p>
   Les fonctions obsolètes
   <a class="xref" href="libpq-cancel.html#LIBPQ-PQREQUESTCANCEL"><code class="function">PQrequestCancel</code>
      </a> et
   <a class="xref" href="libpq-exec.html#LIBPQ-PQOIDSTATUS"><code class="function">PQoidStatus</code></a>
   ne gèrent pas les threads et ne devraient pas être utilisées dans des programmes multithreads. <a class="xref" href="libpq-cancel.html#LIBPQ-PQREQUESTCANCEL"><code class="function">PQrequestCancel</code>
      </a> peut être
   remplacé par <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCEL"><code class="function">PQcancel</code>
      </a>.
   <a class="xref" href="libpq-exec.html#LIBPQ-PQOIDSTATUS"><code class="function">PQoidStatus</code></a> peut être remplacé par
   <a class="xref" href="libpq-exec.html#LIBPQ-PQOIDVALUE"><code class="function">PQoidValue</code></a>.
  </p><p>
   Si vous utilisez Kerberos avec votre application (en plus de
   <span class="application">libpq</span>), vous aurez besoin de verrouiller les appels
   Kerberos car les fonctions Kerberos ne supportent pas les threads.
   Voir la fonction <code class="function">PQregisterThreadLock</code>
   dans le code source de <span class="application">libpq</span> sur comment
   faire un verrouillage coopératif entre <span class="application">libpq</span> et
   votre application.
  </p></div></div></body></html>