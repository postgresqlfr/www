---
title: "20.3. Méthodes d'authentification"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Méthodes d'authentification</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/auth-methods.html">17</a> / <a href="../16/auth-methods.html">16</a> / <a href="../15/auth-methods.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-username-maps.html" title="20.2. Correspondances d'utilisateurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 20. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-trust.html" title="20.4. Authentification trust">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.2. Correspondances d'utilisateurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.4. Authentification trust</td></tr></table></div></div>

## 20\.3\. Méthodes d'authentification { id="AUTH-METHODS" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> fournit différentes méthodes pour
   l'authentification des utilisateurs :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a class="link" href="auth-trust.html" title="20.4. Authentification trust">Authentification Trust</a>, qui fait
      confiance aux utilisateurs à l'identification connue.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-password.html" title="20.5. Authentification par mot de passe">Authentification Password</a>, qui
      réclame un mot de passe aux utilisateurs.
     </p></li><li class="listitem"><p>
      <a class="link" href="gssapi-auth.html" title="20.6. Authentification GSSAPI">Authentification GSSAPI</a>, qui se base
      sur une bibliothèque de sécurité compatible GSSAPI. C'est typiquement
      utilisé pour accéder à un serveur d'authentification tel que Kerberos ou
      Microsoft Active Directory server.
     </p></li><li class="listitem"><p>
      <a class="link" href="sspi-auth.html" title="20.7. Authentification SSPI">Authentification SSPI</a>, qui utilise un
      protocole spécifique Windows similaire à GSSAPI.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-ident.html" title="20.8. Authentification fondée sur ident">Authentification Ident</a>, qui se base
      sur le service <span class="quote">« <span class="quote">Identification Protocol</span> »</span> (<a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc1413" target="_top">RFC 1413</a>) de
      la machine cliente. (Pour des connexions locales par socket Unix,
      ceci est traité comme une authentification peer.)
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-peer.html" title="20.9. Authentification Peer">Authentification Peer</a>, qui se base
      sur les capacités du système d'exploitation pour identifier le processus
      à l'autre bout d'une connexion locale. Ceci n'est pas supporté pour
      les connexions distantes.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-ldap.html" title="20.10. Authentification LDAP">Authentification LDAP</a>, qui se base sur
      un serveur d'authentification LDAP.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-radius.html" title="20.11. Authentification RADIUS">Authentification RADIUS</a>,
      un serveur d'authentification RADIUS.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-cert.html" title="20.12. Authentification de certificat">Authentification Certificate</a>, qui
      nécessite une connexion SSL et authentifie les utilisateurs en vérifiant
      le certificat SSL qu'ils envoient.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-pam.html" title="20.13. Authentification PAM">Authentification PAM</a>, qui se base sur
      la bibliothèque PAM (Pluggable Authentication Modules).
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-bsd.html" title="20.14. Authentification BSD">Authentification BSD</a>, qui se base sur
      le système d'authentification BSD (actuellement seulement disponible sur
      OpenBSD).
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-oauth.html" title="20.15. Autorisation et authentification OAuth">OAuth authorization/authentication</a>,
      which relies on an external OAuth 2.0 identity provider.
     </p></li></ul></div><p>
  </p><p>
   L'authentification peer est recommandable généralement pour les connexions
   locales, même si l'authentification trust pourrait être suffisante dans
   certains contextes. L'authentification password est le choix le plus simple
   pour les connexions distantes. Toutes les autres options nécessitent une
   forme d'infrastructure de sécurité externe (habituellement un serveur
   d'authentification ou une autorité de certificat pour créer des certificats
   SSL) ou sont spécifiques à la plateforme.
  </p><p>
   Les sections suivantes décrivent chacune des méthodes d'authentification en
   détail.
  </p></div>
