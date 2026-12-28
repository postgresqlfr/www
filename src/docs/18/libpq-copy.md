---
title: "32.10. Fonctions associées à la commande COPY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fonctions associées à la commande <code class="command">COPY</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/libpq-copy.html">17</a> / <a href="../16/libpq-copy.html">16</a> / <a href="../15/libpq-copy.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-notify.html" title="32.9. Notification asynchrone"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.9. Notification asynchrone</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/libpq-copy.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-control.html" title="32.11. Fonctions de contrôle">32.11. Fonctions de contrôle <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.10\. Fonctions associées à la commande <code class="command">COPY</code> { id="LIBPQ-COPY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="libpq-copy.html#LIBPQ-COPY-SEND">32.10.1. Fonctions d'envoi de données pour <code class="command">COPY</code></a></span></dt><dt><span class="sect2"><a href="libpq-copy.html#LIBPQ-COPY-RECEIVE">32.10.2. Fonctions de réception des données de <code class="command">COPY</code></a></span></dt><dt><span class="sect2"><a href="libpq-copy.html#LIBPQ-COPY-DEPRECATED">32.10.3. Fonctions obsolètes pour <code class="command">COPY</code></a></span></dt></dl></div><a id="id-1.7.3.17.2" class="indexterm"></a><p>
   Dans <span class="productname">PostgreSQL</span>, la commande <code class="command">COPY</code>
   a des options pour lire ou écrire à
   partir de la connexion réseau utilisée par <span class="application">libpq</span>.
   Les fonctions décrites dans cette section autorisent les applications à prendre
   avantage de cette capacité en apportant ou en consommant les données copiées.
  </p><p>
   Le traitement complet est le suivant. L'application lance tout d'abord la
   commande SQL <code class="command">COPY</code> via <code class="function">PQexec</code><a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> ou une
   des fonctions équivalentes. La réponse à ceci (s'il n'y a pas d'erreur dans la
   commande) sera un objet <code class="structname">PGresult</code> avec un code de retour
   <code class="literal">PGRES_COPY_OUT</code> ou <code class="literal">PGRES_COPY_IN</code> (suivant
   la direction spécifiée pour la copie). L'application devrait alors utiliser les
   fonctions de cette section pour recevoir ou transmettre des lignes de données.
   Quand le transfert de données est terminé, un autre objet
   <code class="structname">PGresult</code> est renvoyé pour indiquer le succès ou l'échec du
   transfert. Son statut sera <code class="literal">PGRES_COMMAND_OK</code> en cas de succès
   et <code class="literal">PGRES_FATAL_ERROR</code> si un problème a été rencontré. À ce
   point, d'autres commandes SQL peuvent être exécutées via
   <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> (il n'est pas possible d'exécuter d'autres
   commandes SQL en utilisant la même connexion tant que l'opération
   <code class="command">COPY</code> est en cours).
  </p><p>
   Si une commande <code class="command">COPY</code> est lancée via
   <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> dans une chaîne qui pourrait contenir d'autres
   commandes supplémentaires, l'application doit continuer à récupérer les
   résultats via <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> après avoir terminé la séquence
   <code class="command">COPY</code>. C'est seulement quand <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> renvoie
   <code class="symbol">NULL</code> que vous pouvez être certain que la chaîne de commandes
   <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> est terminée et qu'il est possible de lancer
   d'autres commandes.
  </p><p>
   Les fonctions de cette section devraient seulement être exécutées pour obtenir
   un statut de résultat <code class="literal">PGRES_COPY_OUT</code> ou
   <code class="literal">PGRES_COPY_IN</code> à partir de <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> ou
   <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>.
  </p><p>
   Un objet <code class="structname">PGresult</code> gérant un de ces statuts comporte quelques
   données supplémentaires sur l'opération <code class="command">COPY</code> qui commence.
   Les données supplémentaires sont disponibles en utilisant les fonctions qui sont
   aussi utilisées en relation avec les résultats de requêtes :

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQNFIELDS-1"><span class="term"><code class="function">PQnfields</code><a id="id-1.7.3.17.7.3.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQNFIELDS-1" class="id_link">#</a></dt><dd><p>
       Renvoie le nombre de colonnes (champs) à copier.
      </p></dd><dt id="LIBPQ-PQBINARYTUPLES-1"><span class="term"><code class="function">PQbinaryTuples</code><a id="id-1.7.3.17.7.3.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQBINARYTUPLES-1" class="id_link">#</a></dt><dd><p>
       0 indique que le format de copie complet est textuel (lignes
       séparées par des retours chariots, colonnes séparées par des
       caractères de séparation, etc).
       1 indique que le format de copie complet est binaire. Voir
       <a class="xref" href="sql-copy.html" title="COPY"><span class="refentrytitle">COPY</span></a> pour plus
       d'informations.
      </p></dd><dt id="LIBPQ-PQFFORMAT-1"><span class="term"><code class="function">PQfformat</code><a id="id-1.7.3.17.7.3.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQFFORMAT-1" class="id_link">#</a></dt><dd><p>
       Renvoie le code de format (0 pour le texte, 1 pour le binaire)
       associé avec chaque colonne de l'opération de copie. Les codes de
       format par colonne seront toujours zéro si le format de copie complet
       est textuel, mais le format binaire supporte à la fois des colonnes
       textuelles et des colonnes binaires (néanmoins, avec l'implémentation
       actuelle de <code class="command">COPY</code>, seules les colonnes binaires
       apparaissent dans une copie binaire  donc pour le moment
       les formats par colonnes correspondent toujours au format complet).
      </p></dd></dl></div><p>
  </p></div>

### 32\.10\.1\. Fonctions d'envoi de données pour <code class="command">COPY</code> { id="LIBPQ-COPY-SEND" }

<div class="pgContent"><p>
    Ces fonctions sont utilisées pour envoyer des données lors d'un <code class="literal">COPY
     FROM STDIN</code>. Elles échoueront si elles sont appelées alors que la connexion
    ne se trouve pas dans l'état <code class="literal">COPY_IN</code>.
   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQPUTCOPYDATA"><span class="term"><code class="function">PQputCopyData</code><a id="id-1.7.3.17.8.3.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPUTCOPYDATA" class="id_link">#</a></dt><dd><p>
       Envoie des données au serveur pendant un état <code class="literal">COPY_IN</code>.
       </p><pre class="synopsis">int PQputCopyData(PGconn *conn,
                         const char *buffer,
                         int nbytes);
       </pre><p>
      </p><p>
       Transmet les données de <code class="command">COPY</code> dans le tampon spécifié
       (<em class="parameter"><code>buffer</code></em>), sur <em class="parameter"><code>nbytes</code></em> octets, au serveur. Le résultat
       vaut 1 si les données ont été placées dans la queue, zéro si elles n'ont
       pas été placées dans la queue à cause de tampons pleins (cela n'arrivera
       qu'en mode non bloquant) ou -1 si une erreur s'est produite. (Utilisez
       <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> pour récupérer des détails si la valeur de
       retour vaut -1. Si la valeur vaut zéro, attendez qu'il soit prêt à écrire et
       ré-essayez).
      </p><p>
       L'application peut diviser le flux de données de <code class="command">COPY</code>
       dans des tampons de taille adéquate. Les limites des tampons n'ont pas de
       signification sémantique lors de l'envoi. Le contenu du flux de données doit
       correspondre au format de données attendu par la commande
       <code class="command">COPY</code> ; voir <a class="xref" href="sql-copy.html" title="COPY"><span class="refentrytitle">COPY</span></a>
       pour des détails.
      </p></dd><dt id="LIBPQ-PQPUTCOPYEND"><span class="term"><code class="function">PQputCopyEnd</code><a id="id-1.7.3.17.8.3.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPUTCOPYEND" class="id_link">#</a></dt><dd><p>
       Envoie une indication de fin de transfert au serveur lors de l'état
       <code class="literal">COPY_IN</code>.
       </p><pre class="synopsis">int PQputCopyEnd(PGconn *conn,
                        const char *errormsg);
       </pre><p>
      </p><p>
       Termine l'opération <code class="literal">COPY_IN</code> avec succès si <em class="parameter"><code>errormsg</code></em>
       est <code class="symbol">NULL</code>. Si <em class="parameter"><code>errormsg</code></em> n'est pas
       <code class="symbol">NULL</code> alors <code class="command">COPY</code> est passé en échec,
       avec la chaîne pointée par <em class="parameter"><code>errormsg</code></em>
       comme message d'erreur. (Mais ne pas supposer que ce message d'erreur précis
       proviendra du serveur car le serveur pourrait avoir déjà échoué sur la commande
       <code class="command">COPY</code> pour des raisons qui lui sont propres).
      </p><p>
       Le résultat est 1 si le message de terminaison a été envoyé ; ou en
       mode non bloquant, cela peut seulement indiquer que le message de
       terminaison a été correctement mis en file d'attente. (En mode non
       bloquant, pour être certain que les données ont été correctement
       envoyées, vous devriez ensuite attendre que le mode écriture soit
       disponible puis appeler <a class="xref" href="libpq-async.html#LIBPQ-PQFLUSH"><code class="function">PQflush</code></a>, à répéter
       jusqu'à ce que 0 soit renvoyé). Zéro indique que la fonction n'a
       pas pu mettre en file d'attente le message de terminaison à cause d'une
       file pleine ; ceci ne peut survenir qu'en mode non bloquant. (Dans ce
       cas, attendez que le mode écriture soit disponible puis rappelez
       à nouveau la fonction <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTCOPYEND"><code class="function">PQputCopyEnd</code></a>). Si
       une erreur physique survient, -1 est renvoyé ; vous pouvez alors
       appeler <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> pour avoir plus de
       détails sur l'erreur.
      </p><p>
       Après un appel réussi à <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTCOPYEND"><code class="function">PQputCopyEnd</code></a>, appelez
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> pour obtenir le statut de résultat final de la commande
       <code class="command">COPY</code>. Vous pouvez attendre que le résultat soit disponible de la
       même façon. Puis, retournez au fonctionnement normal.
      </p></dd></dl></div></div>

### 32\.10\.2\. Fonctions de réception des données de <code class="command">COPY</code> { id="LIBPQ-COPY-RECEIVE" }

<div class="pgContent"><p>
    Ces fonctions sont utilisées pour recevoir des données lors d'un <code class="literal">COPY
     TO STDOUT</code>. Elles échoueront si elles sont appelées alors que la connexion
    n'est pas dans l'état <code class="literal">COPY_OUT</code>
   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQGETCOPYDATA"><span class="term"><code class="function">PQgetCopyData</code><a id="id-1.7.3.17.9.3.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETCOPYDATA" class="id_link">#</a></dt><dd><p>
       Reçoit des données à partir du serveur lors d'un état <code class="literal">COPY_OUT</code>.
       </p><pre class="synopsis">int PQgetCopyData(PGconn *conn,
                         char **buffer,
                         int async);
       </pre><p>
      </p><p>
       Tente d'obtenir une autre ligne de données du serveur lors d'une
       opération <code class="command">COPY</code>. Les données ne sont renvoyées qu'une ligne à
       la fois ; si seulement une ligne partielle est disponible, elle n'est pas
       renvoyée. Le retour d'une ligne avec succès implique l'allocation d'une portion
       de mémoire pour contenir les données. Le paramètre <em class="parameter"><code>buffer</code></em> ne doit
       pas être <code class="symbol">NULL</code>. <em class="parameter"><code>*buffer</code></em> est initialisé pour
       pointer vers la mémoire allouée ou vers <code class="symbol">NULL</code> au cas où aucun
       tampon n'est renvoyé. Un tampon résultat non <code class="symbol">NULL</code> devra être
       libéré en utilisant <a class="xref" href="libpq-misc.html#LIBPQ-PQFREEMEM"><code class="function">PQfreemem</code></a> lorsqu'il ne sera plus utile.
      </p><p>
       Lorsqu'une ligne est renvoyée avec succès, la valeur de retour est le
       nombre d'octets de la donnée dans la ligne (et sera donc toujours supérieur
       à zéro). La chaîne renvoyée est toujours terminée par un octet nul bien que ce
       ne soit utile que pour les <code class="command">COPY</code> textuels. Un résultat
       zéro indique que la commande <code class="command">COPY</code> est toujours en cours mais
       qu'aucune ligne n'est encore disponible (ceci est seulement possible lorsque
       <em class="parameter"><code>async</code></em> est vrai). Un résultat -1 indique que
       <code class="command">COPY</code> a terminé. Un résultat -2 indique qu'une erreur est
       survenue (consultez <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> pour en connaître la raison).
      </p><p>
       Lorsque <em class="parameter"><code>async</code></em> est vraie (différent de zéro),
       <a class="xref" href="libpq-copy.html#LIBPQ-PQGETCOPYDATA"><code class="function">PQgetCopyData</code></a> ne bloquera pas en attente d'entrée ; il
       renverra zéro si <code class="command">COPY</code> est toujours en cours mais qu'aucune
       ligne n'est encore disponible. (Dans ce cas, attendez qu'il soit prêt à
       lire puis appelez <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> avant d'appeler
       <a class="xref" href="libpq-copy.html#LIBPQ-PQGETCOPYDATA"><code class="function">PQgetCopyData</code></a> de nouveau). Quand <em class="parameter"><code>async</code></em> est faux (zéro),
       <a class="xref" href="libpq-copy.html#LIBPQ-PQGETCOPYDATA"><code class="function">PQgetCopyData</code></a> bloquera tant que les données ne seront pas
       disponibles ou tant que l'opération n'aura pas terminée.
      </p><p>
       Après que <a class="xref" href="libpq-copy.html#LIBPQ-PQGETCOPYDATA"><code class="function">PQgetCopyData</code></a> a renvoyé -1, appelez
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> pour obtenir le statut de résultat final de la commande
       <code class="command">COPY</code>. On peut attendre la disponibilité de ce résultat comme
       d'habitude. Puis, retournez aux opérations habituelles.
      </p></dd></dl></div></div>

### 32\.10\.3\. Fonctions obsolètes pour <code class="command">COPY</code> { id="LIBPQ-COPY-DEPRECATED" }

<div class="pgContent"><p>
    Ces fonctions représentent d'anciennes méthodes de gestion de
    <code class="command">COPY</code>. Bien qu'elles fonctionnent toujours, elles sont obsolètes à
    cause de leur pauvre gestion des erreurs, des méthodes inadéquates de
    détection d'une fin de transmission, et du manque de support des transferts
    binaires et des transferts non bloquants.
   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQGETLINE"><span class="term"><code class="function">PQgetline</code><a id="id-1.7.3.17.10.3.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETLINE" class="id_link">#</a></dt><dd><p>
       Lit une ligne de caractères terminée par un retour chariot (transmis
       par le serveur) dans un tampon de taille <em class="parameter"><code>length</code></em>.
       </p><pre class="synopsis">int PQgetline(PGconn *conn,
                     char *buffer,
                     int length);
       </pre><p>
      </p><p>
       Cette fonction copie jusqu'à <em class="parameter"><code>length</code></em>-1 caractères dans le tampon
       et convertit le retour chariot en un octet nul. <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINE"><code class="function">PQgetline</code></a>
       renvoie <code class="symbol">EOF</code> à la fin de l'entrée, 0 si la ligne entière a été
       lue et 1 si le tampon est complet mais que le retour chariot à la fin n'a pas
       encore été lu.
      </p><p>
       Notez que l'application doit vérifier si un retour chariot est constitué de
       deux caractères <code class="literal">\.</code>, ce qui indique que le serveur a terminé
       l'envoi des résultats de la commande <code class="command">COPY</code>. Si l'application
       peut recevoir des lignes de plus de <em class="parameter"><code>length</code></em>-1 caractères, une
       attention toute particulière est nécessaire pour s'assurer qu'elle reconnaisse
       la ligne <code class="literal">\.</code> correctement (et ne confond pas, par exemple,
       la fin d'une longue ligne de données pour une ligne de terminaison).
      </p></dd><dt id="LIBPQ-PQGETLINEASYNC"><span class="term"><code class="function">PQgetlineAsync</code><a id="id-1.7.3.17.10.3.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETLINEASYNC" class="id_link">#</a></dt><dd><p>
       Lit une ligne de données <code class="command">COPY</code>
       (transmise par le serveur) dans un tampon sans blocage.
       </p><pre class="synopsis">int PQgetlineAsync(PGconn *conn,
                          char *buffer,
                          int bufsize);
       </pre><p>
      </p><p>
       Cette fonction est similaire à <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINE"><code class="function">PQgetline</code></a> mais elle peut
       être utilisée par des applications qui doivent lire les données de
       <code class="command">COPY</code> de façon asynchrone, c'est-à-dire sans blocage. Après
       avoir lancé la commande <code class="command">COPY</code> et obtenu une réponse
       <code class="literal">PGRES_COPY_OUT</code>, l'application devrait appeler
       <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> et
       <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINEASYNC"><code class="function">PQgetlineAsync</code></a> jusqu'à ce que le signal de fin des données
       soit détecté.
      </p><p>
       Contrairement à <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINE"><code class="function">PQgetline</code></a>, cette fonction prend la
       responsabilité de détecter la fin de données.
      </p><p>
       À chaque appel, <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINEASYNC"><code class="function">PQgetlineAsync</code></a> renverra des données si une
       ligne de données complète est disponible dans le tampon d'entrée de
       <span class="application">libpq</span>. Sinon, aucune ligne n'est renvoyée jusqu'à l'arrivée du
       reste de la ligne. La fonction renvoie -1 si le marqueur de fin de copie des
       données a été reconnu, 0 si aucune donnée n'est disponible ou un nombre
       positif indiquant le nombre d'octets renvoyés. Si -1 est renvoyé, l'appelant
       doit ensuite appeler <a class="xref" href="libpq-copy.html#LIBPQ-PQENDCOPY"><code class="function">PQendcopy</code></a> puis retourner aux
       traitements habituels.
      </p><p>
       Les données renvoyées ne seront pas étendues au-delà de la limite de la ligne.
       Si possible, une ligne complète sera retournée en une fois. Mais si le tampon
       offert par l'appelant est trop petit pour contenir une ligne envoyée par le
       serveur, alors une ligne de données partielle sera renvoyée. Avec des données
       textuelles, ceci peut être détecté en testant si le dernier octet renvoyé est
       <code class="literal">\n</code> ou non (dans un <code class="command">COPY</code> binaire, l'analyse
       réelle du format de données <code class="command">COPY</code> sera nécessaire pour faire la
       détermination équivalente). La chaîne renvoyée n'est pas terminée par un
       octet nul. (Si vous voulez ajouter un octet nul de terminaison, assurez-vous de
       passer un <em class="parameter"><code>bufsize</code></em> inférieur de 1 par rapport à l'espace
       réellement disponible).
      </p></dd><dt id="LIBPQ-PQPUTLINE"><span class="term"><code class="function">PQputline</code><a id="id-1.7.3.17.10.3.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPUTLINE" class="id_link">#</a></dt><dd><p>
       Envoie une chaîne terminée par un octet nul au serveur. Renvoie 0 si tout va
       bien et <code class="symbol">EOF</code> s'il est incapable d'envoyer la chaîne.
       </p><pre class="synopsis">int PQputline(PGconn *conn,
                     const char *string);
       </pre><p>
      </p><p>
       Le flux de données de <code class="command">COPY</code> envoyé par une série d'appels à
       <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTLINE"><code class="function">PQputline</code></a> a le même format que celui renvoyé par
       <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINEASYNC"><code class="function">PQgetlineAsync</code></a>, sauf que les applications ne sont pas
       obligées d'envoyer exactement une ligne de données par appel à
       <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTLINE"><code class="function">PQputline</code></a> ; il est correct d'envoyer une ligne
       partielle ou plusieurs lignes par appel.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Avant le protocole 3.0 de <span class="productname">PostgreSQL</span>, il était
        nécessaire pour l'application d'envoyer explicitement les deux caractères
        <code class="literal">\.</code> comme ligne finale pour indiquer au serveur
        qu'elle a terminé l'envoi des données du <code class="command">COPY</code>.
        Bien que ceci fonctionne toujours, cette
        méthode est obsolète et la signification spéciale de <code class="literal">\.</code>
        pourrait être supprimée dans une prochaine version. (Elle va mal se
        comporter en mode <code class="literal">CSV</code>.) Il est suffisant d'appeler
        <a class="xref" href="libpq-copy.html#LIBPQ-PQENDCOPY"><code class="function">PQendcopy</code></a> après avoir envoyé les vraies données.
       </p></div></dd><dt id="LIBPQ-PQPUTNBYTES"><span class="term"><code class="function">PQputnbytes</code><a id="id-1.7.3.17.10.3.4.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPUTNBYTES" class="id_link">#</a></dt><dd><p>
       Envoie une chaîne non terminée par un octet nul au serveur. Renvoie 0 si tout
       va bien et <code class="symbol">EOF</code> s'il n'a pas été capable d'envoyer la chaîne.
       </p><pre class="synopsis">int PQputnbytes(PGconn *conn,
                       const char *buffer,
                       int nbytes);
       </pre><p>
      </p><p>
       C'est exactement comme <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTLINE"><code class="function">PQputline</code></a>, sauf que le tampon de
       données n'a pas besoin d'être terminé avec un octet nul car le nombre d'octets
       envoyés est spécifié directement. Utilisez cette procédure pour envoyer des
       données binaires.
      </p></dd><dt id="LIBPQ-PQENDCOPY"><span class="term"><code class="function">PQendcopy</code><a id="id-1.7.3.17.10.3.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQENDCOPY" class="id_link">#</a></dt><dd><p>
       Se synchronise avec le serveur.
       </p><pre class="synopsis">int PQendcopy(PGconn *conn);
       </pre><p>
       Cette fonction attend que le serveur ait terminé la copie. Elle devrait
       indiquer soit le moment où la dernière chaîne a été envoyée au serveur en utilisant
       <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTLINE"><code class="function">PQputline</code></a>, soit le moment où la dernière chaîne a été reçue
       du serveur en utilisant <code class="function">PQgetline</code>. Si ce n'est pas fait,
       le serveur renverra un <span class="quote">« <span class="quote">out of sync</span> »</span> (perte de
       synchronisation) au client. Au retour de cette fonction, le serveur est
       prêt à recevoir la prochaine commande SQL. Le code de retour 0 indique un
       succès complet et est différent de zéro dans le cas contraire (utilisez
       <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> pour récupérer des détails sur l'échec).
      </p><p>
       Lors de l'utilisation de <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>, l'application
       devrait répondre à un résultat <code class="literal">PGRES_COPY_OUT</code> en exécutant
       <a class="xref" href="libpq-copy.html#LIBPQ-PQGETLINE"><code class="function">PQgetline</code></a> de façon répétée, suivi par un
       <a class="xref" href="libpq-copy.html#LIBPQ-PQENDCOPY"><code class="function">PQendcopy</code></a> une fois la ligne de terminaison aperçue.
       Il devrait ensuite retourner à la boucle <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>
       jusqu'à ce que <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> renvoie un pointeur NULL. De
       façon similaire, un résultat <code class="literal">PGRES_COPY_IN</code> est traité par une
       série d'appels à <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTLINE"><code class="function">PQputline</code></a> suivis par un
       <a class="xref" href="libpq-copy.html#LIBPQ-PQENDCOPY"><code class="function">PQendcopy</code></a>, ensuite retour à la boucle
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>. Cet arrangement vous assurera qu'une commande
       <code class="command">COPY</code> intégrée dans une série de commandes
       <acronym class="acronym">SQL</acronym> sera exécutée correctement.
      </p><p>
       Les anciennes applications sont susceptibles de soumettre un
       <code class="command">COPY</code> via <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> et supposent que
       la transaction est faite après un
       <a class="xref" href="libpq-copy.html#LIBPQ-PQENDCOPY"><code class="function">PQendcopy</code></a>. Ceci fonctionnera correctement seulement si
       <code class="command">COPY</code> est la seule commande <acronym class="acronym">SQL</acronym> dans la
       chaîne de commandes.
      </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-notify.html" title="32.9. Notification asynchrone"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.9. Notification asynchrone</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/libpq-copy.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-control.html" title="32.11. Fonctions de contrôle">32.11. Fonctions de contrôle <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/libpq-copy.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
