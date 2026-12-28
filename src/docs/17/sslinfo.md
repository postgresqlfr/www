---
title: "F.40. sslinfo -- obtenir des informations SSL du client"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">sslinfo  --  obtenir des informations SSL du client</span><div class="supported-versions">Supported Versions: <a href="../18/sslinfo.html">18</a> / <strong>17</strong> / <a href="../16/sslinfo.html">16</a> / <a href="../15/sslinfo.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="contrib-spi.html" title="F.39. spi  --  exemples et fonctionnalités du Server Programming Interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.39. spi  --  exemples et fonctionnalités du Server Programming Interface</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sslinfo.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tablefunc.html" title="F.41. tablefunc  --  fonctions qui renvoient des tables (crosstab et autres)">F.41. tablefunc  --  fonctions qui renvoient des tables (crosstab et autres) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.40\. sslinfo \-\- obtenir des informations SSL du client { id="SSLINFO" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="sslinfo.html#SSLINFO-FUNCTIONS">F.40.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="sslinfo.html#SSLINFO-AUTHOR">F.40.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.51.2" class="indexterm"></a><p>
  Le module <code class="filename">sslinfo</code> fournit des informations sur le
  certificat SSL que le client actuel a fourni lors de sa connexion à
  <span class="productname">PostgreSQL</span>. Le module est inutile (la plupart des
  fonctions renvoient NULL) si la connexion actuelle n'utilise pas SSL.
 </p><p>
  Certaines des informations disponibles dans ce module peuvent aussi être
  obtenues en utilisant la vue système interne <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-SSL-VIEW" title="27.2.10. pg_stat_ssl"><code class="structname">pg_stat_ssl</code>
  </a>.
 </p><p>
  Cette extension ne se construira pas du tout sauf si l'installation était
  configurée avec <code class="literal">--with-ssl=openssl</code>.
 </p></div>

### F\.40\.1\. Fonctions { id="SSLINFO-FUNCTIONS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">ssl_is_used() returns boolean</code>
     <a id="id-1.11.7.51.6.2.1.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie TRUE si la connexion actuelle au serveur utilise SSL.
     </p></dd><dt><span class="term">
     <code class="function">ssl_version() returns text</code>
     <a id="id-1.11.7.51.6.2.2.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie le nom du protocole utilisé pour la connexion SSL (c'est-à-dire
      TLSv1.0, TLSv1.1, TLSv1.2 ou TLSv1.3).
     </p></dd><dt><span class="term">
     <code class="function">ssl_cipher() returns text</code>
     <a id="id-1.11.7.51.6.2.3.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie le nom du chiffrement utilisé pour la connexion SSL
      (par exemple DHE-RSA-AES256-SHA).
     </p></dd><dt><span class="term">
     <code class="function">ssl_client_cert_present() returns boolean</code>
     <a id="id-1.11.7.51.6.2.4.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie TRUE si le client actuel a présenté un certificat client SSL au
      serveur. (Le serveur pourrait être configuré pour réclamer un certificat
      client.)
     </p></dd><dt><span class="term">
     <code class="function">ssl_client_serial() returns numeric</code>
     <a id="id-1.11.7.51.6.2.5.1.2" class="indexterm"></a>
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
     <a id="id-1.11.7.51.6.2.6.1.2" class="indexterm"></a>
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
     <a id="id-1.11.7.51.6.2.7.1.2" class="indexterm"></a>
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
     <a id="id-1.11.7.51.6.2.8.1.2" class="indexterm"></a>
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
     <a id="id-1.11.7.51.6.2.9.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Identique à <code class="function">ssl_client_dn_field</code>, mais pour le
      créateur du certificat, plutôt que pour le sujet du certificat.
     </p></dd><dt><span class="term">
     <code class="function">ssl_extension_info() returns setof record</code>
     <a id="id-1.11.7.51.6.2.10.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Fournit des informations sur les extensions des certificats clients :
      nom de l'extension, valeur de l'extension, et s'il s'agit d'une extension
      critique.
     </p></dd></dl></div></div>

### F\.40\.2\. Auteur { id="SSLINFO-AUTHOR" }

<div class="pgContent"><p>
   Victor Wagner <code class="email">&lt;<a class="email" href="mailto:vitus@cryptocom.ru">vitus@cryptocom.ru</a>&gt;</code>, Cryptocom LTD
  </p><p>
   Dmitry Voronin <code class="email">&lt;<a class="email" href="mailto:carriingfate92@yandex.ru">carriingfate92@yandex.ru</a>&gt;</code>
  </p><p>
   E-Mail du groupe de développement Cryptocom OpenSSL :
   <code class="email">&lt;<a class="email" href="mailto:openssl@cryptocom.ru">openssl@cryptocom.ru</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="contrib-spi.html" title="F.39. spi  --  exemples et fonctionnalités du Server Programming Interface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.39. spi  --  exemples et fonctionnalités du Server Programming Interface</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sslinfo.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tablefunc.html" title="F.41. tablefunc  --  fonctions qui renvoient des tables (crosstab et autres)">F.41. tablefunc  --  fonctions qui renvoient des tables (crosstab et autres) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sslinfo.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/sslinfo.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
