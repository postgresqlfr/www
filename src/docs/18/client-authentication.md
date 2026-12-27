---
title: "Chapitre 20. Authentification du client"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Authentification du client</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/client-authentication.html">17</a> / <a href="../16/client-authentication.html">16</a> / <a href="../15/client-authentication.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-short.html" title="19.18. Options courtes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-pg-hba-conf.html" title="20.1. Le fichier pg_hba.conf">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.18. Options courtes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.1. Le fichier <code class="filename">pg_hba.conf</code></td></tr></table></div></div>

## Chapitre 20\. Authentification du client { id="CLIENT-AUTHENTICATION" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="auth-pg-hba-conf.html">20.1. Le fichier <code class="filename">pg_hba.conf</code></a></span></dt><dt><span class="sect1"><a href="auth-username-maps.html">20.2. Correspondances d'utilisateurs</a></span></dt><dt><span class="sect1"><a href="auth-methods.html">20.3. Méthodes d'authentification</a></span></dt><dt><span class="sect1"><a href="auth-trust.html">20.4. Authentification trust</a></span></dt><dt><span class="sect1"><a href="auth-password.html">20.5. Authentification par mot de passe</a></span></dt><dt><span class="sect1"><a href="gssapi-auth.html">20.6. Authentification GSSAPI</a></span></dt><dt><span class="sect1"><a href="sspi-auth.html">20.7. Authentification SSPI</a></span></dt><dt><span class="sect1"><a href="auth-ident.html">20.8. Authentification fondée sur ident</a></span></dt><dt><span class="sect1"><a href="auth-peer.html">20.9. Authentification Peer</a></span></dt><dt><span class="sect1"><a href="auth-ldap.html">20.10. Authentification LDAP</a></span></dt><dt><span class="sect1"><a href="auth-radius.html">20.11. Authentification RADIUS</a></span></dt><dt><span class="sect1"><a href="auth-cert.html">20.12. Authentification de certificat</a></span></dt><dt><span class="sect1"><a href="auth-pam.html">20.13. Authentification PAM</a></span></dt><dt><span class="sect1"><a href="auth-bsd.html">20.14. Authentification BSD</a></span></dt><dt><span class="sect1"><a href="auth-oauth.html">20.15. Autorisation et authentification OAuth</a></span></dt><dt><span class="sect1"><a href="client-authentication-problems.html">20.16. Problèmes d'authentification</a></span></dt></dl></div><a id="id-1.6.7.2" class="indexterm"></a><p>Quand une application client se connecte au serveur de bases de données,
  elle indique le nom de l'utilisateur de base de données
  à utiliser pour la connexion, de la même façon qu'on se connecte à un ordinateur
  Unix sous un nom d'utilisateur particulier. Au sein de l'environnement SQL, le
  nom d'utilisateur de la base de données active détermine les droits
  régissant l'accès aux objets de la base de données  --  voir le
  <a class="xref" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Chapitre 21</a> pour plus d'informations. Ainsi, il est essentiel de
  limiter le nombre de bases de données auxquelles les utilisateurs peuvent se
  connecter.</p><div class="note"><h3 class="title">Note</h3><p>
   Comme expliqué dans le <a class="xref" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Chapitre 21</a>,
   <span class="productname">PostgreSQL</span> gère les droits par l'intermédiaire
   des <span class="quote">« <span class="quote">rôles</span> »</span>. Dans ce chapitre, le terme
   <em class="firstterm">utilisateur de bases de données</em> est utilisé pour
   signifier <span class="quote">« <span class="quote">rôle disposant du droit <code class="literal">LOGIN</code></span> »</span>.
  </p></div><p>L'<em class="firstterm">authentification</em> est le processus par lequel le
  serveur de bases de données établit l'identité du client et, par extension,
  détermine si l'application client (ou l'utilisateur qui l'utilise) est
  autorisée à se connecter avec le nom d'utilisateur de bases de données
  indiqué.</p><p><span class="productname">PostgreSQL</span> offre une quantité de méthodes
  d'authentification différentes. La méthode utilisée pour authentifier une connexion
  client particulière peut être sélectionnée d'après l'adresse (du client), la base de
  données et l'utilisateur.</p><p>Les noms d'utilisateur de bases de données sont
  séparés de façon logique des noms d'utilisateur du système d'exploitation sur
  lequel tourne le serveur. Si tous les utilisateurs d'un serveur donné ont
  aussi des comptes sur la machine serveur, il peut être pertinent d'attribuer
  aux utilisateurs de bases de données des noms qui correspondent à ceux
  des utilisateurs du système d'exploitation. Cependant, un serveur qui
  accepte des connexions
  distantes peut avoir des utilisateurs de bases de données dépourvus de
  compte correspondant sur le système d'exploitation. Dans ce cas, aucune
  correspondance entre les noms n'est nécessaire.</p></div>
