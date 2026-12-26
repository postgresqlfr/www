<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.12. Authentification de certificat</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-radius.html" title="21.11. Authentification RADIUS" /><link rel="next" href="auth-pam.html" title="21.13. Authentification PAM" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification de certificat</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-radius.html" title="21.11. Authentification RADIUS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-pam.html" title="21.13. Authentification PAM">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.11. Authentification RADIUS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.13. Authentification PAM</td></tr></table></div><div class="sect1" id="AUTH-CERT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.12. Authentification de certificat <a href="#AUTH-CERT" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.19.2" class="indexterm"></a><p>
   Cette méthode d'authentification utilise des clients SSL pour procéder
   à l'authentification. Elle n'est par conséquent disponible que pour
   les connexions SSL ;
   voir <a class="xref" href="ssl-tcp.html#SSL-OPENSSL-CONFIG" title="19.9.2. Configuration d'OpenSSL">Section 19.9.2</a> pour les instructions de
   configuration SSL.
   Quand cette méthode est utilisée, le serveur
   exigera que le client fournisse un certificat valide et de confiance. Aucune invite de saisie
   de mot de passe ne sera envoyée au client. L'attribut <code class="literal">cn</code>
   (<acronym class="acronym">Common Name</acronym>) du certificat sera comparé au nom
   d'utilisateur de base de données demandé.
   S'ils correspondent, la connexion sera autorisée. La correspondance des
   noms d'utilisateurs peut être utilisé pour permettre au
   <code class="literal">cn</code> d'être différent du nom d'utilisateur de la base de
   données.
  </p><p>
   Les options de configuration suivantes sont supportées pour
   l'authentification par certificat SSL :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Permet la correspondance entre les noms d'utilisateur système et les
       noms d'utilisateurs de bases de données. Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour les détails.
      </p></dd></dl></div><p>
  </p><p>
   Il est redondant d'utiliser l'option <code class="literal">clientcert</code> avec
   l'authentification <code class="literal">cert</code> parce que l'authentification
   <code class="literal">cert</code> est réellement l'authentification
   <code class="literal">trust</code> avec <code class="literal">clientcert=verify-full</code>.
  </p></div></div></body></html>