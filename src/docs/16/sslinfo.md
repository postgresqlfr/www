<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.42. sslinfo -- obtenir des informations SSL du client</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-spi.html" title="F.41. spi -- exemples et fonctionnalités du Server Programming Interface" /><link rel="next" href="tablefunc.html" title="F.43. tablefunc -- fonctions qui renvoient des tables (crosstab et autres)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">sslinfo  --  obtenir des informations SSL du client</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-spi.html" title="F.41. spi  --  exemples et fonctionnalités du Server Programming Interface">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tablefunc.html" title="F.43. tablefunc  --  fonctions qui renvoient des tables (crosstab et autres)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.41. spi  --  exemples et fonctionnalités du Server Programming Interface </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.43. tablefunc  --  fonctions qui renvoient des tables (<code class="function">crosstab</code> et autres)</td></tr></table></div><div class="sect1" id="SSLINFO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.42. sslinfo  --  obtenir des informations SSL du client <a href="#SSLINFO" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="sslinfo.html#SSLINFO-FUNCTIONS">F.42.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="sslinfo.html#SSLINFO-AUTHOR">F.42.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.53.2" class="indexterm"></a><p>
  Le module <code class="filename">sslinfo</code> fournit des informations sur le
  certificat SSL que le client actuel a fourni lors de sa connexion à
  <span class="productname">PostgreSQL</span>. Le module est inutile (la plupart des
  fonctions renvoient NULL) si la connexion actuelle n'utilise pas SSL.
 </p><p>
  Certaines des informations disponibles dans ce module peuvent aussi être
  obtenues en utilisant la vue système interne <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-SSL-VIEW" title="28.2.10. pg_stat_ssl"><code class="structname">pg_stat_ssl</code>
  </a>.
 </p><p>
  Cette extension ne se construira pas du tout sauf si l'installation était
  configurée avec <code class="literal">--with-ssl=openssl</code>.
 </p><div class="sect2" id="SSLINFO-FUNCTIONS"><div class="titlepage"><div><div><h3 class="title">F.42.1. Fonctions <a href="#SSLINFO-FUNCTIONS" class="id_link">#</a></h3></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">ssl_is_used() returns boolean</code>
     <a id="id-1.11.7.53.6.2.1.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie TRUE si la connexion actuelle au serveur utilise SSL.
     </p></dd><dt><span class="term">
     <code class="function">ssl_version() returns text</code>
     <a id="id-1.11.7.53.6.2.2.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie le nom du protocole utilisé pour la connexion SSL (c'est-à-dire
      TLSv1.0, TLSv1.1, TLSv1.2 ou TLSv1.3).
     </p></dd><dt><span class="term">
     <code class="function">ssl_cipher() returns text</code>
     <a id="id-1.11.7.53.6.2.3.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie le nom du chiffrement utilisé pour la connexion SSL
      (par exemple DHE-RSA-AES256-SHA).
     </p></dd><dt><span class="term">
     <code class="function">ssl_client_cert_present() returns boolean</code>
     <a id="id-1.11.7.53.6.2.4.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie TRUE si le client actuel a présenté un certificat client SSL au
      serveur. (Le serveur pourrait être configuré pour réclamer un certificat
      client.)
     </p></dd><dt><span class="term">
     <code class="function">ssl_client_serial() returns numeric</code>
     <a id="id-1.11.7.53.6.2.5.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie un numéro de série du certificat actuel du client. La combinaison
      du numéro de série de certificat et du créateur du certificat
      garantit une identification unique du certificat (mais pas son propriétaire
       --  le propriétaire doit régulièrement changer ses clés et obtenir de
      nouveaux certificats à partir du créateur).
     </p><p>
      Donc, si vous utilisez votre propre CA et autorisez seulement les
      certificats de ce CA par le serveur, le numéro de série est le moyen le
      plus fiable (bien que difficile à retenir) pour identifier un utilisateur.
     </p></dd><dt><span class="term">
     <code class="function">ssl_client_dn() returns text</code>
     <a id="id-1.11.7.53.6.2.6.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie le sujet complet du certificat actuel du client, convertissant
      des données dans l'encodage actuel de la base de données. Nous supposons
      que si vous utilisez des caractères non ASCII dans le nom des
      certificats, votre base de données est capable de représenter ces
      caractères aussi. Si votre base de données utilise l'encodage SQL_ASCII,
      les caractères non ASCII seront représentés par des séquences UTF-8.
     </p><p>
      Le résultat ressemble à ceci : <code class="literal">/CN=Somebody /C=Some
       country/O=Some organization</code>.
     </p></dd><dt><span class="term">
     <code class="function">ssl_issuer_dn() returns text</code>
     <a id="id-1.11.7.53.6.2.7.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie le nom complet du créateur du certificat actuel du client,
      convertissant les données caractères dans l'encodage actuel de la base
      de données. Les conversions d'encodage sont gérées de la même façon que
      pour <code class="function">ssl_client_dn</code>.
     </p><p>
      La combinaison de la valeur en retour de cette fonction avec le numéro de
      série du certificat identifie de façon unique le certificat.
     </p><p>
      Cette fonction est réellement utile si vous avez plus d'un certificat
      d'un CA de confiance dans le fichier d'autorité de certificat de
      votre serveur, ou si ce CA a envoyé quelques certificats intermédiaires
      d'autorité.
     </p></dd><dt><span class="term">
     <code class="function">ssl_client_dn_field(fieldname text) returns text</code>
     <a id="id-1.11.7.53.6.2.8.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Cette fonction renvoie la valeur du champ spécifié dans le sujet du
      certificat, ou NULL si le champ n'est pas présent. Les noms du champ
      sont des constantes de chaîne qui sont converties dans des identifiants
      d'objet ASN1 en utilisant la base de données des objets
      <span class="productname">OpenSSL</span>. Les valeurs suivantes sont
      acceptables :
     </p><pre class="programlisting">
commonName (alias CN)
surname (alias SN)
name
givenName (alias GN)
countryName (alias C)
localityName (alias L)
stateOrProvinceName (alias ST)
organizationName (alias O)
organizationalUnitName (alias OU)
title
description
initials
postalCode
streetAddress
generationQualifier
description
dnQualifier
x500UniqueIdentifier
pseudonym
role
emailAddress
     </pre><p>
      Tous ces champs sont optionnels, sauf
      <code class="structfield">commonName</code>. L'inclusion des champs dépend
      entièrement de la politique de votre CA. Par contre, la signification des
      champs est strictement définie par les standards X.500 et X.509, donc
      vous ne pouvez pas leur donner des significations arbitraires.
     </p></dd><dt><span class="term">
     <code class="function">ssl_issuer_field(fieldname text) returns text</code>
     <a id="id-1.11.7.53.6.2.9.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Identique à <code class="function">ssl_client_dn_field</code>, mais pour le
      créateur du certificat, plutôt que pour le sujet du certificat.
     </p></dd><dt><span class="term">
     <code class="function">ssl_extension_info() returns setof record</code>
     <a id="id-1.11.7.53.6.2.10.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Fournit des informations sur les extensions des certificats clients :
      nom de l'extension, valeur de l'extension, et s'il s'agit d'une extension
      critique.
     </p></dd></dl></div></div><div class="sect2" id="SSLINFO-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.42.2. Auteur <a href="#SSLINFO-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Victor Wagner <code class="email">&lt;<a class="email" href="mailto:vitus@cryptocom.ru">vitus@cryptocom.ru</a>&gt;</code>, Cryptocom LTD
  </p><p>
   Dmitry Voronin <code class="email">&lt;<a class="email" href="mailto:carriingfate92@yandex.ru">carriingfate92@yandex.ru</a>&gt;</code>
  </p><p>
   E-Mail du groupe de développement Cryptocom OpenSSL :
   <code class="email">&lt;<a class="email" href="mailto:openssl@cryptocom.ru">openssl@cryptocom.ru</a>&gt;</code>
  </p></div></div></div></body></html>