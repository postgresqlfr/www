---
title: "20.5. Authentification par mot de passe"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification par mot de passe</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/auth-password.html">17</a> / <a href="../16/auth-password.html">16</a> / <a href="../15/auth-password.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="auth-trust.html" title="20.4. Authentification trust"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.4. Authentification trust</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-password.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gssapi-auth.html" title="20.6. Authentification GSSAPI">20.6. Authentification GSSAPI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 20\.5\. Authentification par mot de passe { id="AUTH-PASSWORD" }

<div class="pgContent"><a id="id-1.6.7.12.2" class="indexterm"></a><a id="id-1.6.7.12.3" class="indexterm"></a><a id="id-1.6.7.12.4" class="indexterm"></a><a id="id-1.6.7.12.5" class="indexterm"></a><p>
   Il existe plusieurs méthodes d'authentification basées sur un mot de passe.
   Ces méthodes opèrent de façon similaire mais diffèrent sur la façon dont les
   mots de passe des utilisateurs sont enregistrés sur le serveur et comment le
   mot de passe fourni par un client est envoyé au serveur.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">scram-sha-256</code></span></dt><dd><p>
      La méthode <code class="literal">scram-sha-256</code> réalise une
      authentification SCRAM-SHA-256, tel qu'elle est décrite dans la <a class="ulink" href="https:///datatracker.ietf.org/doc/html/rfc7677" target="_top">RFC 7677</a>. Il s'agit
      d'un système de question/réponse qui empêche la récupération du mot de
      passe sur des connexions non sécurisées et supporte l'enregistrement
      des mots de passe sur le serveur avec un hachage cryptographique
      normalement sécurisé.
     </p><p>
      C'est actuellement la méthode interne la plus sécurisée, mais elle
      n'est pas supportée par les anciennes bibliothèques clients.
     </p></dd><dt><span class="term"><code class="literal">md5</code></span></dt><dd><p>
      La méthode <code class="literal">md5</code> utilise un mécanisme de
      question/réponse moins sécurisé. Il empêche la récupération du mot de
      passe et évite d'enregistrer les mots de passe en clair sur le serveur,
      mais ne fournit aucune protection si l'attaquant réussit à voler le mot
      de passe haché du serveur. De plus, l'algorithme de hachage MD5 n'est
      plus considéré de nos jours comme suffisamment sécurisé avec des
      attaques déterminées.
     </p><p>
      Pour faciliter la transition de la méthode <code class="literal">md5</code> à la
      méthode SCRAM, si <code class="literal">md5</code> est indiqué comme méthode
      d'authentification dans <code class="filename">pg_hba.conf</code> mais que le
      mot de passe de l'utilisateur sur le serveur est chiffré avec SCRAM
      (voir ci-dessous), l'authentification SCRAM est automatiquement
      utilisée à la place.
     </p><div class="warning"><h3 class="title">Avertissement</h3><p>
       La prise en charge des mots de passe chiffrés avec MD5 est obsolète et
       sera supprimée dans une future version de <span class="productname">PostgreSQL</span>.
       Se référer au texte ci-dessous pour les détails sur la migration vers
       un autre type de mot de passe.
      </p></div></dd><dt><span class="term"><code class="literal">password</code></span></dt><dd><p>
      La méthode <code class="literal">password</code> envoie le mot de passe en clair
      et est de ce fait vulnérable aux attaques de type
      <span class="quote">« <span class="quote">sniffing</span> »</span>. Elle doit être évitée chaque fois que
      possible. Si la connexion est protégée par le chiffrage SSL, alors
      <code class="literal">password</code> peut être utilisé de façon sécurisée. (Ceci
      étant dit, l'authentification par certificat SSL serait un meilleur
      choix en cas d'utilisation de SSL).
     </p></dd></dl></div><p>
   Les mots de passe <span class="productname">PostgreSQL</span> sont distincts des
   mots de passe du système d'exploitation. Le mot de passe de chaque
   utilisateur est enregistré dans le catalogue système
   <code class="literal">pg_authid</code>. Ils peuvent être gérés avec les commandes
   SQL <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a> et <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a>.
   Ainsi, par exemple, <strong class="userinput"><code>CREATE ROLE foo WITH LOGIN PASSWORD
    'secret';</code></strong> ou la méta-commande <code class="literal">\password</code> de
   <span class="application">psql</span>. Si aucun mot de passe n'est enregistré
   pour un utilisateur, le mot de passe enregistré est nul et
   l'authentification par mot de passe échoue systématiquement pour cet
   utilisateur.
  </p><p>
   La disponibilité des différentes méthodes d'authentification basées sur
   des mots de passe dépend de comment un mot de passe utilisateur est
   chiffré sur le serveur (ou haché pour être plus précis). Ceci est contrôlé
   par le paramètre de configuration <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a> au moment où le mot de passe est
   configuré. Si un mot de passe est chiffré en utilisant le paramètre
   <code class="literal">scram- sha-256</code>, alors il peut être utilisé par les
   méthodes d'authentification <code class="literal">scram-sha-256</code> et
   <code class="literal">password</code> (mais la transmission du mot de passe sera en
   clair dans ce dernier cas). La méthode d'authentification
   <code class="literal">md5</code> sera automatiquement basculée vers la méthode
   <code class="literal">scram-sha-256</code> dans ce cas, comme expliqué ci-dessus,
   donc cela fonctionnera aussi. Si un mot de passe était chiffré en
   utilisant la configuration <code class="literal">md5</code>, alors il peut seulement
   être utilisé pour les méthodes d'authentification <code class="literal">md5</code>
   et <code class="literal">password</code> (de nouveau, avec le mot de passe transmis
   en clair dans ce dernier cas). (Les anciennes versions de PostgreSQL
   supportaient le stockage en clair du mot de passe sur le serveur. Ceci
   n'est plus possible.) Pour vérifier les hachages de mot de passe
   actuellement enregistrés, voir le catalogue système
   <code class="literal">pg_authid</code>.
  </p><p>
   Pour mettre à jour une installation existante de <code class="literal">md5</code>
   vers <code class="literal">scram-sha-256</code>, après s'être assuré que toutes les
   bibliothèques courantes sont suffisamment récentes pour supporter SCRAM,
   configurez <code class="literal">password_encryption = 'scram-sha-256'</code> dans
   <code class="filename">postgresql.conf</code>, demandez à chaque utilisateur de
   configurer un nouveau mot de passe, et modifiez la méthode
   d'authentification dans <code class="filename">pg_hba.conf</code> avec
   <code class="literal">scram-sha-256</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="auth-trust.html" title="20.4. Authentification trust"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.4. Authentification trust</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-password.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gssapi-auth.html" title="20.6. Authentification GSSAPI">20.6. Authentification GSSAPI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/auth-password.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
