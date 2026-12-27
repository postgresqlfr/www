---
title: "21.14. Authentification BSD"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification BSD</span><div class="supported-versions">Supported Versions: <a href="../18/auth-bsd.html">18</a> / <a href="../17/auth-bsd.html">17</a> / <strong>16</strong> / <a href="../15/auth-bsd.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-pam.html" title="21.13. Authentification PAM">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="client-authentication-problems.html" title="21.15. Problèmes d'authentification">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.13. Authentification PAM </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.15. Problèmes d'authentification</td></tr></table></div></div>

## 21\.14\. Authentification BSD { id="AUTH-BSD" }

<div class="pgContent"><a id="id-1.6.8.21.2" class="indexterm"></a><p>
   Cette méthode d'authentification opère de façon similaire à
   <code class="literal">password</code> sauf qu'elle utilise l'authentification BSD
   pour vérifier le mot de passe. L'authentification BSD est seulement
   utilisée pour valider la paire nom d'utilisateur/mot de passe. De ce fait,
   le rôle de l'utilisation doit déjà exister dans la base de données avant
   que l'authentification BSD puisse être utilisée pour l'authentification.
   Cette méthode est actuellement uniquement disponible sur OpenBSD.
  </p><p>
   L'authentification BSD dans <span class="productname">PostgreSQL</span> utilise
   le type de login <code class="literal">auth-postgresql</code> et s'authentifie avec
   la classe de login <code class="literal">postgresql</code> si c'est défini dans
   <code class="filename">login.conf</code>. Par défaut, cette classe de login n'existe
   pas, et <span class="productname">PostgreSQL</span> utilisera la classe de login
   par défaut.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Pour utiliser l'authentification BSD, le compte utilisateur PostgreSQL
    (c'est-à-dire l'utilisateur système qui exécute le serveur) doit d'abord
    être ajouté dans le groupe <code class="literal">auth</code>. Le groupe
    <code class="literal">auth</code> existe par défaut sur les systèmes OpenBSD.
   </p></div></div>
