---
title: "21.11. Authentification RADIUS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification RADIUS</span><div class="supported-versions">Supported Versions: <a href="../18/auth-radius.html">18</a> / <a href="../17/auth-radius.html">17</a> / <a href="../16/auth-radius.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="auth-ldap.html" title="21.10. Authentification LDAP"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.10. Authentification LDAP</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/auth-radius.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-cert.html" title="21.12. Authentification de certificat">21.12. Authentification de certificat <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.11\. Authentification RADIUS { id="AUTH-RADIUS" }

<div class="pgContent"><a id="id-1.6.8.18.2" class="indexterm"></a><p>
   Cette méthode d'authentification opère de façon similaire à
   <code class="literal">password</code> sauf qu'il existe la méthode RADIUS pour la
   vérification du mot de passe. RADIUS est seulement utilisé pour valider
   des pairs nom utilisateur / mot de passe. Du coup, l'utilisateur doit déjà
   exister dans la base de données avant que RADIUS puisse être utilisé pour
   l'authentification.
  </p><p>
   Lors de l'utilisation de l'authentification RADIUS, un message de demande
   d'accès (<span class="foreignphrase"><em class="foreignphrase">Access Request</em></span>) sera envoyé au
   serveur RADIUS configuré. Cette demande sera du type
   <span class="quote">« <span class="quote">authentification seule</span> »</span> (<code class="literal">Authenticate
    Only</code>) et incluera les paramètres pour le nom de l'utilisateur,
   son mot de passe (chiffré) et un identifiant NAS (<code class="literal">NAS
    Identifier</code>). La demande sera chiffrée en utilisant un secret
   partagé avec le serveur. Le serveur RADIUS répond à cette demande avoir
   soit <code class="literal">Access Accept</code> soit <code class="literal">Access
    Reject</code>. Il n'y a pas de support des comptes RADIUS.
  </p><p>
   Plusieurs serveurs RADIUS peuvent être spécifiés, auquel cas ils seront
   testés de manière séquentielle. Si une réponse négative est reçue d'un
   serveur, l'authentification échouera. Si aucune réponse n'est reçue, le
   serveur qui suit dans la liste sera essayé. Pour spécifier plusieurs
   serveurs, séparez les noms de serveurs par des virgules et placez la liste
   entre guillemets double. Si plusieurs serveurs sont spécifiés, toutes les
   autres options RADIUS peuvent également être indiquées en tant que liste
   séparée par des virgules, pour s'appliquer individuellement à chaque
   serveur. Elles peuvent également être spécifiées indépendemment. Dans ce
   cas, elles seront appliquées à tous les serveurs.
  </p><p>
   Les options de configuration suivantes sont supportées par RADIUS :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">radiusservers</code></span></dt><dd><p>
       Les noms DNS et/ou adresses IP des serveurs RADIUS pour
       l'authentification. Ce paramètre est requis.
      </p></dd><dt><span class="term"><code class="literal">radiussecrets</code></span></dt><dd><p>
       Les secrets partagés utilisés lors de discussions sécurisées avec les
       serveurs RADIUS. Il doit y avoir exactement la même valeur sur le
       serveur PostgreSQL et sur le serveur RADIUS. Il est recommandé
       d'utiliser une chaîne d'au moins 16 caractères. Ce paramètre est
       requis.
       </p><div class="note"><h3 class="title">Note</h3><p>
         Le vecteur de chiffrement utilisé sera un chiffrement fort seulement
         si <span class="productname">PostgreSQL</span> a été compilé avec le
         support d'<span class="productname">OpenSSL</span>. Dans les autres cas,
         la transmission au serveur RADIUS peut seulement être considérée
         comme caché, et non pas sécurisé, et des mesures de sécurité
         externes doivent être appliquées si nécessaire.
        </p></div><p>
      </p></dd><dt><span class="term"><code class="literal">radiusports</code></span></dt><dd><p>
       Les numéros de port sur les serveurs RADIUS pour la connexion. Si aucun
       port n'est indiqué, le port RADIUS par défaut (<code class="literal">1812</code>)
       sera utilisé.
      </p></dd><dt><span class="term"><code class="literal">radiusidentifiers</code></span></dt><dd><p>
       Les chaînes à utiliser comme identifiants NAS (<code class="literal">NAS
        Identifier</code>) dans les demandes RADIUS. Ce paramètre peut être
       utilisé, par exemple, pour identifier l'instance auquel l'utilisateur
       tente de se connecter. C'est utilisable pour des vérifications sur les
       serveurs RADIUS. Si aucune identifiant n'est spécifié, la valeur par
       défaut, <code class="literal">postgresql</code>, sera utilisée.
      </p></dd></dl></div><p>
  </p><p>
   S'il est nécessaire d'avoir une virgule ou un espace blanc dans la valeur
   d'un paramètre RADIUS, ceci peut se faire en entourant la valeur de
   guillemets doubles, mais ceci peut devenir compliqué car deux niveaux de
   guillemets doubles sont maintenant nécessaires. Voici un exemple d'espace
   bland dans les chaînes de secret RADIUS :
   </p><pre class="programlisting">
host ... radius radiusservers="server1,server2" radiussecrets="""secret one"",""secret two"""
   </pre><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="auth-ldap.html" title="21.10. Authentification LDAP"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.10. Authentification LDAP</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 21. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/auth-radius.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-cert.html" title="21.12. Authentification de certificat">21.12. Authentification de certificat <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/auth-radius.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/appendix-obsolete-auth-radius.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
