---
title: "20.3. Méthodes d'authentification"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Méthodes d'authentification</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/auth-methods.html">17</a> / <a href="../16/auth-methods.html">16</a> / <a href="../15/auth-methods.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="auth-username-maps.html" title="20.2. Correspondances d&#x27;utilisateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.2. Correspondances d&#x27;utilisateurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-methods.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-trust.html" title="20.4. Authentification trust">20.4. Authentification trust <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="auth-username-maps.html" title="20.2. Correspondances d&#x27;utilisateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.2. Correspondances d&#x27;utilisateurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-methods.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-trust.html" title="20.4. Authentification trust">20.4. Authentification trust <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/auth-methods.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
