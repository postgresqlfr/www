<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.3. Méthodes d'authentification</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs" /><link rel="next" href="auth-trust.html" title="21.4. Authentification trust" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Méthodes d'authentification</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-trust.html" title="21.4. Authentification trust">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.2. Correspondances d'utilisateurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.4. Authentification trust</td></tr></table></div><div class="sect1" id="AUTH-METHODS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.3. Méthodes d'authentification <a href="#AUTH-METHODS" class="id_link">#</a></h2></div></div></div><p>
   <span class="productname">PostgreSQL</span> fournit différentes méthodes pour
   l'authentification des utilisateurs :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a class="link" href="auth-trust.html" title="21.4. Authentification trust">Authentification Trust</a>, qui fait
      confiance aux utilisateurs à l'identification connue.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-password.html" title="21.5. Authentification par mot de passe">Authentification Password</a>, qui
      réclame un mot de passe aux utilisateurs.
     </p></li><li class="listitem"><p>
      <a class="link" href="gssapi-auth.html" title="21.6. Authentification GSSAPI">Authentification GSSAPI</a>, qui se base
      sur une bibliothèque de sécurité compatible GSSAPI. C'est typiquement
      utilisé pour accéder à un serveur d'authentification tel que Kerberos ou
      Microsoft Active Directory server.
     </p></li><li class="listitem"><p>
      <a class="link" href="sspi-auth.html" title="21.7. Authentification SSPI">Authentification SSPI</a>, qui utilise un
      protocole spécifique Windows similaire à GSSAPI.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-ident.html" title="21.8. Authentification fondée sur ident">Authentification Ident</a>, qui se base
      sur le service <span class="quote">« <span class="quote">Identification Protocol</span> »</span> (<a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc1413" target="_top">RFC 1413</a>) de
      la machine cliente. (Pour des connexions locales par socket Unix,
      ceci est traité comme une authentification peer.)
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-peer.html" title="21.9. Authentification Peer">Authentification Peer</a>, qui se base
      sur les capacités du système d'exploitation pour identifier le processus
      à l'autre bout d'une connexion locale. Ceci n'est pas supporté pour
      les connexions distantes.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-ldap.html" title="21.10. Authentification LDAP">Authentification LDAP</a>, qui se base sur
      un serveur d'authentification LDAP.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-radius.html" title="21.11. Authentification RADIUS">Authentification RADIUS</a>,
      un serveur d'authentification RADIUS.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-cert.html" title="21.12. Authentification de certificat">Authentification Certificate</a>, qui
      nécessite une connexion SSL et authentifie les utilisateurs en vérifiant
      le certificat SSL qu'ils envoient.
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-pam.html" title="21.13. Authentification PAM">Authentification PAM</a>, qui se base sur
      la bibliothèque PAM (Pluggable Authentication Modules).
     </p></li><li class="listitem"><p>
      <a class="link" href="auth-bsd.html" title="21.14. Authentification BSD">Authentification BSD</a>, qui se base sur
      le système d'authentification BSD (actuellement seulement disponible sur
      OpenBSD).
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
  </p></div></div></body></html>