---
title: "33.3. Interfaces client"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="largeobjects.html">Large Objects</a></span> » <span class="breadcrumb-node">Interfaces client</span><div class="supported-versions">Supported Versions: <a href="../18/lo-interfaces.html">18</a> / <strong>17</strong> / <a href="../16/lo-interfaces.html">16</a> / <a href="../15/lo-interfaces.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="lo-implementation.html" title="33.2. Fonctionnalités de l&#x27;implantation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 33.2. Fonctionnalités de l&#x27;implantation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="largeobjects.html" title="Chapitre 33. Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/lo-interfaces.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="lo-funcs.html" title="33.4. Fonctions du côté serveur">33.4. Fonctions du côté serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 33\.3\. Interfaces client { id="LO-INTERFACES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="lo-interfaces.html#LO-CREATE">33.3.1. Créer un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-IMPORT">33.3.2. Importer un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-EXPORT">33.3.3. Exporter un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-OPEN">33.3.4. Ouvrir un « Large Object » existant</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-WRITE">33.3.5. Écrire des données dans un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-READ">33.3.6. Lire des données à partir d'un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-SEEK">33.3.7. Recherche dans un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-TELL">33.3.8. Obtenir la position de recherche d'un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-TRUNCATE">33.3.9. Tronquer un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-CLOSE">33.3.10. Fermer un descripteur de « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-UNLINK">33.3.11. Supprimer un objet large</a></span></dt></dl></div><p>
   Cette section décrit les possibilités de la bibliothèque d'interface client
   <span class="application">libpq</span> de <span class="productname">PostgreSQL</span>
   permettant d'accéder aux « Large Objects ». L'interface des « Large
   Objects » de <span class="productname">PostgreSQL</span> est modelée d'après
   l'interface des systèmes de fichiers <acronym class="acronym">Unix</acronym> avec des
   analogies pour les fonctions <code class="function">open</code>,
   <code class="function">read</code>, <code class="function">write</code>,
   <code class="function">lseek</code>, etc.
  </p><p>
   Toutes les manipulations de « Large Objects » utilisant ces fonctions
   <span class="emphasis"><em>doivent</em></span> prendre place dans un bloc de transaction SQL
   car les descripteurs de fichiers des « Large Objects » sont seulement
   valides pour la durée d'une transaction. Les opérations d'écriture, incluant
   <code class="function">lo_open</code> avec le mode <code class="symbol">INV_WRITE</code>, ne
   sont pas autorisées dans une transaction en lecture seule.
  </p><p>
   Si une erreur survient lors de l'exécution de ces fonctions, la fonction
   renverra une valeur autrement impossible, typiquement 0 ou -1. Un message
   décrivant l'erreur est stocké dans l'objet de connexion et peut être
   récupéré avec la fonction <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a>.
  </p><p>
   Les applications clientes qui utilisent ces fonctions doivent inclure le
   fichier d'en-tête <code class="filename">libpq/libpq-fs.h</code> et se lier à la
   bibliothèque <span class="application">libpq</span>.
  </p><p>
   Les applications clientes ne peuvent pas utiliser ces fonctions quand une
   connexion libpq est en mode pipeline.
  </p></div>

### 33\.3\.1\. Créer un « Large Object » { id="LO-CREATE" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.7.2.1" class="indexterm"></a>
    La fonction </p><pre class="synopsis">Oid lo_create(PGconn *conn, Oid lobjId); </pre><p>
    crée un nouveau « Large Object ».  L'OID affecté peut être indiqué
    par le paramètre <em class="replaceable"><code>lobjId</code></em> ;
    dans ce cas, un échec survient si l'OID est déjà utilisé par un autre Large
    Object. Si <em class="replaceable"><code>lobjId</code></em> vaut
    <code class="symbol">InvalidOid</code> (zéro), alors <code class="function">lo_create</code>
    affecte un OID inutilisé.  La valeur de retour est l'OID assigné au nouveau
    « Large Object » ou <code class="symbol">InvalidOid</code> (zéro) en cas
    d'erreur.
   </p><p>
    Un exemple :
    </p><pre class="programlisting">inv_oid = lo_create(conn, oid_désiré);
    </pre><p>
   </p><p>
    <a id="id-1.7.4.8.7.4.1" class="indexterm"></a>
    L'ancienne fonction </p><pre class="synopsis">Oid lo_creat(PGconn *conn, int
    mode);</pre><p> crée aussi un nouveau « Large Object », toujours
    affecté à un OID inutilisé. La valeur de retour est l'OID qui a été affecté
    au nouveau « Large Object » ou <code class="symbol">InvalidOid</code>(zéro)
    en cas d'échec.
   </p><p>
    Dans les versions 8.1 et ultérieures de
    <span class="productname">PostgreSQL</span>, le <em class="replaceable"><code>mode</code></em> est ignoré, pour que
    <code class="function">lo_creat</code> soit exactement équivalent à
    <code class="function">lo_create</code> avec un deuxième argument à zéro.  Néanmoins,
    il y a peu de raisons d'utiliser <code class="function">lo_creat</code> sauf si vous
    avez besoin d'utiliser des serveurs antérieurs à la version 8.1.  Pour
    travailler avec des serveurs si vieux, vous devez utiliser
    <code class="function">lo_creat</code>, et non pas <code class="function">lo_create</code>, et
    vous devez configurer <em class="replaceable"><code>mode</code></em> à
    une valeur parmi <code class="symbol">INV_READ</code>, <code class="symbol">INV_WRITE</code> et
    <code class="symbol">INV_READ</code> <code class="literal">|</code> <code class="symbol">INV_WRITE</code>.
    (Ces constantes symboliques sont définies dans le fichier d'en-tête
    <code class="filename">libpq/libpq-fs.h</code>.)
   </p><p>
    Un exemple :
    </p><pre class="programlisting">inv_oid = lo_creat(conn, INV_READ|INV_WRITE);</pre><p>
   </p></div>

### 33\.3\.2\. Importer un « Large Object » { id="LO-IMPORT" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.8.2.1" class="indexterm"></a>
    Pour importer un fichier du système d'exploitation en tant que « Large
    Object », appelez
    </p><pre class="synopsis">Oid lo_import(PGconn *conn, const char *filename);
    </pre><p>
    <em class="replaceable"><code>filename</code></em> spécifie le nom du
    fichier à importer comme « Large Object ». Le code de retour
    est l'OID assigné au nouveau « Large Object » ou
    <code class="symbol">InvalidOid</code> (zéro) en cas d'échec. Notez que le fichier
    est lu par la bibliothèque d'interface du client, pas par le serveur.
    Donc il doit exister dans le système de fichier du client et être lisible
    par l'application du client.
   </p><p>
    <a id="id-1.7.4.8.8.3.1" class="indexterm"></a>
    La fonction
    </p><pre class="synopsis">Oid lo_import_with_oid(PGconn *conn, const char *filename, Oid lobjId);
    </pre><p>
    importe aussi un nouveau « Large Object ». L'OID à affecter peut
    être indiqué par <em class="replaceable"><code>lobjId</code></em> ;
    dans ce cas, un échec survient si l'OID est déjà utilisé pour un autre
    « Large Object ». Si <em class="replaceable"><code>lobjId</code></em>
    vaut <code class="symbol">InvalidOid</code> (zéro) alors
    <code class="function">lo_import_with_oid</code> affecte un OID inutilisé (et donc
    obtient ainsi le même comportement que <code class="function">lo_import</code>).
    La valeur de retour est l'OID qui a été affecté au nouveau « Large
    Object » ou <code class="symbol">InvalidOid</code> (zéro) en cas d'échec.
   </p><p>
    <code class="function">lo_import_with_oid</code> est apparu avec
    <span class="productname">PostgreSQL</span> 8.4, et utilise en interne
    <code class="function">lo_create</code> qui était une nouveauté de la version
    8.1 ; si cette fonction est exécutée sur un serveur en 8.0, voire
    une version précédente, elle échouera et renverra
    <code class="symbol">InvalidOid</code>.
   </p></div>

### 33\.3\.3\. Exporter un « Large Object » { id="LO-EXPORT" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.9.2.1" class="indexterm"></a>
    Pour exporter un « Large Object » en tant que fichier du système
    d'exploitation, appelez
    </p><pre class="synopsis">int lo_export(PGconn *conn, Oid lobjId, const char *filename);
    </pre><p>

    L'argument <em class="parameter"><code>lobjId</code></em> spécifie l'OID du « Large
    Object » à exporter et l'argument <em class="parameter"><code>filename</code></em>
    spécifie le nom du fichier. Notez que le fichier est écrit par la
    bibliothèque d'interface du client, pas par le serveur. Renvoie 1 en cas
    de succès, -1 en cas d'échec.
   </p></div>

### 33\.3\.4\. Ouvrir un « Large Object » existant { id="LO-OPEN" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.10.2.1" class="indexterm"></a>
    Pour ouvrir un « Large Object » existant pour lire ou écrire,
    appelez
    </p><pre class="synopsis">int lo_open(PGconn *conn, Oid lobjId, int mode);
    </pre><p>
    L'argument <em class="parameter"><code>lobjId</code></em> spécifie l'OID du « Large
    Object » à ouvrir. Les bits <em class="parameter"><code>mode</code></em> contrôlent
    si le « Large Object » est ouvert en lecture
    (<code class="symbol">INV_READ</code>), en écriture(<code class="symbol">INV_WRITE</code>) ou
    les deux (ces constantes symboliques sont définies dans le fichier
    d'en-tête <code class="filename">libpq/libpq-fs.h</code>).
    <code class="function">lo_open</code> renvoie un descripteur
    (positif) de « Large Object » pour une utilisation future avec
    <code class="function">lo_read</code>, <code class="function">lo_write</code>,
    <code class="function">lo_lseek</code>, <code class="function">lo_lseek64</code>,
    <code class="function">lo_tell</code>, <code class="function">lo_tell64</code>,
    <code class="function">lo_truncate</code>, <code class="function">lo_truncate64</code> et
    <code class="function">lo_close</code>. Le descripteur est uniquement valide pour
    la durée de la transaction en cours. En cas d'échec, -1 est renvoyé.
   </p><p>
    Actuellement, le serveur ne fait pas de distinction entre les modes
    <code class="symbol">INV_WRITE</code> et <code class="symbol">INV_READ</code>
    <code class="literal">|</code> <code class="symbol">INV_WRITE</code> : vous êtes autorisé
    à lire à partir du descripteur dans les deux cas. Néanmoins, il existe
    une différence significative entre ces modes et <code class="symbol">INV_READ</code>
    seul : avec <code class="symbol">INV_READ</code>, vous ne pouvez pas écrire sur
    le descripteur et la donnée lue à partir de ce dernier, reflètera le
    contenu du « Large Object » au moment où
    <code class="function">lo_open</code> a été exécuté dans la transaction active,
    quelles que soient les possibles écritures par cette transaction ou par
    d'autres. Lire à partir d'un descripteur ouvert avec
    <code class="symbol">INV_WRITE</code> renvoie des données reflétant toutes les
    écritures des autres transactions validées ainsi que les écritures de la
    transaction en cours. Ceci est similaire à la différence de comportement
    entre les modes de transaction <code class="literal">REPEATABLE READ</code> et
    <code class="literal">READ COMMITTED</code> pour les requêtes SQL
    <code class="command">SELECT</code>.
   </p><p>
    <code class="function">lo_open</code> échouera si le droit
    <code class="literal">SELECT</code> n'est pas disponible pour le « Large
    Object » ou si <code class="symbol">INV_WRITE</code> est indiqué et que le
    droit <code class="literal">UPDATE</code> n'est pas disponible.
    (Avant <span class="productname">PostgreSQL</span> 11, ces vérifications de
    droit étaient réalisée pour la première vraie lecture ou écriture
    utilisant ce descripteur.) Ces vérifications de droit peuvent être
    désactivées avec le paramètre <a class="xref" href="runtime-config-compatible.html#GUC-LO-COMPAT-PRIVILEGES">lo_compat_privileges</a>.
   </p><p>
    Un exemple :
    </p><pre class="programlisting">inv_fd = lo_open(conn, inv_oid, INV_READ|INV_WRITE);
    </pre><p>
   </p></div>

### 33\.3\.5\. Écrire des données dans un « Large Object » { id="LO-WRITE" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.11.2.1" class="indexterm"></a>
    La fonction
    </p><pre class="synopsis">int lo_write(PGconn *conn, int fd, const char *buf, size_t len);
    </pre><p>
    écrit <em class="parameter"><code>len</code></em> octets à partir de
    <em class="parameter"><code>buf</code></em> (qui doit avoir <em class="parameter"><code>len</code></em>
    comme taille) dans le descripteur <em class="parameter"><code>fd</code></em>
    du « Large Object ». L'argument <em class="parameter"><code>fd</code></em> doit
    provenir d'un appel précédent à la fonction <code class="function">lo_open</code>.
    Le nombre d'octets réellement écrits est renvoyé (dans l'implémentation
    actuelle, c'est toujours égal à <em class="parameter"><code>len</code></em> sauf en cas
    d'erreur). Dans le cas d'une erreur, la valeur de retour est -1.
   </p><p>
    Bien que le paramètre <em class="parameter"><code>len</code></em> est déclaré
    <code class="type">size_t</code>, cette fonction rejettera les valeurs plus grandes
    que <code class="literal">INT_MAX</code>. En pratique, il est préférable de
    transférer les données en plusieurs parties d'au plus quelques
    méga-octets.
   </p></div>

### 33\.3\.6\. Lire des données à partir d'un « Large Object » { id="LO-READ" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.12.2.1" class="indexterm"></a>
    La fonction
    </p><pre class="synopsis">int lo_read(PGconn *conn, int fd, char *buf, size_t len);
    </pre><p>
    lit jusqu'à <em class="parameter"><code>len</code></em> octets à partir du descripteur de
    fichier <em class="parameter"><code>fd</code></em> dans <em class="parameter"><code>buf</code></em>
    (qui doit avoir pour taille <em class="parameter"><code>len</code></em>). L'argument
    <em class="parameter"><code>fd</code></em> doit avoir été fourni par un appel précédent à
    la fonction <code class="function">lo_open</code>. Le nombre d'octets réellement
    lus est renvoyé. Cela sera plus petit que <em class="parameter"><code>len</code></em> si
    la fin du « Large Object » est atteint avant. Dans le cas d'une
    erreur, la valeur de retour est -1.
   </p><p>
    Bien que le paramètre <em class="parameter"><code>len</code></em> est déclaré
    <code class="type">size_t</code>, cette fonction rejettera les valeurs plus grandes
    que <code class="literal">INT_MAX</code>. En pratique, il est préférable de
    transférer les données en plusieurs parties d'au plus quelques
    méga-octets.
   </p></div>

### 33\.3\.7\. Recherche dans un « Large Object » { id="LO-SEEK" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.13.2.1" class="indexterm"></a>
    Pour modifier l'emplacement courant de lecture ou écriture associé au
    descripteur d'un « Large Object », on utilise
    </p><pre class="synopsis">int lo_lseek(PGconn *conn, int fd, int offset, int whence);
    </pre><p>
    Cette fonction déplace le pointeur d'emplacement courant pour le
    descripteur du « Large Object » identifié par
    <em class="parameter"><code>fd</code></em> au nouvel emplacement spécifié avec le décalage
    (<em class="parameter"><code>offset</code></em>). Les valeurs valides pour
    <em class="parameter"><code>whence</code></em> sont <code class="symbol">SEEK_SET</code>
    (rechercher depuis le début de l'objet), <code class="symbol">SEEK_CUR</code>
    (rechercher depuis la position courante) et <code class="symbol">SEEK_END</code>
    (rechercher depuis la fin de l'objet). Le code de retour est le nouvel
    emplacement du pointeur ou -1 en cas d'erreur.
   </p><p>
    <a id="id-1.7.4.8.13.3.1" class="indexterm"></a>
    Lors de la gestion de « Large Objects » qui pourraient dépasser
    2 Go, utilisez à la place
    </p><pre class="synopsis">pg_int64 lo_lseek64(PGconn *conn, int fd, pg_int64 offset, int whence);
    </pre><p>
    Cette fonction a le même comportement que <code class="function">lo_lseek</code>
    mais elle peut accepter un <em class="parameter"><code>offset</code></em> supérieure à 2
    Go et/ou rendre un résultat supérieur à 2 Go. Notez que
    <code class="function">lo_lseek</code> échouera si le nouveau pointeur
    d'emplacement est supérieur à 2 Go.
   </p><p>
    <code class="function">lo_lseek64</code> apparaît avec
    <span class="productname">PostgreSQL</span> 9.3. Si cette fonction est exécutée
    sur un serveur de version antérieure, elle échouera et renverra -1.
   </p></div>

### 33\.3\.8\. Obtenir la position de recherche d'un « Large Object » { id="LO-TELL" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.14.2.1" class="indexterm"></a>
    Pour obtenir la position actuelle de lecture ou écriture d'un descripteur
    de « Large Object », appelez
    </p><pre class="synopsis">int lo_tell(PGconn *conn, int fd);
    </pre><p>
    S'il n'y a pas d'erreur, la valeur renvoyée est -1.
   </p><p>

    <a id="id-1.7.4.8.14.3.1" class="indexterm"></a>
    Lors de la gestion de « Large Objects » qui pourraient dépasser
    2 Go, utilisez à la place
    </p><pre class="synopsis">pg_int64 lo_tell64(PGconn *conn, int fd);
    </pre><p>
    Cette fonction a le même comportement que <code class="function">lo_tell</code>
    mais elle peut gérer des objets de plus de 2 Go. Notez que
    <code class="function">lo_tell</code> échouera si l'emplacement de lecture/écrire
    va au-delà des 2 Go.
   </p><p>
    <code class="function">lo_tell64</code> est disponible depuis la version 9.3 de
    <span class="productname">PostgreSQL</span>. Si cette fonction est utilisée sur
    une ancienne version, elle échouera et renverra -1.
   </p></div>

### 33\.3\.9\. Tronquer un « Large Object » { id="LO-TRUNCATE" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.15.2.1" class="indexterm"></a>
    Pour tronquer un « Large Object » avec une longueur donnée, on
    utilise
    </p><pre class="synopsis">int lo_truncate(PGconn *conn, int fd, size_t len);
    </pre><p>
    Cette fonction tronque le « Large Object » décrit par
    <em class="parameter"><code>fd</code></em> avec la longueur <em class="parameter"><code>len</code></em>.
    L'argument <em class="parameter"><code>fd</code></em> doit avoir été renvoyé par un appel
    précédent à <code class="function">lo_open</code>. Si la valeur du paramètre
    <em class="parameter"><code>len</code></em> est plus grande que la longueur actuelle du
    « Large Object », ce dernier est étendu à la longueur spécifiée
    avec des octets nuls ('\0'). En cas de succès,
    <code class="function">lo_truncate</code> renvoie 0. En cas d'erreur, il
    renvoie -1.
   </p><p>
    L'emplacement de lecture/écriture associé avec le descripteur
    <em class="parameter"><code>fd</code></em> n'est pas modifié.
   </p><p>
    Bien que le paramètre <em class="parameter"><code>len</code></em> est déclaré
    <code class="type">size_t</code>, <code class="function">lo_truncate</code> rejettera toute
    longueur supérieure à <code class="literal">INT_MAX</code>.
   </p><p>
    <a id="id-1.7.4.8.15.5.1" class="indexterm"></a>
    Lors de la gestion de « Large Objects » qui pourraient dépasser
    2 Go, utilisez à la place
    </p><pre class="synopsis">
int lo_truncate64(PGconn *conn, int fd, pg_int64 len);
    </pre><p>
    Cette fonction a le même comportement que <code class="function">lo_truncate</code>
    mais elle peut accepter une valeur supérieure à 2 Go pour le paramètre
    <em class="parameter"><code>len</code></em>.
   </p><p>
    <code class="function">lo_truncate</code> est une nouveauté de
    <span class="productname">PostgreSQL</span> 8.3 ; si cette fonction est
    également exécuté sur un version plus ancienne du serveur, elle échouera
    et retournera -1.
   </p><p>
    <code class="function">lo_truncate64</code> est disponible depuis la version 9.3 de
    <span class="productname">PostgreSQL</span>. Si cette fonction est utilisée sur
    une ancienne version, elle échouera et renverra -1.
   </p></div>

### 33\.3\.10\. Fermer un descripteur de « Large Object » { id="LO-CLOSE" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.16.2.1" class="indexterm"></a>
    Un descripteur de « Large Object » peut être fermé en appelant
    </p><pre class="synopsis">int lo_close(PGconn *conn, int fd);
    </pre><p>
    où <em class="parameter"><code>fd</code></em> est un descripteur de « Large
    Object » renvoyé par <code class="function">lo_open</code>. En cas de succès,
    <code class="function">lo_close</code> renvoie zéro. -1 en cas d'échec.
   </p><p>
    Tous les descripteurs de « Large Objects » restant ouverts à la
    fin d'une transaction seront automatiquement fermés.
   </p></div>

### 33\.3\.11\. Supprimer un objet large { id="LO-UNLINK" }

<div class="pgContent"><p>
    <a id="id-1.7.4.8.17.2.1" class="indexterm"></a>
    Pour supprimer un « Large Object » de la base de données, on
    utilise
    </p><pre class="synopsis">int lo_unlink(PGconn *conn, Oid lobjId);
    </pre><p>
    L'argument <em class="parameter"><code>lobjId</code></em> spécifie l'OID du « Large
    Object » à supprimer. En cas d'erreur, le code de retour est -1.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="lo-implementation.html" title="33.2. Fonctionnalités de l&#x27;implantation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 33.2. Fonctionnalités de l&#x27;implantation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="largeobjects.html" title="Chapitre 33. Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/lo-interfaces.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="lo-funcs.html" title="33.4. Fonctions du côté serveur">33.4. Fonctions du côté serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/lo-interfaces.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/lobj.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
