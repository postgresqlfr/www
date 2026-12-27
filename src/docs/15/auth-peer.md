---
title: "21.9. Authentification Peer"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification Peer</span><div class="supported-versions">Supported Versions: <a href="../18/auth-peer.html">18</a> / <a href="../17/auth-peer.html">17</a> / <a href="../16/auth-peer.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-ident.html" title="21.8. Authentification fondée sur ident">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-ldap.html" title="21.10. Authentification LDAP">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.8. Authentification fondée sur ident </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.10. Authentification LDAP</td></tr></table></div></div>

## 21\.9\. Authentification Peer { id="AUTH-PEER" }

<div class="pgContent"><a id="id-1.6.8.16.2" class="indexterm"></a><p>
   La méthode d'authentification peer utilise les services du système d'exploitation
   afin d'obtenir le nom de l'opérateur ayant lancé la commande client de connexion
   et l'utilise (après une éventuelle mise en correspondance) comme nom d'utilisateur
   de la base de données. Cette méthode n'est supportée que pour les connexions
   locales.
  </p><p>
   Les options de configuration suivantes sont supportées pour
   l'authentification <code class="literal">peer</code> :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Autorise la mise en correspondance entre le nom d'utilisateur
       fourni par le système d'exploitation et
       le nom d'utilisateur pour la base de données. Voir
       <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour plus de détails.
      </p></dd></dl></div><p>
  </p><p>
   L'authentification peer n'est disponible que sur les systèmes
   d'exploitation fournissant la fonction <code class="function">getpeereid()</code>,
   le paramètre <code class="symbol">SO_PEERCRED</code> pour les sockets ou un
   mécanisme similaire. Actuellement, cela inclut <span class="systemitem">Linux</span>, la plupart des variantes
   <span class="systemitem">BSD</span> (et donc <span class="systemitem">macOS</span>), ainsi que <span class="systemitem">Solaris</span>.
  </p></div>
