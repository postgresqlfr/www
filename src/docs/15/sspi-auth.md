---
title: "21.7. Authentification SSPI"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification SSPI</span><div class="supported-versions">Supported Versions: <a href="../18/sspi-auth.html">18</a> / <a href="../17/sspi-auth.html">17</a> / <a href="../16/sspi-auth.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="gssapi-auth.html" title="21.6. Authentification GSSAPI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.6. Authentification GSSAPI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sspi-auth.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-ident.html" title="21.8. Authentification fondée sur ident">21.8. Authentification fondée sur ident <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.7\. Authentification SSPI { id="SSPI-AUTH" }

<div class="pgContent"><a id="id-1.6.8.14.2" class="indexterm"></a><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="gssapi-auth.html" title="21.6. Authentification GSSAPI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.6. Authentification GSSAPI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sspi-auth.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-ident.html" title="21.8. Authentification fondée sur ident">21.8. Authentification fondée sur ident <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sspi-auth.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
