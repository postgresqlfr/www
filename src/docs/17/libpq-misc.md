---
title: "32.12. Fonctions diverses"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fonctions diverses</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-misc.html">18</a> / <strong>17</strong> / <a href="../16/libpq-misc.html">16</a> / <a href="../15/libpq-misc.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-control.html" title="32.11. Fonctions de contrôle"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.11. Fonctions de contrôle</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-misc.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-notice-processing.html" title="32.13. Traitement des messages">32.13. Traitement des messages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.12\. Fonctions diverses { id="LIBPQ-MISC" }

<div class="pgContent"><p>
   Comme toujours, certaines fonctions ne sont pas catégorisables.
  </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQFREEMEM"><span class="term"><code class="function">PQfreemem</code><a id="id-1.7.3.19.3.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQFREEMEM" class="id_link">#</a></dt><dd><p>
      Libère la mémoire allouée par <span class="application">libpq</span>.
      </p><pre class="synopsis">
       void PQfreemem(void *ptr);
      </pre><p>
     </p><p>
      Libère la mémoire allouée par <span class="application">libpq</span>,
      particulièrement <a class="xref" href="libpq-exec.html#LIBPQ-PQESCAPEBYTEACONN"><code class="function">PQescapeByteaConn</code></a>,
      <a class="xref" href="libpq-exec.html#LIBPQ-PQESCAPEBYTEA"><code class="function">PQescapeBytea</code></a>,
      <a class="xref" href="libpq-exec.html#LIBPQ-PQUNESCAPEBYTEA"><code class="function">PQunescapeBytea</code></a>,
      et <code class="function">PQnotifies</code>. Il est particulièrement important
      que cette fonction, plutôt que <code class="function">free()</code>, soit utilisée
      sur Microsoft Windows. Ceci est dû au fait qu'allouer de la mémoire dans une
      DLL et la relâcher dans l'application ne marche que si les drapeaux
      multi-thread/mon-thread, release/debug et static/dynamic sont les mêmes
      pour la DLL et l'application. Sur les plateformes autres que Microsoft
      Windows, cette fonction est identique à la fonction
      <code class="function">free()</code> de la bibliothèque standard.
     </p></dd><dt id="LIBPQ-PQCONNINFOFREE"><span class="term"><code class="function">PQconninfoFree</code><a id="id-1.7.3.19.3.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCONNINFOFREE" class="id_link">#</a></dt><dd><p>
      Libère les structures de données allouées par
      <a class="xref" href="libpq-connect.html#LIBPQ-PQCONNDEFAULTS"><code class="function">PQconndefaults</code></a> ou <a class="xref" href="libpq-connect.html#LIBPQ-PQCONNINFOPARSE"><code class="function">PQconninfoParse</code></a>.
      </p><pre class="synopsis">
       void PQconninfoFree(PQconninfoOption *connOptions);
      </pre><p>

      Si l'argument est un pointeur <code class="symbol">NULL</code>, aucune opération
      n'est réalisée.
     </p><p>
      Un simple appel à <a class="xref" href="libpq-misc.html#LIBPQ-PQFREEMEM"><code class="function">PQfreemem</code></a> ne suffira pas car le
      tableau contient des références à des chaînes complémentaires.
     </p></dd><dt id="LIBPQ-PQENCRYPTPASSWORDCONN"><span class="term"><code class="function">PQencryptPasswordConn</code><a id="id-1.7.3.19.3.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQENCRYPTPASSWORDCONN" class="id_link">#</a></dt><dd><p>
      Prépare la forme chiffrée du mot de passe <span class="productname">PostgreSQL</span>.
      </p><pre class="synopsis">
      char *PQencryptPasswordConn(PGconn *conn, const char *passwd, const char *user, const char *algorithm);
      </pre><p>
      Cette fonction est utilisée par les applications clientes qui souhaitent envoyer
      des commandes comme <code class="literal">ALTER USER joe PASSWORD 'passe'</code>.
      Une bonne pratique est de ne pas envoyer le mot de passe en clair dans une
      telle commande car le mot de passe serait exposé dans les journaux, les affichages
      d'activité et ainsi de suite. À la place, utilisez cette fonction pour convertir
      le mot de passe sous forme chiffrée avant de l'envoyer.
     </p><p>
      Les arguments <em class="parameter"><code>passwd</code></em> et
      <em class="parameter"><code>user</code></em> sont le mot de passe en clair et le nom
      SQL de l'utilisateur correspondant.
      <em class="parameter"><code>algorithm</code></em> spécifie l'algorithme de chiffrement à
      utiliser pour chiffrer le mot de passe. Pour le moment, les algorithmes
      supportés sont <code class="literal">md5</code> et <code class="literal">scram-sha-256</code>
      (<code class="literal">on</code> et <code class="literal">off</code> sont également acceptés
      comme des alias pour <code class="literal">md5</code>, pour compatibilité avec les
      versions des anciens serveurs). Veuillez noter que le support de
      <code class="literal">scram-sha-256</code> a été introduit dans la version 10 de
      <span class="productname">PostgreSQL</span>, et ne fonctionnera pas
      correctement avec des versions de serveur plus ancienne. Si
      <em class="parameter"><code>algorithm</code></em> est <code class="symbol">NULL</code>, cette
      fonction demandera au serveur la valeur actuelle du réglage
      <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a>. Cela peut être bloquant, et
      échouera si la transaction courante est annulée ou si la connexion est
      occupée à effectuer une autre requête. Si vous souhaitez utiliser
      l'algorithme par défaut du serveur mais que vous voulez éviter un
      blocage, vérifiez vous-même <code class="varname">password_encryption</code> avant
      d'appeler <a class="xref" href="libpq-misc.html#LIBPQ-PQENCRYPTPASSWORDCONN"><code class="function">PQencryptPasswordConn</code></a>, et fournissez cette
      valeur pour <em class="parameter"><code>algorithm</code></em>.
     </p><p>
      La valeur retournée est une chaîne allouée par
      <code class="function">malloc</code>. L'appelant peut partir du principe que la
      chaîne ne contient pas de caractères spéciaux qui nécessiteraient un
      échappement. Utilisez <a class="xref" href="libpq-misc.html#LIBPQ-PQFREEMEM"><code class="function">PQfreemem</code></a> pour libérer le
      résultat quand vous avez fini de l'utiliser. En cas d'erreur,
      <code class="symbol">NULL</code> est retourné, et un message d'erreur adéquat est
      stocké dans l'objet de connexion.
     </p></dd><dt id="LIBPQ-PQCHANGEPASSWORD"><span class="term"><code class="function">PQchangePassword</code><a id="id-1.7.3.19.3.4.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCHANGEPASSWORD" class="id_link">#</a></dt><dd><p>
      Modifie un mot de passe <span class="productname">PostgreSQL</span>.
</p><pre class="synopsis">
PGresult *PQchangePassword(PGconn *conn, const char *user, const char *passwd);
</pre><p>
      Cette fonction utilise <code class="function">PQencryptPasswordConn</code> pour
      construire et exécuter la commande <code class="literal">ALTER USER ... PASSWORD
      '...'</code>, changeant de ce fait le mot de passe de l'utilisateur.
      Elle existe pour la même raison que
      <code class="function">PQencryptPasswordConn</code>, mais elle est plus pratique
      car elle construit la commande et l'exécute. Si
      <a class="xref" href="libpq-misc.html#LIBPQ-PQENCRYPTPASSWORDCONN"><code class="function">PQencryptPasswordConn</code></a> a
      <code class="symbol">NULL</code> pour l'algorithme, le chiffrement se fait suivant la
      configuration du paramètre <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a>
      setting.
     </p><p>
      Les arguments <em class="parameter"><code>user</code></em> et <em class="parameter"><code>passwd</code></em>
      correspondent aux noms SQL de l'utilisateur cible et le nouveau mot de
      passe en clair.
     </p><p>
      Renvoie un pointeur vers une structure <code class="structname">PGresult</code>
      représentant le résultat de la commande <code class="literal">ALTER USER</code> ou
      un pointeur nul si la routine a échoué avant d'exécuter la commande.
      La fonction <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTSTATUS"><code class="function">PQresultStatus</code></a> doit être appelée pour
      vérifier la valeur de retour d'une erreur (y compris dans le cas d'un
      pointeur nul, auquel cas il renverra <code class="symbol">PGRES_FATAL_ERROR</code>).
      Utilisez <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> pour obtenir plus
      d'informations sur de telles erreurs.
     </p></dd><dt id="LIBPQ-PQENCRYPTPASSWORD"><span class="term"><code class="function">PQencryptPassword</code><a id="id-1.7.3.19.3.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQENCRYPTPASSWORD" class="id_link">#</a></dt><dd><p>
      Prépare la version chiffrée en md5 du mot de passe
      <span class="productname">PostgreSQL</span>.
      </p><pre class="synopsis">
char *PQencryptPassword(const char *passwd, const char *user);
      </pre><p>
      <a class="xref" href="libpq-misc.html#LIBPQ-PQENCRYPTPASSWORD"><code class="function">PQencryptPassword</code></a> est une version ancienne et
      obsolète de <a class="xref" href="libpq-misc.html#LIBPQ-PQENCRYPTPASSWORDCONN"><code class="function">PQencryptPasswordConn</code></a>. La différence
      est que <a class="xref" href="libpq-misc.html#LIBPQ-PQENCRYPTPASSWORD"><code class="function">PQencryptPassword</code></a> ne nécessite pas d'objet
      de connexion, et que l'algorithme de chiffrement utilisé est toujours
      <code class="literal">md5</code>.
     </p></dd><dt id="LIBPQ-PQMAKEEMPTYPGRESULT"><span class="term"><code class="function">PQmakeEmptyPGresult</code><a id="id-1.7.3.19.3.6.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQMAKEEMPTYPGRESULT" class="id_link">#</a></dt><dd><p>
      Construit un objet <code class="structname">PGresult</code> vide avec le statut
      indiqué.
      </p><pre class="synopsis">
       PGresult *PQmakeEmptyPGresult(PGconn *conn, ExecStatusType status);
      </pre><p>
     </p><p>
      C'est une fonction interne de la <span class="application">libpq</span> pour
      allouer et initialiser un objet <code class="structname">PGresult</code> vide.
      Cette fonction renvoie NULL si la mémoire n'a pas pu être allouée. Elle
      est exportée car certaines applications trouveront utiles de générer
      elles-mêmes des objets de résultat (tout particulièrement ceux avec des
      statuts d'erreur). Si <em class="parameter"><code>conn</code></em> n'est pas <code class="symbol">NULL</code> et que
      <em class="parameter"><code>status</code></em> indique une erreur, le message d'erreur
      courant de la connexion indiquée est copié dans
      <code class="structname">PGresult</code>. De plus, si
      <em class="parameter"><code>conn</code></em> n'est pas NULL, toute procédure d'événement
      enregistrée dans la connexion est copiée dans le
      <code class="structname">PGresult</code>. (Elles n'obtiennent pas d'appels
      <code class="literal">PGEVT_RESULTCREATE</code>, mais jetez un œil à
      <a class="xref" href="libpq-misc.html#LIBPQ-PQFIRERESULTCREATEEVENTS"><code class="function">PQfireResultCreateEvents</code></a>.)
      Notez que <a class="xref" href="libpq-exec.html#LIBPQ-PQCLEAR"><code class="function">PQclear</code></a> devra être appelé sur l'objet,
      comme pour un <code class="structname">PGresult</code> renvoyé par
      <span class="application">libpq</span> lui-même.
     </p></dd><dt id="LIBPQ-PQFIRERESULTCREATEEVENTS"><span class="term"><code class="function">PQfireResultCreateEvents</code><a id="id-1.7.3.19.3.7.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQFIRERESULTCREATEEVENTS" class="id_link">#</a></dt><dd><p>
      Déclenche un événement <code class="literal">PGEVT_RESULTCREATE</code> (voir <a class="xref" href="libpq-events.html" title="32.14. Système d'événements">Section 32.14</a>) pour chaque procédure d'événement enregistrée
      dans l'objet <code class="structname">PGresult</code>. Renvoie autre chose que
      zéro en cas de succès, zéro si une des procédures d'événement échoue.

      </p><pre class="synopsis">
       int PQfireResultCreateEvents(PGconn *conn, PGresult *res);
      </pre><p>
     </p><p>
      L'argument <code class="literal">conn</code> est passé aux procédures d'événement
      mais n'est pas utilisé directement. Il peut être <code class="literal">NULL</code>
      si les procédures de l'événement ne l'utilisent pas.
     </p><p>
      Les procédures d'événements qui ont déjà reçu un événement
      <code class="literal">PGEVT_RESULTCREATE</code> ou
      <code class="literal">PGEVT_RESULTCOPY</code> pour cet objet ne sont pas déclenchées
      de nouveau.
     </p><p>
      La raison principale pour séparer cette fonction de
      <a class="xref" href="libpq-misc.html#LIBPQ-PQMAKEEMPTYPGRESULT"><code class="function">PQmakeEmptyPGresult</code></a> est qu'il est souvent approprié
      de créer un <code class="structname">PGresult</code> et de le remplir avec des
      données avant d'appeler les procédures d'événement.
     </p></dd><dt id="LIBPQ-PQCOPYRESULT"><span class="term"><code class="function">PQcopyResult</code><a id="id-1.7.3.19.3.8.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCOPYRESULT" class="id_link">#</a></dt><dd><p>
      Fait une copie de l'objet <code class="structname">PGresult</code>. La copie
      n'est liée en aucune façon au résultat source et
      <a class="xref" href="libpq-exec.html#LIBPQ-PQCLEAR"><code class="function">PQclear</code></a> doit être appelée quand la copie n'est
      plus nécessaire. Si la fonction échoue, <code class="symbol">NULL</code> est renvoyé.

      </p><pre class="synopsis">
       PGresult *PQcopyResult(const PGresult *src, int flags);
      </pre><p>
     </p><p>
      Cela n'a pas pour but de faire une copie exacte. Le résultat renvoyé a
      toujours le statut <code class="literal">PGRES_TUPLES_OK</code>, et ne copie aucun
      message d'erreur de la source. (Néanmoins, elle copie la chaîne de statut
      de commande.) L'argument <em class="parameter"><code>flags</code></em> détermine ce qui
      est copié. C'est un OR bit à bit de plusieurs drapeaux.
      <code class="literal">PG_COPYRES_ATTRS</code> indique la copie des attributs du
      résultat source (définition des colonnes).
      <code class="literal">PG_COPYRES_TUPLES</code> indique la copie des lignes du
      résultat source. (Cela implique de copier aussi les attributs.)
      <code class="literal">PG_COPYRES_NOTICEHOOKS</code> indique la copie des
      gestionnaires de notification du résultat source.
      <code class="literal">PG_COPYRES_EVENTS</code> indique la copie des événements du
      résultat source. (Mais toute instance de données associée avec la source
      n'est pas copiée.)
      Les procédures événement reçoivent les événements <code class="literal">PGEVT_RESULTCOPY</code>.
     </p></dd><dt id="LIBPQ-PQSETRESULTATTRS"><span class="term"><code class="function">PQsetResultAttrs</code><a id="id-1.7.3.19.3.9.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETRESULTATTRS" class="id_link">#</a></dt><dd><p>
      Initialise les attributs d'un objet <code class="structname">PGresult</code>.
      </p><pre class="synopsis">
       int PQsetResultAttrs(PGresult *res, int numAttributes, PGresAttDesc *attDescs);
      </pre><p>
     </p><p>
      Les <em class="parameter"><code>attDescs</code></em> fournis sont copiés dans le résultat.
      Si le pointeur <em class="parameter"><code>attDescs</code></em> est <code class="symbol">NULL</code> ou si
      <em class="parameter"><code>numAttributes</code></em> est inférieur à 1, la requête est
      ignorée et la fonction réussit. Si <em class="parameter"><code>res</code></em> contient
      déjà les attributs, la fonction échouera. Si la fonction échoue, la valeur
      de retour est zéro. Si la fonction réussit, la valeur de retour est
      différente de zéro.
     </p></dd><dt id="LIBPQ-PQSETVALUE"><span class="term"><code class="function">PQsetvalue</code><a id="id-1.7.3.19.3.10.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETVALUE" class="id_link">#</a></dt><dd><p>
      Initialise la valeur d'un champ d'une ligne d'un objet
      <code class="structname">PGresult</code>.
      </p><pre class="synopsis">
       int PQsetvalue(PGresult *res, int tup_num, int field_num, char *value, int len);
      </pre><p>
     </p><p>
      La fonction fera automatiquement grossir le tableau de lignes internes des
      résultats, si nécessaire. Néanmoins, l'argument
      <em class="parameter"><code>tup_num</code></em> doit être inférieur ou égal à
      <a class="xref" href="libpq-exec.html#LIBPQ-PQNTUPLES"><code class="function">PQntuples</code></a>, ceci signifiant que la fonction peut
      seulement faire grossir le tableau des lignes une ligne à la fois. Mais
      tout champ d'une ligne existante peut être modifié dans n'importe quel
      ordre. Si une valeur à <em class="parameter"><code>field_num</code></em> existe déjà, elle
      sera écrasée. Si <em class="parameter"><code>len</code></em> vaut 1 ou
      si <em class="parameter"><code>value</code></em> est <code class="literal">NULL</code>, la valeur
      du champ sera configurée à la valeur SQL <code class="literal">NULL</code>.
      <em class="parameter"><code>value</code></em> est copié dans le stockage privé du résultat,
      donc n'est plus nécessaire après le retour de la fonction. Si la fonction échoue,
      la valeur de retour est zéro. Dans le cas contraire, elle a une valeur
      différente de zéro.
     </p></dd><dt id="LIBPQ-PQRESULTALLOC"><span class="term"><code class="function">PQresultAlloc</code><a id="id-1.7.3.19.3.11.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQRESULTALLOC" class="id_link">#</a></dt><dd><p>
      Alloue un stockage supplémentaire pour un objet
      <code class="structname">PGresult</code>.
      </p><pre class="synopsis">
       void *PQresultAlloc(PGresult *res, size_t nBytes);
      </pre><p>
     </p><p>
      Toute mémoire allouée avec cette fonction sera libérée quand
      <em class="parameter"><code>res</code></em> sera effacé. Si la fonction échoue, la valeur
      de retour vaut <code class="literal">NULL</code>. Le résultat est garanti d'être
      correctement aligné pour tout type de données, comme pour un
      <code class="function">malloc</code>.
     </p></dd><dt id="LIBPQ-PQRESULTMEMORYSIZE"><span class="term"><code class="function">PQresultMemorySize</code><a id="id-1.7.3.19.3.12.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQRESULTMEMORYSIZE" class="id_link">#</a></dt><dd><p>
      Renvoie le nombre d'octets alloués pour un objet
      <code class="structname">PGresult</code>.
      </p><pre class="synopsis">
size_t PQresultMemorySize(const PGresult *res);
      </pre><p>
     </p><p>
      La valeur est la somme de tous les appels <code class="function">malloc</code>
      associés avec l'objet <code class="structname">PGresult</code>, c'est-à-dire
      toute la mémoire qui peut être libérée par <a class="xref" href="libpq-exec.html#LIBPQ-PQCLEAR"><code class="function">PQclear</code></a>.
      Cette information est utile pour gérer la consommation mémoire.
     </p></dd><dt id="LIBPQ-PQLIBVERSION"><span class="term"><code class="function">PQlibVersion</code><a id="id-1.7.3.19.3.13.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQLIBVERSION" class="id_link">#</a></dt><dd><p>
      Renvoie la version de <span class="productname">libpq</span> en cours
      d'utilisation.
      </p><pre class="synopsis">
      int PQlibVersion(void);
      </pre><p>
     </p><p>
      Le résultat de cette fonction peut être utilisé pour déterminer,
      à l'exécution, si certaines fonctionnalités spécifiques sont
      disponibles dans la version chargée de libpq. Par exemple, cette
      fonction peut être utilisée pour déterminer les options de
      connexions disponibles pour <a class="xref" href="libpq-connect.html#LIBPQ-PQCONNECTDB"><code class="function">PQconnectdb</code></a>.
     </p><p>
      Le résultat est obtenu en multipliant le numéro de version majeure de la
      bibliothèque par 10000 et en ajoutant le numéro de version mineure. Par
      exemple, la version 10.1 renverra 100001, et la version 11.0 renverra
      110000.
     </p><p>
      Avant la version majeure 10, <span class="productname">PostgreSQL</span>
      utilisait des numéros de version en trois parties, pour lesquelles les
      deux premières parties représentaient la version majeure. Pour ces
      versions, <a class="xref" href="libpq-misc.html#LIBPQ-PQLIBVERSION"><code class="function">PQlibVersion</code></a> utilise deux chiffres pour
      chaque partie. Par exemple, la version 9.1.5 renverra 90105, et la
      version 9.2.0 renverra 90200.
     </p><p>
      De ce fait, pour déterminer la compatibilité de certaines
      fonctionnalités, les applications devraient diviser le résultat de
      <a class="xref" href="libpq-misc.html#LIBPQ-PQLIBVERSION"><code class="function">PQlibVersion</code></a> par 100, et non pas par 10000, pour
      déterminer le numéro de version majeure logique. Dans toutes les
      versions, seuls les deux derniers chiffres diffèrent entre des versions
      mineures (versions correctives).
     </p><div class="note"><h3 class="title">Note</h3><p>
       Cette fonction apparaît dans <span class="productname">PostgreSQL</span> 9.1,
       donc elle ne peut pas être
       utilisée pour détecter des fonctionnalités des versions
       précédentes car l'appeler créera une dépendance sur la
       version 9.1 et les versions ultérieures.
      </p></div></dd><dt id="LIBPQ-PQGETCURRENTTIMEUSEC"><span class="term"><code class="function">PQgetCurrentTimeUSec</code><a id="id-1.7.3.19.3.14.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETCURRENTTIMEUSEC" class="id_link">#</a></dt><dd><p>
      Renvoie l'heure actuelle, exprimée sous la forme de microsecondes depuis
      l'époque Unix (autrement dit <code class="type">time_t</code> multiplié par un million).
</p><pre class="synopsis">
pg_usec_time_t PQgetCurrentTimeUSec(void);
</pre><p>
     </p><p>
      C'est surtout utile pour calculer les valeurs de délai à utiliser avec
      <a class="xref" href="libpq-connect.html#LIBPQ-PQSOCKETPOLL"><code class="function">PQsocketPoll</code></a>.
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-control.html" title="32.11. Fonctions de contrôle"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.11. Fonctions de contrôle</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-misc.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-notice-processing.html" title="32.13. Traitement des messages">32.13. Traitement des messages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/libpq-misc.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
