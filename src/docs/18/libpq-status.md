---
title: "32.2. Fonctions de statut de connexion"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fonctions de statut de connexion</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/libpq-status.html">17</a> / <a href="../16/libpq-status.html">16</a> / <a href="../15/libpq-status.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-connect.html" title="32.1. Fonctions de contrôle de connexion à la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.1. Fonctions de contrôle de connexion à la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/libpq-status.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-exec.html" title="32.3. Fonctions d&#x27;exécution de commandes">32.3. Fonctions d&#x27;exécution de commandes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.2\. Fonctions de statut de connexion { id="LIBPQ-STATUS" }

<div class="pgContent"><p>
   Ces fonctions sont utilisées pour interroger le statut d'un objet de
   connexion existant.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    <a id="id-1.7.3.9.3.1.1" class="indexterm"></a>
    <a id="id-1.7.3.9.3.1.2" class="indexterm"></a>
    Les développeurs d'application <span class="application">libpq</span> devraient être
    attentif à maintenir l'abstraction <code class="structname">PGconn</code>.
    Utilisez les fonctions d'accès décrites ci-dessous pour obtenir le
    contenu de <code class="structname">PGconn</code>.
    Référencer les champs internes de <code class="structname">PGconn</code> en utilisant
    <code class="filename">libpq-int.h</code> n'est pas recommandé parce qu'ils sont sujets
    à modification dans le futur.
   </p></div><p>
   Les fonctions suivantes renvoient les valeurs des paramètres utilisés
   pour la connexion. Ces valeurs sont fixes pour la durée de vie de la
   connexion. Si une chaîne de connexion multi-hôtes est utilisée, les valeurs
   de <a class="xref" href="libpq-status.html#LIBPQ-PQHOST"><code class="function">PQhost</code></a>, <a class="xref" href="libpq-status.html#LIBPQ-PQPORT"><code class="function">PQport</code></a> et <a class="xref" href="libpq-status.html#LIBPQ-PQPASS"><code class="function">PQpass</code></a> peuvent changer si une nouvelle connexion est
   établie en utilisant le même objet <code class="structname">PGconn</code>. Les
   autres valeurs sont figées pour la durée de vie de l'objet
   <code class="structname">PGconn</code>.

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQDB"><span class="term"><code class="function">PQdb</code><a id="id-1.7.3.9.4.6.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQDB" class="id_link">#</a></dt><dd><p>
       Renvoie le nom de la base de données de la connexion.
       </p><pre class="synopsis">char *PQdb(const PGconn *conn);
       </pre><p>
      </p></dd><dt id="LIBPQ-PQUSER"><span class="term"><code class="function">PQuser</code><a id="id-1.7.3.9.4.6.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQUSER" class="id_link">#</a></dt><dd><p>
       Renvoie le nom d'utilisateur utilisé pour la connexion.
       </p><pre class="synopsis">char *PQuser(const PGconn *conn);
       </pre><p>
      </p></dd><dt id="LIBPQ-PQPASS"><span class="term"><code class="function">PQpass</code><a id="id-1.7.3.9.4.6.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPASS" class="id_link">#</a></dt><dd><p>
       Renvoie le mot de passe utilisé pour la connexion.
       </p><pre class="synopsis">char *PQpass(const PGconn *conn);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-status.html#LIBPQ-PQPASS"><code class="function">PQpass</code></a> retournera soit le mot de passe spécifié dans
       les paramètres de connexion, soit, s'il n'y en avait pas, le mot
       de passe obtenu depuis le <a class="link" href="libpq-pgpass.html" title="32.16. Fichier de mots de passe">fichier de mots de
        passe</a>. Dans ce dernier cas, si plusieurs hôtes étaient spécifiés
       dans les paramètres de connexion, il n'est pas possible de se fier au
       résultat de <a class="xref" href="libpq-status.html#LIBPQ-PQPASS"><code class="function">PQpass</code></a> jusqu'à l'établissement de la
       connexion. Le statut de la connexion peut être vérifié avec la
       fonction <a class="xref" href="libpq-status.html#LIBPQ-PQSTATUS"><code class="function">PQstatus</code></a>.
      </p></dd><dt id="LIBPQ-PQHOST"><span class="term"><code class="function">PQhost</code><a id="id-1.7.3.9.4.6.4.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQHOST" class="id_link">#</a></dt><dd><p>
       Renvoie le nom d'hôte du serveur utilisé pour la connexion. Cela peut
       être un nom d'hôte, une adresse IP ou un chemin de répertoire si la
       connexion est réalisée via un socket Unix. (Le cas du chemin se distingue
       par le fait que ce sera toujours un chemin absolu commençant par
       <code class="literal">/</code>.)
       </p><pre class="synopsis">char *PQhost(const PGconn *conn);
       </pre><p>
      </p><p>
       Si les paramètres de connexion <code class="literal">host</code> and
       <code class="literal">hostaddr</code> sont tous les deux précisés,
       alors <a class="xref" href="libpq-status.html#LIBPQ-PQHOST"><code class="function">PQhost</code></a> retournera
       <code class="literal">host</code>. Si seul <code class="literal">hostaddr</code> a été
       spécifié, c'est cela qui est retourné. Si plusieurs hôtes sont spécifiés
       dans les paramètres de connexion, <a class="xref" href="libpq-status.html#LIBPQ-PQHOST"><code class="function">PQhost</code></a> retourne
       l'hôte à qui l'on s'est effectivement connecté.
      </p><p>
       <a class="xref" href="libpq-status.html#LIBPQ-PQHOST"><code class="function">PQhost</code></a> retourne <code class="symbol">NULL</code> si l'argument
       <em class="parameter"><code>conn</code></em> est <code class="symbol">NULL</code>.
       Sinon, s'il y a une erreur en déterminant l'<code class="literal">host</code>
       (peut-être que la connexion n'a pas été complètement établie ou qu'il y
       a eu une erreur), il retourne une chaîne vide.
      </p><p>
       Si plusieurs hôtes ont été spécifiés dans les paramètres de connexion,
       il n'est pas possible de se baser sur le résultat de
       <a class="xref" href="libpq-status.html#LIBPQ-PQHOST"><code class="function">PQhost</code></a> avant l'établissement de la connexion.
       Le statut de la connexion peut être vérifié avec la fonction
       <a class="xref" href="libpq-status.html#LIBPQ-PQSTATUS"><code class="function">PQstatus</code></a>.
      </p></dd><dt id="LIBPQ-PQHOSTADDR"><span class="term"><code class="function">PQhostaddr</code><a id="id-1.7.3.9.4.6.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQHOSTADDR" class="id_link">#</a></dt><dd><p>
       Renvoie l'adresse IP du serveur de la connexion active.
       Ca peut être l'adresse résultant de la résolution d'un nom d'hôte,
       ou une adresse IP fournie par le paramètre <code class="literal">hostaddr</code>.
       </p><pre class="synopsis">
       char *PQhostaddr(const PGconn *conn);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-status.html#LIBPQ-PQHOSTADDR"><code class="function">PQhostaddr</code></a> renvoie <code class="symbol">NULL</code> si
       l'argument <em class="parameter"><code>conn</code></em> est <code class="symbol">NULL</code>.
       Sinon, si une erreur survient en produisant l'information sur
       l'hôte (peut-être parce que la connexion n'a pas été complètement
       établie ou qu'elle a subi une erreur), renvoie une chaîne vide.
      </p></dd><dt id="LIBPQ-PQPORT"><span class="term"><code class="function">PQport</code><a id="id-1.7.3.9.4.6.6.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPORT" class="id_link">#</a></dt><dd><p>
       Renvoie le numéro de port utilisé pour la connexion active.
       </p><pre class="synopsis">char *PQport(const PGconn *conn);
       </pre><p>
      </p><p>
       Si de multiples ports étaient spécifiés dans les paramètres de
       connexion, <a class="xref" href="libpq-status.html#LIBPQ-PQPORT"><code class="function">PQport</code></a> renvoie le port auquel on est
       effectivement connecté.
      </p><p>
       <code class="function">PQport</code> retourne <code class="symbol">NULL</code> si l'argument
       <em class="parameter"><code>conn</code></em> est <code class="symbol">NULL</code>.
       Sinon, s'il y a une erreur en déterminant le <code class="literal">port</code>
       (peut-être que la connexion n'a pas été complètement établie ou qu'il y
       a eu une erreur), il retourne une chaîne vide.
      </p><p>
       Si plusieurs ports ont été spécifiés dans les paramètres de connexion,
       il n'est pas possible de se baser sur le résultat de
       <a class="xref" href="libpq-status.html#LIBPQ-PQPORT"><code class="function">PQport</code></a> avant l'établissement de la connexion.
       Le statut de la connexion peut être vérifié avec la fonction
       <a class="xref" href="libpq-status.html#LIBPQ-PQSTATUS"><code class="function">PQstatus</code></a>.
      </p></dd><dt id="LIBPQ-PQTTY"><span class="term"><code class="function">PQtty</code><a id="id-1.7.3.9.4.6.7.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQTTY" class="id_link">#</a></dt><dd><p>
       Cette fonction ne fait plus rien, mais elle reste disponible pour des
       raisons de compatibilité ascendante. La fonction renvoie toujours une
       chaîne vide ou <code class="symbol">NULL</code> si l'argument
       <em class="parameter"><code>conn</code></em> vaut <code class="symbol">NULL</code>.
       </p><pre class="synopsis">char *PQtty(const PGconn *conn);
       </pre><p>
      </p></dd><dt id="LIBPQ-PQOPTIONS"><span class="term"><code class="function">PQoptions</code><a id="id-1.7.3.9.4.6.8.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQOPTIONS" class="id_link">#</a></dt><dd><p>
       Renvoie les options en ligne de commande passées lors de la demande de
       connexion.
       </p><pre class="synopsis">char *PQoptions(const PGconn *conn);
       </pre><p>
      </p></dd></dl></div><p>
  </p><p>
   Les fonctions suivantes renvoient des données de statut qui peuvent changer
   suite à des opérations sur l'objet <code class="structname">PGconn</code>.

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQSTATUS"><span class="term"><code class="function">PQstatus</code><a id="id-1.7.3.9.5.2.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSTATUS" class="id_link">#</a></dt><dd><p>
       Renvoie l'état de la connexion.
       </p><pre class="synopsis">ConnStatusType PQstatus(const PGconn *conn);
       </pre><p>
      </p><p>
       Le statut peut prendre un certain nombre de valeurs. Néanmoins,
       deux seulement ne concernent pas les procédures de connexion
       asynchrone : <code class="symbol">CONNECTION_OK</code> et
       <code class="symbol">CONNECTION_BAD</code>. Une bonne connexion à la base de
       données a l'état <code class="symbol">CONNECTION_OK</code>. Une tentative de
       connexion ayant échoué est signalée par le statut
       <code class="symbol">CONNECTION_BAD</code>. D'habitude, un état OK le restera
       jusqu'à <a class="xref" href="libpq-connect.html#LIBPQ-PQFINISH"><code class="function">PQfinish</code></a> mais un échec dans les communications
       peut résulter en un statut changeant prématurément en
       <code class="symbol">CONNECTION_BAD</code>. Dans ce cas, l'application peut
       essayer de rattraper la situation en appelant <a class="xref" href="libpq-connect.html#LIBPQ-PQRESET"><code class="function">PQreset</code></a>.
      </p><p>
       Voir l'entrée de <a class="xref" href="libpq-connect.html#LIBPQ-PQCONNECTSTARTPARAMS"><code class="function">PQconnectStartParams</code></a>, <code class="function">PQconnectStart</code> et de
       <code class="function">PQconnectPoll</code> à propos des autres codes de statut qui
       pourraient être renvoyés.
      </p></dd><dt id="LIBPQ-PQTRANSACTIONSTATUS"><span class="term"><code class="function">PQtransactionStatus</code><a id="id-1.7.3.9.5.2.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQTRANSACTIONSTATUS" class="id_link">#</a></dt><dd><p>
       Renvoie l'état actuel de la transaction du serveur.
       </p><pre class="synopsis">PGTransactionStatusType PQtransactionStatus(const PGconn *conn);
       </pre><p>

       Le statut peut être <code class="literal">PQTRANS_IDLE</code> (actuellement inactif),
       <code class="literal">PQTRANS_ACTIVE</code> (une commande est en cours),
       <code class="literal">PQTRANS_INTRANS</code> (inactif, dans un bloc de transaction
       valide) ou <code class="literal">PQTRANS_INERROR</code> (inactif, dans un bloc de
       transaction échoué). <code class="literal">PQTRANS_UNKNOWN</code> est rapporté si la
       connexion est mauvaise. <code class="literal">PQTRANS_ACTIVE</code> n'est rapporté
       que si une requête a été envoyée au serveur et n'est pas encore terminée.
      </p></dd><dt id="LIBPQ-PQPARAMETERSTATUS"><span class="term"><code class="function">PQparameterStatus</code><a id="id-1.7.3.9.5.2.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPARAMETERSTATUS" class="id_link">#</a></dt><dd><p>
       Recherche la valeur en cours d'un paramètre du serveur.
       </p><pre class="synopsis">const char *PQparameterStatus(const PGconn *conn, const char *paramName);
       </pre><p>

       Certaines valeurs de paramètres sont rapportées par le serveur automatiquement ou
       lorsque leur valeurs changent. <a class="xref" href="libpq-status.html#LIBPQ-PQPARAMETERSTATUS"><code class="function">PQparameterStatus</code></a> peut être utilisé
       pour interroger ces paramètres. Il renvoie la valeur en cours d'un
       paramètre s'il est connu et <code class="symbol">NULL</code> si le paramètre est inconnu.
      </p><p>
       Les paramètres renvoyées par la version actuelle incluent
       </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="varname">application_name</code></td><td><code class="varname">scram_iterations</code></td></tr><tr><td><code class="varname">client_encoding</code></td><td><code class="varname">search_path</code></td></tr><tr><td><code class="varname">DateStyle</code></td><td><code class="varname">server_encoding</code></td></tr><tr><td><code class="varname">default_transaction_read_only</code></td><td><code class="varname">server_version</code></td></tr><tr><td><code class="varname">in_hot_standby</code></td><td><code class="varname">session_authorization</code></td></tr><tr><td><code class="varname">integer_datetimes</code></td><td><code class="varname">standard_conforming_strings</code></td></tr><tr><td><code class="varname">IntervalStyle</code></td><td><code class="varname">TimeZone</code></td></tr><tr><td><code class="varname">is_superuser</code></td><td> </td></tr></table><p>
       (<code class="varname">default_transaction_read_only</code> et
       <code class="varname">in_hot_standby</code> n'étaient pas renvoyés dans les
       versions antérieures à la 14 ;
       <code class="varname">scram_iterations</code> n'était pas renvoyée dans les
       versions antérieures à la 16 ; <code class="varname">search_path</code>
       n'était pas renvoyée avant la 18.)
       Notez que
       <code class="varname">server_version</code>,
       <code class="varname">server_encoding</code> et
       <code class="varname">integer_datetimes</code>
       ne peuvent pas changer après le lancement du serveur.
      </p><p>
       Si aucune valeur n'est indiquée pour <code class="varname">standard_conforming_strings</code>,
       les applications peuvent considérer qu'elle vaut <code class="literal">off</code>,
       c'est-à-dire que les antislashs sont traités comme des échappements dans les
       chaînes littérales. De plus, la présence de ce paramètre peut être pris
       comme une indication que la syntaxe d'échappement de chaîne
       (<code class="literal">E'...'</code>) est acceptée.
      </p><p>
       Bien que le pointeur renvoyé est déclaré <code class="literal">const</code>, il pointe en fait
       vers un stockage mutable associé à la structure <code class="literal">PGconn</code>. Il est
       déconseillé de supposer que le pointeur restera valide pour toutes les
       requêtes.
      </p></dd><dt id="LIBPQ-PQFULLPROTOCOLVERSION"><span class="term"><code class="function">PQfullProtocolVersion</code><a id="id-1.7.3.9.5.2.4.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQFULLPROTOCOLVERSION" class="id_link">#</a></dt><dd><p>
       Interroge le protocole client/serveur actuellement utilisé.
</p><pre class="synopsis">
int PQfullProtocolVersion(const PGconn *conn);
</pre><p>
       Les applications pourraient vouloir utiliser cette fonction pour
       déterminer si certaines fonctionnalités sont prises en compte. Le
       résultat est formé par la multiplication du numéro de version majeure
       du serveur par 10000 et en ajoutant le numéro de version mineure. Pare
       exemple, la version 3.2 serait renvoyée avec 30002, et la version 4.0
       serait renvoyée avec 40000. Zéro est renvoyée si la connexion est
       mauvaise. Le protocole 3.0 est pris en compte par les versions 7.4 et
       supérieures du serveur <span class="productname">PostgreSQL</span>.
      </p><p>
       La version du protocole ne changera pas une fois que l'étape de connexion
       est terminée, mais elle peut théoriquement changer lors d'une
       réinitialisation de connexion.
      </p></dd><dt id="LIBPQ-PQPROTOCOLVERSION"><span class="term"><code class="function">PQprotocolVersion</code><a id="id-1.7.3.9.5.2.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQPROTOCOLVERSION" class="id_link">#</a></dt><dd><p>
       Interroge le protocole majeur interface/moteur lors de son utilisation.
       </p><pre class="synopsis">int PQprotocolVersion(const PGconn *conn); </pre><p>
       Contrairement à <a class="xref" href="libpq-status.html#LIBPQ-PQFULLPROTOCOLVERSION"><code class="function">PQfullProtocolVersion</code></a>, elle
       renvoie seulement la version majeure du protocole utilisée mais elle
       est acceptée par un plus grand nombre de versions de libpq (jusqu'à la
       7.4). Actuellement, les valeurs possibles sont
       3 (protocole 3.0) ou zéro (mauvaise connexion). Avant la version 14.0,
       libpq pouvait aussi renvoyer la valeur 2 (protocole 2.0).
      </p></dd><dt id="LIBPQ-PQSERVERVERSION"><span class="term"><code class="function">PQserverVersion</code><a id="id-1.7.3.9.5.2.6.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSERVERVERSION" class="id_link">#</a></dt><dd><p>
       Renvoie un entier représentant la version du moteur.
       </p><pre class="synopsis">int PQserverVersion(const PGconn *conn);</pre><p>
      </p><p>
       Les applications peuvent utiliser cette fonction pour déterminer la
       version du serveur de bases de données où ils sont connectés Le
       résultat est obtenu en multipliant le numéro de version majeure de la
       bibliothèque par 10000 et en ajoutant le numéro de version mineure. Par
       exemple, la version 10.1 renverra 100001, et la version 11.0 renverra
       110000. Zéro est renvoyé si la connexion est mauvaise.
      </p><p>
       Avant la version majeure 10, <span class="productname">PostgreSQL</span>
       utilisait des numéros de version en trois parties, pour lesquelles les
       deux premières parties représentaient la version majeure. Pour ces
       versions, <code class="function">PQlibVersion</code> utilise deux chiffres pour
       chaque partie. Par exemple, la version 9.1.5 renverra 90105, et la
       version 9.2.0 renverra 90200.
      </p><p>
       De ce fait, pour déterminer la compatibilité de certaines
       fonctionnalités, les applications devrait diviser le résultat de
       <a class="xref" href="libpq-status.html#LIBPQ-PQSERVERVERSION"><code class="function">PQserverVersion</code></a> par 100, et non pas par 10000,
       pour déterminer le numéro de version majeure logique. Dans toutes les
       versions, seuls les deux derniers chiffres diffèrent entre des versions
       mineures (versions correctives).
      </p></dd><dt id="LIBPQ-PQERRORMESSAGE"><span class="term">
      <code class="function">PQerrorMessage</code><a id="id-1.7.3.9.5.2.7.1.2" class="indexterm"></a>
      <a id="id-1.7.3.9.5.2.7.1.3" class="indexterm"></a>
     </span> <a href="#LIBPQ-PQERRORMESSAGE" class="id_link">#</a></dt><dd><p>
       Renvoie le dernier message d'erreur généré par une opération sur la
       connexion.
       </p><pre class="synopsis">char *PQerrorMessage(const PGconn* conn);
       </pre><p>
      </p><p>
       Pratiquement toutes les fonctions <span class="application">libpq</span> initialiseront
       un message pour <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> en cas d'échec.
       Notez que, par convention dans <span class="application">libpq</span>, un résultat
       non vide de <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> peut courir sur plusieurs lignes
       et finira par un retour chariot.
       L'appelant ne devrait pas libérer directement le
       résultat. Il sera libéré quand le pointeur <code class="structname">PGconn</code> associé
       sera passé à <a class="xref" href="libpq-connect.html#LIBPQ-PQFINISH"><code class="function">PQfinish</code></a>. La chaîne résultante n'est pas
       supposée rester la même pendant les opérations
       sur la structure <code class="literal">PGconn</code>.
      </p></dd><dt id="LIBPQ-PQSOCKET"><span class="term"><code class="function">PQsocket</code><a id="id-1.7.3.9.5.2.8.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSOCKET" class="id_link">#</a></dt><dd><p>
       Obtient le descripteur de fichier du socket de la connexion au serveur.
       Un descripteur valide sera plus grand ou égal à 0 ; un résultat de
       -1 indique qu'aucune connexion au serveur n'est actuellement ouverte
       (ceci ne changera pas lors du fonctionnement habituel, mais pourrait changer
       lors de la mise en place de la connexion ou lors d'une réinitialisation).
       </p><pre class="synopsis">int PQsocket(const PGconn *conn);
       </pre><p>
      </p></dd><dt id="LIBPQ-PQBACKENDPID"><span class="term"><code class="function">PQbackendPID</code><a id="id-1.7.3.9.5.2.9.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQBACKENDPID" class="id_link">#</a></dt><dd><p>
       Renvoie l'identifiant du processus
       (<acronym class="acronym">PID</acronym>)<a id="id-1.7.3.9.5.2.9.2.1.2" class="indexterm"></a> du serveur
       gérant cette connexion.
       </p><pre class="synopsis">int PQbackendPID(const PGconn *conn);
       </pre><p>
      </p><p>
       Le <acronym class="acronym">PID</acronym> du processus backend est utile pour des raisons de
       débogage et pour la comparaison avec les messages
       <code class="command">NOTIFY</code> (qui incluent le <acronym class="acronym">PID</acronym> du
       processus serveur lançant la notification). Notez que le
       <acronym class="acronym">PID</acronym> appartient à un processus exécuté sur l'hôte du
       serveur de bases de données et non pas sur l'hôte local !
      </p></dd><dt id="LIBPQ-PQCONNECTIONNEEDSPASSWORD"><span class="term"><code class="function">PQconnectionNeedsPassword</code><a id="id-1.7.3.9.5.2.10.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCONNECTIONNEEDSPASSWORD" class="id_link">#</a></dt><dd><p>
       Renvoie true (1) si la méthode d'authentification de la connexion
       nécessite un mot de passe, mais qu'aucun n'est disponible.
       Renvoie false (0) sinon.

       </p><pre class="synopsis">
        int PQconnectionNeedsPassword(const PGconn *conn);
       </pre><p>

      </p><p>
       Cette fonction peut être utilisée après un échec de
       connexion pour décider s'il faut demander un mot de passe à l'utilisateur.
      </p></dd><dt id="LIBPQ-PQCONNECTIONUSEDPASSWORD"><span class="term"><code class="function">PQconnectionUsedPassword</code><a id="id-1.7.3.9.5.2.11.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCONNECTIONUSEDPASSWORD" class="id_link">#</a></dt><dd><p>
       Renvoie true (1) si la méthode d'authentification de la connexion a
       utilisé un mot de passe. Renvoie false (0) sinon.

       </p><pre class="synopsis">
        int PQconnectionUsedPassword(const PGconn *conn);
       </pre><p>

      </p><p>
       Cette fonction peut être utilisée après une connexion, réussie ou en
       échec, pour détecter si le serveur demande un mot de passe.
      </p></dd><dt id="LIBPQ-PQCONNECTIONUSEDGSSAPI"><span class="term"><code class="function">PQconnectionUsedGSSAPI</code><a id="id-1.7.3.9.5.2.12.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCONNECTIONUSEDGSSAPI" class="id_link">#</a></dt><dd><p>
       Renvoie true (1) si la méthode d'authentification a bien utilisé
       GSSAPI. Renvoie false (0) sinon.

</p><pre class="synopsis">
int PQconnectionUsedGSSAPI(const PGconn *conn);
</pre><p>
      </p><p>
       Cette fonction peut être utilisée pour détecter si la connexion a été
       authentifiée avec GSSAPI.
      </p></dd></dl></div><p>
  </p><p>
   Les fonctions ci-dessous renvoient des informations relatives à
   SSL. Cette information ne change généralement pas après qu'une
   connexion soit établie.
   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQSSLINUSE"><span class="term"><code class="function">PQsslInUse</code><a id="id-1.7.3.9.6.1.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSSLINUSE" class="id_link">#</a></dt><dd><p>
       Renvoie true (1) si la connexion utilise SSL, false (0) dans le cas contraire.

       </p><pre class="synopsis">
int PQsslInUse(const PGconn *conn);
       </pre><p>
      </p></dd><dt id="LIBPQ-PQSSLATTRIBUTE"><span class="term"><code class="function">PQsslAttribute</code><a id="id-1.7.3.9.6.1.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSSLATTRIBUTE" class="id_link">#</a></dt><dd><p>
       Renvoie des informations relatives à SSL à propos de la connexion.

       </p><pre class="synopsis">
const char *PQsslAttribute(const PGconn *conn, const char *attribute_name);
       </pre><p>
      </p><p>
       La liste des attributs disponibles varie en fonction de la bibliothèque
       SSL utilisée, et du type de la connexion. Renvoie NULL si la connexion
       n'utilise pas SSL ou si le nom de l'attribut spécifié n'est pas défini
       pour la bibliothèque utilisée.
      </p><p>
       Les attributs suivants sont communément disponibles :
       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">library</code></span></dt><dd><p>
           Nom de l'implémentation SSL utilisée. (À ce jour seul
           <code class="literal">"OpenSSL"</code> est implémenté)
          </p></dd><dt><span class="term"><code class="literal">protocol</code></span></dt><dd><p>
           Version de SSL/TLS utilisée. Les valeurs courantes sont
           <code class="literal">"TLSv1"</code>, <code class="literal">"TLSv1.1"</code>
           and <code class="literal">"TLSv1.2"</code>, mais une implémentation
           peut renvoyer d'autres chaînes si d'autres protocoles
           sont utilisés.
          </p></dd><dt><span class="term"><code class="literal">key_bits</code></span></dt><dd><p>
           Nombre de bits de la clef utilisée par l'algorithme de chiffrement.
          </p></dd><dt><span class="term"><code class="literal">cipher</code></span></dt><dd><p>
           Le nom raccourci de la suite cryptographique utilisée,
           par exemple <code class="literal">"DHE-RSA-DES-CBC3-SHA"</code>. Les noms
           sont spécifiques à chaque implémentation.
          </p></dd><dt><span class="term"><code class="literal">compression</code></span></dt><dd><p>
           Renvoie "on" si la compression SSL est utilisée, sinon renvoie
           "off".
          </p></dd><dt><span class="term"><code class="literal">alpn</code></span></dt><dd><p>
            Protocole d'application sélectionné par l'extension TLS ALPN
            (<span class="foreignphrase"><em class="foreignphrase">TLS Application-Layer Protocol
            Negotiation</em></span>). Le seul protocole accepté par la
            libpq est <code class="literal">postgresql</code>, donc c'est principalement
            utile pour vérifier si le serveur accepte ALPN ou non. Chaîne vide
            si ALPN n'était pas utilisé.
           </p></dd></dl></div><p>
      </p><p>
       Comme cas particulier, l'attribut <code class="literal">library</code> peut être
       requêté sans connexion en passant NULL à l'argument
       <code class="literal">conn</code>. Le résultat sera le nom de la bibliothèque SSL
       par défaut ou NULL si <span class="application">libpq</span> a été compilé sans
       le support SSL. (Avant <span class="productname">PostgreSQL</span> version 15,
       passer NULL pour l'argument <code class="literal">conn</code> résultait toujours en
       un NULL. Les programmes clients qui ont besoin de différencier entrer
       les implémentations nouvelle et ancienne dans ce cas peuvent vérifier la
       macro <code class="literal">LIBPQ_HAS_SSL_LIBRARY_DETECTION</code>.)
      </p></dd><dt id="LIBPQ-PQSSLATTRIBUTENAMES"><span class="term"><code class="function">PQsslAttributeNames</code><a id="id-1.7.3.9.6.1.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSSLATTRIBUTENAMES" class="id_link">#</a></dt><dd><p>
       Renvoie un tableau des noms d'attribut SSL qui peuvent être utilisés
       dans <code class="function">PQsslAttribute()</code>. Le tableau est
       terminé par un pointeur NULL.
       </p><pre class="synopsis">
const char * const * PQsslAttributeNames(const PGconn *conn);
       </pre><p>
      </p><p>
       Si <code class="literal">conn</code> vaut NULL, les attributs disponibles pour
       la bibliothèque SSL par défaut ou une liste vide si
       <span class="application">libpq</span> a été compilé sans le support de SSL.
       Si <code class="literal">conn</code> n'est pas NULL, les attributs disponibles
       pour la bibliothèque SSL utilisée pour la connexion sont renvoyés, ou
       une liste vide si la connexion n'est pas chiffrée.
      </p></dd><dt id="LIBPQ-PQSSLSTRUCT"><span class="term"><code class="function">PQsslStruct</code><a id="id-1.7.3.9.6.1.4.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSSLSTRUCT" class="id_link">#</a></dt><dd><p>
       Renvoie un pointeur sur un objet SSL qui est dépendant de
       l'implémentation et qui décrit la connexion. Renvoie NULL si la
       connexion n'est pas chiffrée ou si le type demandé d'un objet n'est pas
       disponible à partir de l'implémentation SSL de la connexion.
       </p><pre class="synopsis">
void *PQsslStruct(const PGconn *conn, const char *struct_name);
       </pre><p>
      </p><p>
       Là où les structures disponibles dépendent de l'implémentation SSL
       utilisée. Pour <span class="productname">OpenSSL</span>, il y a une structure,
       disponible sous le nom <code class="literal">OpenSSL</code>, qui renvoie un
       pointeur sur la structure <code class="literal">SSL</code>
       d'<span class="productname">OpenSSL</span>. Un exemple de code utilisant cette
       fonction pourrait être :
       </p><pre class="programlisting">
 #include &lt;libpq-fe.h&gt;
 #include &lt;openssl/ssl.h&gt;

 ...

     SSL *ssl;

     dbconn = PQconnectdb(...);
     ...

     ssl = PQsslStruct(dbconn, "OpenSSL");
     if (ssl)
     {
         /* utilisez les fonctions OpenSSL pour accéder à ssl */
     }
 </pre><p>
      </p><p>
       Cette structure peut être utilisée pour vérifier les niveaux
       de chiffrement, les certificats du serveur, etc. Référez-vous à
       la documentation d'<span class="productname">OpenSSL</span> pour des
       informations sur cette structure.
      </p></dd><dt id="LIBPQ-PQGETSSL"><span class="term"><code class="function">PQgetssl</code><a id="id-1.7.3.9.6.1.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETSSL" class="id_link">#</a></dt><dd><p>
       <a id="id-1.7.3.9.6.1.5.2.1.1" class="indexterm"></a>
       Renvoie la structure SSL utilisée dans la connexion, ou NULL si
       SSL n'est pas utilisé.

</p><pre class="synopsis">
void *PQgetssl(const PGconn *conn);
       </pre><p>
      </p><p>
       Cette fonction est équivalente à <code class="literal">PQsslStruct(conn,
       "OpenSSL")</code>. Elle ne devrait pas être utilisée dans les
        nouvelles applications, car la structure renvoyée est spécifique à
        <span class="productname">OpenSSL</span> et ne sera pas disponible si une
        autre implémentation <acronym class="acronym">SSL</acronym> est utilisée. Pour
        vérifier si une connexion utilise SSL, appelez plutôt <a class="xref" href="libpq-status.html#LIBPQ-PQSSLINUSE"><code class="function">PQsslInUse</code></a>, et, pour plus de détails à propos de la
        connexion, utilisez <a class="xref" href="libpq-status.html#LIBPQ-PQSSLATTRIBUTE"><code class="function">PQsslAttribute</code></a>.
      </p></dd></dl></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-connect.html" title="32.1. Fonctions de contrôle de connexion à la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.1. Fonctions de contrôle de connexion à la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/libpq-status.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-exec.html" title="32.3. Fonctions d&#x27;exécution de commandes">32.3. Fonctions d&#x27;exécution de commandes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/libpq-status.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
