<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.13. Authentification PAM</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-cert.html" title="21.12. Authentification de certificat" /><link rel="next" href="auth-bsd.html" title="21.14. Authentification BSD" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification PAM</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-cert.html" title="21.12. Authentification de certificat">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-bsd.html" title="21.14. Authentification BSD">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.12. Authentification de certificat </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.14. Authentification BSD</td></tr></table></div><div class="sect1" id="AUTH-PAM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.13. Authentification PAM <a href="#AUTH-PAM" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.20.2" class="indexterm"></a><p>
   Ce mécanisme d'authentification fonctionne de façon similaire à
   <code class="literal">password</code> à ceci près qu'il utilise PAM (Pluggable
   Authentication Modules) comme méthode d'authentification. Le nom du
   service PAM par défaut est <code class="literal">postgresql</code>. PAM n'est utilisé
   que pour valider des paires nom utilisateur/mot de passe et en option le
   nom de l'hôte distant connecté ou de l'adresse IP. De ce fait, avant de
   pouvoir utiliser PAM pour l'authentification, l'utilisateur doit
   préalablement exister dans la base de données. Pour plus d'informations sur
   PAM, merci de lire la <a class="ulink" href="https://www.kernel.org/pub/linux/libs/pam/" target="_top">page
    <span class="productname">Linux-PAM</span></a>.
  </p><p>
   Les options suivantes sont supportées pour PAM :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">pamservice</code></span></dt><dd><p>
       Nom de service PAM.
      </p></dd><dt><span class="term"><code class="literal">pam_use_hostname</code></span></dt><dd><p>
       Détermine si l'adresse IP ou le nom d'hôte distant est fourni aux
       modules PAM via l'élément <code class="symbol">PAM_RHOST</code>. Par défaut,
       l'adresse IP est utilisé. Configurez cette option à 1 pour utiliser
       à la place le nom d'hôte résolu. La résolution de nom d'hôte peut
       amener des délais de connexion. (La plupart des configurations PAM
       n'utilise pas cette information, donc il est seulement nécessaire
       de considérer ce paramètre si une configuration PAM a été créée
       spécifiquement pour l'utiliser.)
      </p></dd></dl></div><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    Si PAM est configuré pour lire <code class="filename">/etc/shadow</code>,
    l'authentification échoue car le serveur PostgreSQL est exécuté en
    tant qu'utilisateur standard. Ce n'est toutefois pas un problème
    quand PAM est configuré pour utiliser LDAP ou les autres méthodes
    d'authentification.
   </p></div></div></div></body></html>