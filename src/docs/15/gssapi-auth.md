---
title: "21.6. Authentification GSSAPI"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification GSSAPI</span><div class="supported-versions">Supported Versions: <a href="../18/gssapi-auth.html">18</a> / <a href="../17/gssapi-auth.html">17</a> / <a href="../16/gssapi-auth.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="auth-password.html" title="21.5. Authentification par mot de passe"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.5. Authentification par mot de passe</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/gssapi-auth.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sspi-auth.html" title="21.7. Authentification SSPI">21.7. Authentification SSPI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.6\. Authentification GSSAPI { id="GSSAPI-AUTH" }

<div class="pgContent"><a id="id-1.6.8.13.2" class="indexterm"></a><p>
   <span class="productname">GSSAPI</span> est un protocole du standard de
   l'industrie pour l'authentification sécurisée définie dans
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc2743" target="_top">RFC 2743</a>.
   <span class="productname">PostgreSQL</span>
   supporte <span class="productname">GSSAPI</span> pour l'authentification,
   le chiffrement des communications, ou les deux.
   <span class="productname">GSSAPI</span> fournit une authentification automatique
   (single sign-on) pour les systèmes qui le supportent.  L'authentification
   elle-même est sécurisée. Si le chiffrement  <span class="productname">GSSAPI</span>
   ou le chiffrement <acronym class="acronym">SSL</acronym>
   est utilisé, les données envoyées au travers de la connexion à la base de
   données seront chiffrées, sinon elles ne le seront pas.
  </p><p>
   Le support de GSSAPI doit être activé quand
   <span class="productname">PostgreSQL</span> est compilé ; voir
   <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a> pour plus d'informations.
  </p><p>
   Quand <span class="productname">GSSAPI</span> passe par
   <span class="productname">Kerberos</span>, il utilise un principal service
   standard au format
   <code class="literal"><em class="replaceable"><code>nom_service</code></em>/<em class="replaceable"><code>nom_hôte</code></em>@<em class="replaceable"><code>domaine</code></em></code>.
   Le nom utilisé pour le principal sur une installation particulière n'est
   pas encodé dans le serveur <span class="productname">PostgreSQL</span> ; il
   est en fait indiqué dans le fichier <em class="firstterm">keytab</em> que le
   serveur lit pour déterminer son identité. Si plusieurs principaux sont
   listés dans le fichier keytab, le serveur acceptera n'importe lequel parmi
   eux. Le nom de royaume du serveur est le royaume préféré indiqué dans le
   fichier de configuration Kerberos accessible au serveur.
  </p><p>
   Lors de la connexion, le client doit connaître le nom du principal du
   serveur où il souhaite se connecter. La partie
   <em class="replaceable"><code>servicename</code></em> est habituellement
   <code class="literal">postgres</code>, mais une autre valeur peut être sélectionnée
   via le paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-KRBSRVNAME">krbsrvname</a> de
   <span class="application">libpq</span>. La partie
   <em class="replaceable"><code>hostname</code></em> est le nom d'hôte complètement qualifié
   auquel <span class="application">libpq</span> se connecte. Le nom de royaume est
   le royaume préféré indiqué dans le fichier de configuration Kerberos
   accessible au client.
  </p><p>
   Le client aura aussi un nom de principal pour sa propre identité (et il
   doit avoir un ticket valide pour ce principal). Pour utiliser
   <span class="productname">GSSAPI</span> pour l'authentification, le principal du
   client doit être associé avec un nom d'utilisateur de base
   <span class="productname">PostgreSQL</span>. Le fichier de configuration
   <code class="filename">pg_ident.conf</code> peut être utilisé pour établir une
   correspondance entre les principaux et les noms d'utilisateurs. Par
   exemple, <code class="literal">pgusername@realm</code> pourrait correspondre à
   <code class="literal">pgusername</code>. De la même façon, vous pouvez utiliser le
   principal complet <code class="literal">username@realm</code> comme nom de rôle dans
   <span class="productname">PostgreSQL</span> sans aucune correspondance.
  </p><p>
   <span class="productname">PostgreSQL</span> supporte aussi la correspondance
   entre principaux de clients et noms d'utilisateur en supprimant le royaume
   du principal. Cette méthode est supportée pour des
   raisons de compatibilité ascendante et est fortement déconseillé car il
   est ensuite impossible de distinguer différents utilisateurs avec le même
   nom d'utilisateur mais un domaine différent. Pour l'activer, configurez
   <code class="literal">include_realm</code> à 0. Pour des installations simples à un
   seul royaume, le faire en combinant avec la configuration du paramètre
   <code class="literal">krb_realm</code> (qui vérifie que le royaume du principal
   correspond exactement à ce qui est dans le paramètre
   <code class="literal">krb_realm</code>) est toujours sécurisé mais cette approche
   offre moins de possibilités en comparaison à la spécification d'une
   correspondance explicite.
  </p><p>
   L'emplacement du fichier keytab du serveur est indiqué grâce au paramètre
   de configuration <a class="xref" href="runtime-config-connection.html#GUC-KRB-SERVER-KEYFILE">krb_server_keyfile</a>. Pour des raisons
   de sécurité, il est recommandé d'utiliser un fichier de clés séparé pour
   <span class="productname">PostgreSQL</span> uniquement plutôt que d'autoriser le
   serveur à lire le fichier keytab du système. Assurez-vous que le fichier
   keytab du serveur est lisible (et de préférence seulement lisible, pas
   modifiable) par le compte serveur <span class="productname">PostgreSQL</span>
   (voir aussi <a class="xref" href="postgres-user.html" title="19.1. Compte utilisateur PostgreSQL">Section 19.1</a>).
  </p><p>
   Le fichier de clés est généré en utilisant le logiciel Kerberos ; voir
   la documentation de Kerberos pour plus de détails. L'exemple suivant montre
   comment le faire en utilisant l'outil <span class="application">kadmin</span> des
   implémentations compatibles MIT de Kerberos 5 :
   </p><pre class="screen">
<code class="prompt">kadmin% </code><strong class="userinput"><code>addprinc -randkey postgres/server.my.domain.org</code></strong>
<code class="prompt">kadmin% </code><strong class="userinput"><code>ktadd -k krb5.keytab postgres/server.my.domain.org</code></strong>
   </pre><p>
  </p><p>
   Les options d'authentification suivantes sont supportées pour
   la méthode d'authentification <span class="productname">GSSAPI</span> :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">include_realm</code></span></dt><dd><p>
       Si configuré à 0, le nom du royaume provenant du principal de
       l'utilisateur authentifié est supprimé avant d'être passé à la
       correspondance du nom d'utilisateur (<a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a>). Ceci n'est pas conseillé mais reste
       disponible principalement pour des raisons de compatibilité ascendante
       car ce n'est pas sûr dans des environnements avec plusieurs royaumes
       sauf si <code class="literal">krb_realm</code> est aussi utilisé. Il est
       recommandé de laisser <code class="literal">include_realm</code> configurer à sa
       valeur par défaut et de fournir une correspondance explicite dans
       <code class="filename">pg_ident.conf</code> pour convertir les noms de principaux
       en noms d'utilisateurs <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="literal">compat_realm</code></span></dt><dd><p>
       Si configuré à 1, le nom, compatible SAM, du domaine (aussi connu en
       tant que nom NetBIOS) est utilisé pour l'option
       <code class="literal">include_realm</code>. C'est la valeur par défaut. Si
       configuré à 0, le vrai nom de royaume provenant de nom du principal
       Kerberos est utilisé.
      </p><p>
       Ne désactivez pas cette option sauf si votre serveur est exécuté sous
       un compte domaine (ceci inclut les comptes de service virtuels sur un
       système membre du domaine) et si tous les clients s'authentifiant via
       SSPI utilisent aussi des comptes domaines. Dans le cas contraire,
       l'authentification va échouer.
      </p></dd><dt><span class="term"><code class="literal">upn_username</code></span></dt><dd><p>
       Si cette option est activée avec <code class="literal">compat_realm</code>, le
       nom de l'utilisateur provenant du UPN Kerberos est utilisé pour
       l'authentification. Si elle est désactivée (par défaut), le nom
       d'utilisateur provenant de l'UPN Kerberos est utilisé pour
       l'authentification. Si elle est désactivée (par défaut), le nom
       d'utilisateur compatible SAM est utilisé. Par défaut, ces deux noms
       sont identiques pour les nouveaux comptes utilisateurs.
      </p><p>
       Notez que <span class="application">libpq</span> utilise le nom compatible SAM
       si aucun nom d'utilisateur explicite n'est spécifié. Si vous utilisez la
       <span class="application">libpq</span> ou un connecteur basé sur cette
       bibliothèque, vous devriez laisser cette option désactivée ou indiquer
       explicitement le nom d'utilisateur dans la chaîne de connexion.
      </p></dd><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Permet la mise en correspondance entre les principaux clients et les
       noms d'utilisateurs de base. Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a>
       pour plus de détails. Pour un principal GSSAPI/Kerberos, tel que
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
  </p><p>
   En plus de ces paramètres, qui peuvent être différents pour différentes
   entrées <code class="filename">pg_hba.conf</code>, il existe le paramètre serveur de
   configuration <a class="xref" href="runtime-config-connection.html#GUC-KRB-CASEINS-USERS">krb_caseins_users</a>. S'il est configuré à
   true, les principaux clients sont comparés aux entrées de la carte
   utilisateurs, sans attention à la casse. Si <code class="literal">krb_realm</code>
   est configuré, il est aussi comparé sans attention à la casse.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="auth-password.html" title="21.5. Authentification par mot de passe"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.5. Authentification par mot de passe</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/gssapi-auth.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sspi-auth.html" title="21.7. Authentification SSPI">21.7. Authentification SSPI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/gssapi-auth.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
