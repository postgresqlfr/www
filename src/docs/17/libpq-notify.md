---
title: "32.9. Notification asynchrone"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Notification asynchrone</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-notify.html">18</a> / <strong>17</strong> / <a href="../16/libpq-notify.html">16</a> / <a href="../15/libpq-notify.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-fastpath.html" title="32.8. Interface rapide (Fast Path)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.8. Interface rapide (Fast Path)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-notify.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-copy.html" title="32.10. Fonctions associées à la commande COPY">32.10. Fonctions associées à la commande COPY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.9\. Notification asynchrone { id="LIBPQ-NOTIFY" }

<div class="pgContent"><a id="id-1.7.3.16.2" class="indexterm"></a><p>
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
   <a class="xref" href="libpq-example.html#LIBPQ-EXAMPLE-2" title="Exemple 32.2. Deuxième exemple de programme pour libpq">Exemple 32.2</a> donne un programme d'exemple illustrant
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-fastpath.html" title="32.8. Interface rapide (Fast Path)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.8. Interface rapide (Fast Path)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-notify.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-copy.html" title="32.10. Fonctions associées à la commande COPY">32.10. Fonctions associées à la commande COPY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/libpq-notify.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
