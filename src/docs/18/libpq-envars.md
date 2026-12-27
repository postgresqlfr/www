---
title: "32.15. Variables d'environnement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Variables d'environnement</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/libpq-envars.html">17</a> / <a href="../16/libpq-envars.html">16</a> / <a href="../15/libpq-envars.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-events.html" title="32.14. Système d'événements">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-pgpass.html" title="32.16. Fichier de mots de passe">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.14. Système d'événements </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.16. Fichier de mots de passe</td></tr></table></div></div>

## 32\.15\. Variables d'environnement { id="LIBPQ-ENVARS" }

<div class="pgContent"><a id="id-1.7.3.22.2" class="indexterm"></a><p>
   Les variables d'environnement suivantes peuvent être utilisées pour
   sélectionner des valeurs par défaut pour les paramètres de connexion,
   valeurs qui seront utilisées par <a class="xref" href="libpq-connect.html#LIBPQ-PQCONNECTDB"><code class="function">PQconnectdb</code></a>, <a class="xref" href="libpq-connect.html#LIBPQ-PQSETDBLOGIN"><code class="function">PQsetdbLogin</code></a> et <a class="xref" href="libpq-connect.html#LIBPQ-PQSETDB"><code class="function">PQsetdb</code></a> si aucune
   valeur n'est directement précisée par le code appelant. Elles sont utiles
   pour éviter de coder en dur les informations de connexion à la base de
   données dans les applications clients, par exemple.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.1.1.1" class="indexterm"></a>
      <code class="envar">PGHOST</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-HOST">host</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.2.1.1" class="indexterm"></a>
      <code class="envar">PGSSLNEGOTIATION</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLNEGOTIATION">sslnegotiation</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.3.1.1" class="indexterm"></a>
      <code class="envar">PGHOSTADDR</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-HOSTADDR">hostaddr</a>.
      Elle peut être initialisée à la place ou en plus de <code class="envar">PGHOST</code>
      pour éviter la charge supplémentaire d'une résolution DNS.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.4.1.1" class="indexterm"></a>
      <code class="envar">PGPORT</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-PORT">port</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.5.1.1" class="indexterm"></a>
      <code class="envar">PGDATABASE</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-DBNAME">dbname</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.6.1.1" class="indexterm"></a>
      <code class="envar">PGUSER</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-USER">user</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.7.1.1" class="indexterm"></a>
      <code class="envar">PGPASSWORD</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-PASSWORD">password</a>. L'utilisation de cette variable
      d'environnement n'est pas recommandée pour des raisons de sécurité, car certains
      systèmes d'exploitation autorisent les utilisateurs autres que root à voir les
      variables d'environnement du processus via <span class="application">ps</span>) ; à la
      place, envisagez l'utilisation d'un fichier de mots de passe (voir la <a class="xref" href="libpq-pgpass.html" title="32.16. Fichier de mots de passe">Section 32.16</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.8.1.1" class="indexterm"></a>
      <code class="envar">PGPASSFILE</code> se comporte de la même façon que le paramètre de
      connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-PASSFILE">passfile</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.9.1.1" class="indexterm"></a>
      <code class="envar">PGREQUIREAUTH</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-REQUIRE-AUTH">require_auth</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.10.1.1" class="indexterm"></a>
      <code class="envar">PGCHANNELBINDING</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-CHANNEL-BINDING">channel_binding</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.11.1.1" class="indexterm"></a>
      <code class="envar">PGSERVICE</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SERVICE">service</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.12.1.1" class="indexterm"></a>
      <code class="envar">PGSERVICEFILE</code> indique le nom du fichier service de
      connexion par utilisateur. Sa valeur par défaut est
      <code class="filename">~/.pg_service.conf</code>, sauf sur Microsoft Windows où
      elle est <code class="filename">%APPDATA%\postgresql\.pg_service.conf</code>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.13.1.1" class="indexterm"></a>
      <code class="envar">PGOPTIONS</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-OPTIONS">options</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.14.1.1" class="indexterm"></a>
      <code class="envar">PGAPPNAME</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-APPLICATION-NAME">application_name</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.15.1.1" class="indexterm"></a>
      <code class="envar">PGSSLMODE</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLMODE">sslmode</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.16.1.1" class="indexterm"></a>
      <code class="envar">PGREQUIRESSL</code> se comporte de la même façon que le paramètre
      de configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-REQUIRESSL">requiressl</a>.
      Cette variable d'environnement est obsolète, remplacée par la variable
      <code class="envar">PGSSLMODE</code>  si les deux variables sont initialisées,
      <code class="envar">PGREQUIRESSL</code> est ignoré.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.17.1.1" class="indexterm"></a>
      <code class="envar">PGSSLCOMPRESSION</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLCOMPRESSION">sslcompression</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.18.1.1" class="indexterm"></a>
      <code class="envar">PGSSLCERT</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLCERT">sslcert</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.19.1.1" class="indexterm"></a>
      <code class="envar">PGSSLKEY</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLKEY">sslkey</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.20.1.1" class="indexterm"></a>
      <code class="envar">PGSSLCERTMODE</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLCERTMODE">sslcertmode</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.21.1.1" class="indexterm"></a>
      <code class="envar">PGSSLROOTCERT</code> se comporte de la même façon que le paramètre
      de configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLROOTCERT">sslrootcert</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.22.1.1" class="indexterm"></a>
      <code class="envar">PGSSLCRL</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLCRL">sslcrl</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.23.1.1" class="indexterm"></a>
      <code class="envar">PGSSLCRLDIR</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLCRLDIR">sslcrldir</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.24.1.1" class="indexterm"></a>
      <code class="envar">PGSSLSNI</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSLSNI">sslsni</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.25.1.1" class="indexterm"></a>
      <code class="envar">PGREQUIREPEER</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-REQUIREPEER">requirepeer</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.26.1.1" class="indexterm"></a>
      <code class="envar">PGSSLMINPROTOCOLVERSION</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSL-MIN-PROTOCOL-VERSION">ssl_min_protocol_version</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.27.1.1" class="indexterm"></a>
      <code class="envar">PGSSLMAXPROTOCOLVERSION</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-SSL-MAX-PROTOCOL-VERSION">ssl_max_protocol_version</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.28.1.1" class="indexterm"></a>
      <code class="envar">PGKRBSRVNAME</code> se comporte de la même façon que le paramètre
      de configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-KRBSRVNAME">krbsrvname</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.29.1.1" class="indexterm"></a>
      <code class="envar">PGGSSENCMODE</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-GSSENCMODE">gssencmode</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.30.1.1" class="indexterm"></a>
      <code class="envar">PGGSSLIB</code> se comporte de la même façon que le paramètre de
      configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-GSSLIB">gsslib</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.31.1.1" class="indexterm"></a>
      <code class="envar">PGGSSDELEGATION</code> se comporte de la même façon que le paramètre
      de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-GSSDELEGATION">gssdelegation</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.32.1.1" class="indexterm"></a>
      <code class="envar">PGCONNECT_TIMEOUT</code> se comporte de la même façon que le
      paramètre de configuration <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-CONNECT-TIMEOUT">connect_timeout</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.33.1.1" class="indexterm"></a>
      <code class="envar">PGCLIENTENCODING</code> se comporte de la même façon que
      le paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-CLIENT-ENCODING">client_encoding</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.34.1.1" class="indexterm"></a>
      <code class="envar">PGTARGETSESSIONATTRS</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-TARGET-SESSION-ATTRS">target_session_attrs</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.35.1.1" class="indexterm"></a>
      <code class="envar">PGLOADBALANCEHOSTS</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-LOAD-BALANCE-HOSTS">load_balance_hosts</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.36.1.1" class="indexterm"></a>
      <code class="envar">PGMINPROTOCOLVERSION</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-MIN-PROTOCOL-VERSION">min_protocol_version</a>.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.3.4.37.1.1" class="indexterm"></a>
      <code class="envar">PGMAXPROTOCOLVERSION</code> se comporte de la même façon que le
      paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-MAX-PROTOCOL-VERSION">max_protocol_version</a>.
     </p></li></ul></div><p>
  </p><p>
   Les variables d'environnement peuvent être utilisées pour
   spécifier le comportement par défaut de chaque session
   <span class="productname">PostgreSQL</span> (voir aussi les commandes
   <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a> et
   <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a>
   pour modifier le comportement par défaut par utilisateur ou par base de données).

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a id="id-1.7.3.22.4.4.1.1.1" class="indexterm"></a>
      <code class="envar">PGDATESTYLE</code>
      initialise le style par défaut de la représentation de la date et de l'heure
      (équivalent à <code class="literal">SET datestyle TO ...</code>).
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.4.4.2.1.1" class="indexterm"></a>
      <code class="envar">PGTZ</code> initialise le fuseau horaire par défaut
      (équivalent à <code class="literal">SET timezone TO ...</code>).
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.4.4.3.1.1" class="indexterm"></a>
      <code class="envar">PGGEQO</code>
      initialise le mode par défaut pour l'optimiseur génétique de requêtes
      (équivalent à <code class="literal">SET geqo TO ...</code>).
     </p></li></ul></div><p>

   Référez-vous à la commande <acronym class="acronym">SQL</acronym>
   <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> pour
   plus d'informations sur des valeurs correctes pour ces variables
   d'environnement.
  </p><p>
   Les variables d'environnement suivantes déterminent le comportement interne
   de <span class="application">libpq</span> ; elles surchargent les valeurs
   par défaut issues de la compilation.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a id="id-1.7.3.22.5.2.1.1.1" class="indexterm"></a>
      <code class="envar">PGSYSCONFDIR</code>
      configure le répertoire contenant le fichier
      <code class="filename">pg_service.conf</code> et, peut-être dans une future version,
      d'autres fichiers de configuration globaux au système.
     </p></li><li class="listitem"><p>
      <a id="id-1.7.3.22.5.2.2.1.1" class="indexterm"></a>
      <code class="envar">PGLOCALEDIR</code>
      configure le répertoire contenant les fichiers <code class="literal">locale</code> pour
      l'internationalisation des messages.
     </p></li></ul></div><p>
  </p></div>
