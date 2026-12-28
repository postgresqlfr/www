---
title: "21.8. Authentification fondée sur ident"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification fondée sur ident</span><div class="supported-versions">Supported Versions: <a href="../18/auth-ident.html">18</a> / <a href="../17/auth-ident.html">17</a> / <strong>16</strong> / <a href="../15/auth-ident.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sspi-auth.html" title="21.7. Authentification SSPI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.7. Authentification SSPI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/auth-ident.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-peer.html" title="21.9. Authentification Peer">21.9. Authentification Peer <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.8\. Authentification fondée sur ident { id="AUTH-IDENT" }

<div class="pgContent"><a id="id-1.6.8.15.2" class="indexterm"></a><p>
   La méthode d'authentification ident fonctionne en obtenant le nom
   de l'opérateur du système depuis le serveur ident distant et en l'appliquant comme
   nom de l'utilisateur de la base de données (et après une éventuelle mise en
   correspondance). Cette méthode n'est supportée que pour les connexions TCP/IP.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Lorsqu'ident est spécifié pour une connexion locale (c'est-à-dire
    non TCP/IP), l'authentification peer (voir <a class="xref" href="auth-peer.html" title="21.9. Authentification Peer">Section 21.9</a>)
    lui est automatiquement substituée.
   </p></div><p>
   Les options de configuration suivantes sont supportées pour
   <code class="literal">ident</code> :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Permet la mise en correspondance entre les noms système et base de données.
       Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour plus de détails.
      </p></dd></dl></div><p>
  </p><p>
   Le <span class="quote">« <span class="quote">protocole d'identification</span> »</span> est décrit dans la
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc1413" target="_top">RFC 1413</a>.
   Théoriquement, chaque système
   d'exploitation de type Unix contient un serveur ident
   qui écoute par défaut sur le port TCP 113. La fonctionnalité basique
   d'un serveur ident est de répondre aux questions telles que :
   <span class="quote">« <span class="quote">Quel utilisateur a initié la connexion qui sort du port
    <em class="replaceable"><code>X</code></em> et se connecte à mon port
    <em class="replaceable"><code>Y</code></em>?</span> »</span>.
   Puisque <span class="productname">PostgreSQL</span> connaît
   <em class="replaceable"><code>X</code></em> et <em class="replaceable"><code>Y</code></em> dès lors
   qu'une connexion physique est établie, il peut interroger le serveur
   ident de l'hôte du client qui se connecte et peut ainsi théoriquement
   déterminer l'utilisateur du système d'exploitation pour n'importe quelle
   connexion.
  </p><p>
   Le revers de cette procédure est qu'elle dépend de l'intégrité du
   client : si la machine cliente est douteuse ou compromise, un attaquant
   peut lancer n'importe quel programme sur le port 113 et retourner un nom
   d'utilisateur de son choix. Cette méthode d'authentification n'est, par
   conséquent, appropriée que dans le cas de réseaux fermés dans lesquels
   chaque machine cliente est soumise à un contrôle strict et dans lesquels
   les administrateurs système et de bases de données opèrent en étroite
   collaboration. En d'autres mots, il faut pouvoir faire confiance à la
   machine hébergeant le serveur d'identification. Cet avertissement doit
   être gardé à l'esprit :
   </p><div class="blockquote"><table border="0" class="blockquote" style="width: 100%; cellspacing: 0; cellpadding: 0;" summary="Block quote"><tr><td width="10%" valign="top"> </td><td width="80%" valign="top"><p>
     Le protocole d'identification n'a pas vocation à être un protocole
     d'autorisation ou de contrôle d'accès.
    </p></td><td width="10%" valign="top"> </td></tr><tr><td width="10%" valign="top"> </td><td colspan="2" align="right" valign="top">--<span class="attribution">RFC 1413</span></td></tr></table></div><p>
  </p><p>
   Certains serveurs ident ont une option non standard qui chiffre le nom de
   l'utilisateur retourné à l'aide d'une clé connue du seul administrateur
   de la machine dont émane la connexion. Cette option <span class="emphasis"><em>ne
    doit pas</em></span> être employée lorsque le serveur ident est utilisé avec
   <span class="productname">PostgreSQL</span> car <span class="productname">PostgreSQL</span>
   n'a aucun moyen de déchiffrer la chaîne renvoyée pour déterminer le nom réel
   de l'utilisateur.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sspi-auth.html" title="21.7. Authentification SSPI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.7. Authentification SSPI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/auth-ident.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-peer.html" title="21.9. Authentification Peer">21.9. Authentification Peer <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/auth-ident.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
