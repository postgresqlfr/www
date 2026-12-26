<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.9. Notification asynchrone</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-fastpath.html" title="34.8. Interface rapide (Fast Path)" /><link rel="next" href="libpq-copy.html" title="34.10. Fonctions associées à la commande COPY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Notification asynchrone</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-fastpath.html" title="34.8. Interface rapide (Fast Path)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-copy.html" title="34.10. Fonctions associées à la commande COPY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.8. Interface rapide (Fast Path) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.10. Fonctions associées à la commande <code class="command">COPY</code></td></tr></table></div><div class="sect1" id="LIBPQ-NOTIFY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.9. Notification asynchrone <a href="#LIBPQ-NOTIFY" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.16.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> propose des notifications asynchrones via
   les commandes <code class="command">LISTEN</code> et <code class="command">NOTIFY</code>. Une
   session cliente enregistre son intérêt dans un canal particulier avec
   la commande <code class="command">LISTEN</code> (et peut arrêter son écoute avec la
   commande <code class="command">UNLISTEN</code>). Toutes les sessions écoutant un
   canal particulier seront notifiées de façon asynchrone lorsqu'une commande
   <code class="command">NOTIFY</code> avec ce nom de canal sera exécutée par une
   session. Une chaîne de <span class="quote">« <span class="quote">charge</span> »</span> peut être renseignée pour fournir
   des données supplémentaires aux processus en écoute.
  </p><p>
   Les applications <span class="application">libpq</span> soumettent les commandes
   <code class="command">LISTEN</code>, <code class="command">UNLISTEN</code> et <code class="command">NOTIFY</code>
   comme des commandes
   SQL ordinaires. L'arrivée des messages <code class="command">NOTIFY</code> peut être
   détectée ensuite en appelant
   <code class="function" id="LIBPQ-PQNOTIFIES">PQnotifies</code>.<a id="id-1.7.3.16.4.7" class="indexterm"></a>
  </p><p>
   La fonction <code class="function">PQnotifies</code> renvoie la prochaine notification à
   partir d'une liste de messages de notification non gérés reçus à partir du
   serveur. Il renvoie un pointeur NULL s'il n'existe pas de notification en
   attente. Une fois qu'une notification est renvoyée à partir de
   <code class="function">PQnotifies</code>, elle est considérée comme étant gérée et sera supprimée
   de la liste des notifications.
   </p><pre class="synopsis">PGnotify* PQnotifies(PGconn *conn);

   typedef struct pgNotify
   {
       char *relname;              /* nom du canal de la notification */
       int  be_pid;                /* ID du processus serveur notifiant */
       char *extra;                /* chaîne de charge pour la notification */
   } PGnotify;
   </pre><p>
   Après avoir traité un objet <code class="structname">PGnotify</code> renvoyé par
   <code class="function">PQnotifies</code>, assurez-vous de libérer le pointeur
   <a class="xref" href="libpq-misc.html#LIBPQ-PQFREEMEM"><code class="function">PQfreemem</code></a>. Il est suffisant de libérer le pointeur
   <code class="structname">PGnotify</code> ; les champs
   <code class="structfield">relname</code> et <code class="structfield">extra</code> ne
   représentent pas des allocations séparées
   (le nom de ces champs est historique ; en particulier, les noms des
   canaux n'ont pas besoin d'être liés aux noms des relations.)
  </p><p>
   <a class="xref" href="libpq-example.html#LIBPQ-EXAMPLE-2" title="Exemple 34.2. Deuxième exemple de programme pour libpq">Exemple 34.2</a> donne un programme d'exemple illustrant
   l'utilisation d'une notification asynchrone.
  </p><p>
   <code class="function">PQnotifies</code> ne lit pas réellement les données à partir du
   serveur ; il renvoie simplement les messages précédemment absorbés par une
   autre fonction de <span class="application">libpq</span>. Dans les anciennes
   versions de <span class="application">libpq</span>, la seule façon de s'assurer une
   réception à temps des messages <code class="command">NOTIFY</code> consistait à soumettre
   constamment des commandes de soumission, même vides, puis de vérifier
   <code class="function">PQnotifies</code> après chaque <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a>. Bien
   que ceci fonctionnait, cela a été abandonné car un gaspillage de ressources.
  </p><p>
   Une meilleure façon de vérifier les messages <code class="command">NOTIFY</code> lorsque vous
   n'avez pas de commandes utiles à exécuter est d'appeler
   <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> puis de vérifier
   <code class="function">PQnotifies</code>. Vous pouvez utiliser
   <code class="function">select()</code> pour attendre l'arrivée des données à partir du
   serveur, donc sans utiliser de <acronym class="acronym">CPU</acronym> sauf
   lorsqu'il y a quelque chose à faire (voir <a class="xref" href="libpq-status.html#LIBPQ-PQSOCKET"><code class="function">PQsocket</code></a> pour
   obtenir le numéro du descripteur de fichiers à utiliser avec
   <code class="function">select()</code>). Notez que ceci fonctionnera que vous
   soumettiez les commandes avec
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a>/<a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> ou que vous
   utilisiez simplement <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a>. Néanmoins, vous devriez vous
   rappeler de vérifier <code class="function">PQnotifies</code> après chaque
   <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> ou <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> pour savoir si
   des notifications sont arrivées pendant le traitement de la commande.
  </p></div></div></body></html>