<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.7. Authentification SSPI</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="gssapi-auth.html" title="21.6. Authentification GSSAPI" /><link rel="next" href="auth-ident.html" title="21.8. Authentification fondée sur ident" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification SSPI</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gssapi-auth.html" title="21.6. Authentification GSSAPI">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-ident.html" title="21.8. Authentification fondée sur ident">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.6. Authentification GSSAPI </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.8. Authentification fondée sur ident</td></tr></table></div><div class="sect1" id="SSPI-AUTH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.7. Authentification SSPI <a href="#SSPI-AUTH" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.14.2" class="indexterm"></a><p>
   <span class="productname">SSPI</span> est une technologie
   <span class="productname">Windows</span> pour l'authentification sécurisée avec
   <span class="foreignphrase"><em class="foreignphrase">single sign-on</em></span>.
   <span class="productname">PostgreSQL</span> utilise SSPI dans un mode de
   négociation (<code class="literal">negotiate</code>) qui utilise
   <span class="productname">Kerberos</span> si possible et
   <span class="productname">NTLM</span> sinon. L'authentification
   <span class="productname">SSPI</span> et <span class="productname">GSSAPI</span>
   interopèrent comme clients et serveurs, par exemple un client
   <span class="productname">SSPI</span> peut s'authentifier avec un serveur
   <span class="productname">GSSAPI</span>. Il est recommandé d'utiliser
   <span class="productname">SSPI</span> sur les clients et serveurs Windows
   et <span class="productname">GSSAPI</span> sur les autres plateformes.
  </p><p>
   Lorsque <span class="productname">Kerberos</span> est utilisé,
   <span class="productname">SSPI</span> fonctionne de la même façon que
   <span class="productname">GSSAPI</span>.
   Voir <a class="xref" href="gssapi-auth.html" title="21.6. Authentification GSSAPI">Section 21.6</a> pour les détails.
  </p><p>
   Les options de configuration suivantes sont supportées pour
   <span class="productname">SSPI</span> :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">include_realm</code></span></dt><dd><p>
       Si configuré à 0, le nom du royaume provenant du principal de
       l'utilisateur authentifié est supprimé avant d'être passé à la
       correspondance du nom d'utilisateur (<a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a>). Ceci n'est pas conseillé mais reste
       disponible principalement pour des raisons de compatibilité ascendante
       car ce n'est pas sûr dans des environnements avec plusieurs royaumes
       sauf si <code class="literal">krb_realm</code> est aussi utilisé. Il est
       recommandé aux utilisateurs de laisser include_realm configuré à sa
       valeur par défaut (1) et de fournir une correspondance explicite dans
       <code class="filename">pg_ident.conf</code>.
      </p></dd><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Permet la mise en correspondance entre les noms système et base de
       données. Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour plus de détails.
       Pour un principal GSSAPI/Kerberos, tel que
       <code class="literal">username@EXAMPLE.COM</code> (ou, moins communément,
       <code class="literal">username/hostbased@EXAMPLE.COM</code>), le nom d'utilisateur
       utilisé pour la correspondance est
       <code class="literal">username@EXAMPLE.COM</code> (ou
       <code class="literal">username/hostbased@EXAMPLE.COM</code>, respectivement),
       sauf si <code class="literal">include_realm</code> a été configuré à 0, auquel
       cas <code class="literal">username</code> (ou
       <code class="literal">username/hostbased</code>) est ce qui est vu comme le nom
       d'utilisateur du système lors de la recherche de correspondance.
      </p></dd><dt><span class="term"><code class="literal">krb_realm</code></span></dt><dd><p>
       Configure le domaine pour la correspondance du principal de l'utilisateur.
       Si ce paramètre est configuré, seuls les utilisateurs de ce domaine
       seront acceptés. S'il n'est pas configuré, les utilisateurs de tout
       domaine peuvent se connecter, à condition que la correspondance du nom
       de l'utilisateur est faite.
      </p></dd></dl></div><p>
  </p></div></div></body></html>