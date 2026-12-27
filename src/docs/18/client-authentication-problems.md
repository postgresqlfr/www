---
title: "20.16. Problèmes d'authentification"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Problèmes d'authentification</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/client-authentication-problems.html">17</a> / <a href="../16/client-authentication-problems.html">16</a> / <a href="../15/client-authentication-problems.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-oauth.html" title="20.15. Autorisation et authentification OAuth">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 20. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.15. Autorisation et authentification OAuth </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 21. Rôles de la base de données</td></tr></table></div></div>

## 20\.16\. Problèmes d'authentification { id="CLIENT-AUTHENTICATION-PROBLEMS" }

<div class="pgContent"><p>
   Les erreurs et problèmes d'authentification se manifestent
   généralement par des messages d'erreurs tels que ceux qui suivent.
  </p><p>
   </p><pre class="programlisting">FATAL:  no pg_hba.conf entry for host "123.123.123.123", user "andym", database "testdb"</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  pas d'entrée pg_hba.conf pour l'hôte "123.123.123.123", utilisateur "andym", base "testdb"</pre><p>
    C'est le message le plus probable lorsque le contact peut être établi avec le
    serveur mais qu'il refuse de communiquer. Comme le suggère le message,
    le serveur a refusé la demande de connexion parce qu'il n'a trouvé aucune
    entrée correspondante dans son fichier de configuration
    <code class="filename">pg_hba.conf</code>.
   </p><p>
</p><pre class="programlisting">FATAL:  password authentication failed for user "andym"</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  l'authentification par mot de passe a échoué pour l'utilisateur "andym"</pre><p>
    Les messages de ce type indiquent que le serveur a été contacté et
    qu'il accepte la communication, mais pas avant que la méthode
    d'authentification indiquée dans le fichier
    <code class="filename">pg_hba.conf</code> n'ait été franchie avec succès.
    Le mot de passe fourni, le logiciel d'identification ou le logiciel
    Kerberos doivent être vérifiés en fonction du type d'authentification
    mentionné dans le message d'erreur.
   </p><p>
</p><pre class="programlisting">FATAL:  user "andym" does not exist</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  l'utilisateur "andym" n'existe pas</pre><p>
    Le nom d'utilisateur indiqué n'a pas été trouvé.
   </p><p>
</p><pre class="programlisting">FATAL:  database "testdb" does not exist</pre><p>
    ou, en français,
</p><pre class="programlisting">FATAL:  la base "testdb" n'existe pas</pre><p>
    La base de données utilisée pour la tentative de connexion n'existe pas.
    Si aucune base n'est précisée, le nom de la base par défaut est le
    nom de l'utilisateur.
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Les traces du serveur contiennent plus d'informations sur une erreur
     d'authentification que ce qui est rapporté au client. En cas de doute
     sur les raisons d'un échec, il peut s'avérer utile de les consulter.
    </p></div></div>
