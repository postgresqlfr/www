---
title: "32.21. Comportement des programmes threadés"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Comportement des programmes threadés</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/libpq-threading.html">17</a> / <a href="../16/libpq-threading.html">16</a> / <a href="../15/libpq-threading.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-oauth.html" title="32.20. Support d'OAuth">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-build.html" title="32.22. Construire des applications avec&#10;   libpq">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.20. Support d'OAuth </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.22. Construire des applications avec
   <span class="application">libpq</span></td></tr></table></div></div>

## 32\.21\. Comportement des programmes threadés { id="LIBPQ-THREADING" }

<div class="pgContent"><a id="id-1.7.3.28.2" class="indexterm"></a><p>
   À partir de la version 17, <span class="application">libpq</span> est toujours
   ré-entrante et accepte les threads. Néanmoins, il existe une
   restriction : deux threads ne peuvent pas manipuler le même objet
   <code class="structname">PGconn</code> en même temps. En particulier, vous ne pouvez
   pas laiser des commandes concurrentes à partir de différents threads via le
   même objet de connexion. (Si vous avez besoin de le faire, utilisez plusieurs
   connections.)
  </p><p>
   Les objets <code class="structname">PGresult</code> sont normalement en lecture
   seule après leur création et peuvent donc être passés librement entre les
   threads. Néanmoins, si vous utilisez une des fonctions de modification d'un
   objet <code class="structname">PGresult</code> décrites ans <a class="xref" href="libpq-misc.html" title="32.12. Fonctions diverses">Section 32.12</a> ou <a class="xref" href="libpq-events.html" title="32.14. Système d'événements">Section 32.14</a>, vous devez aussi
   éviter les opérations concurrentes sur le même objet
   <code class="structname">PGresult</code>.
  </p><p>
   Dans les versions précédentes, <span class="application">libpq</span> devait être
   compilé avec ou sans support des threads, suivant les options du compilateur.
   Cette fonction permet le requêtage du statut sur les threads de la
   <span class="application">libpq</span> :
  </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQISTHREADSAFE"><span class="term"><code class="function">PQisthreadsafe</code><a id="id-1.7.3.28.6.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQISTHREADSAFE" class="id_link">#</a></dt><dd><p>
      Renvoie le statut de compatibilité avec les threads pour la bibliothèque
      <span class="application">libpq</span>.
      </p><pre class="synopsis">
      int PQisthreadsafe();
      </pre><p>
     </p><p>
      Renvoie 1 si <span class="application">libpq</span> supporte les threads,
      0 dans le cas contraire. Renvoie toujours 1 sur les versions 17 et
      ultérieures.
     </p></dd></dl></div><p>
   Les fonctions obsolètes
   <a class="xref" href="libpq-cancel.html#LIBPQ-PQREQUESTCANCEL"><code class="function">PQrequestCancel</code>
      </a> et
   <a class="xref" href="libpq-exec.html#LIBPQ-PQOIDSTATUS"><code class="function">PQoidStatus</code></a>
   ne gèrent pas les threads et ne devraient pas être utilisées dans des programmes multithreads. <a class="xref" href="libpq-cancel.html#LIBPQ-PQREQUESTCANCEL"><code class="function">PQrequestCancel</code>
      </a> peut être
   remplacé par <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCELBLOCKING"><code class="function">PQcancelBlocking</code></a>.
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
  </p><p>
   De façon similaire, si vous utilisez <span class="productname">Curl</span> dans
   votre application <span class="emphasis"><em>et</em></span> que vous do not already <a class="ulink" href="https://curl.se/libcurl/c/curl_global_init.html" target="_top">n'initialisez pas déjà
   libcurl globalement</a> avant de lancer de nouveaux threads, vous aurez
   besoin de verrouiller coopérativement (via
   <code class="function">PQregisterThreadLock</code>) tout code qui pourrait initialiser
   libcurl. Cette restriction est levée pour les versions les plus récentes de
   <span class="productname">Curl</span> qui sont construites pour accepter
   l'initialisation thread-safe ; ces constructions peuvent être
   identifiées par la présence de la fonctionnalité
   <code class="literal">threadsafe</code> dans les métadonnées de la version.
  </p></div>
