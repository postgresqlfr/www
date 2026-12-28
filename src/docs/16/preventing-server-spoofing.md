---
title: "19.7. Empêcher l'usurpation de serveur (spoofing)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Empêcher l'usurpation de serveur (spoofing)</span><div class="supported-versions">Supported Versions: <a href="../18/preventing-server-spoofing.html">18</a> / <a href="../17/preventing-server-spoofing.html">17</a> / <strong>16</strong> / <a href="../15/preventing-server-spoofing.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="upgrading.html" title="19.6. Mise à jour d&#x27;une instance PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.6. Mise à jour d&#x27;une instance PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/preventing-server-spoofing.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="encryption-options.html" title="19.8. Options de chiffrement">19.8. Options de chiffrement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.7\. Empêcher l'usurpation de serveur (spoofing) { id="PREVENTING-SERVER-SPOOFING" }

<div class="pgContent"><a id="id-1.6.6.10.2" class="indexterm"></a><p>
Quand le serveur est en cours d'exécution, un utilisateur mal intentionné ne
peut pas interférer dans les communications client/serveur. Néanmoins,
quand le serveur est arrêté, un utilisateur local peut usurper le rôle du serveur
normal en lançant son propre serveur. Le serveur usurpateur pourrait lire
les mots de passe et les requêtes envoyés par les clients, mais ne pourrait
pas renvoyer de données car le répertoire <code class="varname">PGDATA</code> est
toujours sécurisé grâce aux droits d'accès du répertoire. L'usurpation
est possible parce que tout utilisateur peut lancer un serveur de bases
de données ; un client ne peut pas identifier un serveur invalide
sauf s'il est configuré spécialement.
</p><p>
Un moyen d'empêcher les serveurs d'usurper des
connexions <code class="literal">local</code>es est d'utiliser un répertoire de
socket de domaine Unix (<a class="xref" href="runtime-config-connection.html#GUC-UNIX-SOCKET-DIRECTORIES">unix_socket_directories</a>) qui
n'a un droit en écriture que pour un utilisateur local de
confiance. Ceci empêche un utilisateur mal intentionné de créer son
propre fichier socket dans ce répertoire. Si vous craignez que
certaines applications puissent encore référencer
<code class="filename">/tmp</code> pour le fichier socket et, du coup, être
vulnérable au <span class="quote">« <span class="quote">spoofing</span> »</span>, créez un lien
symbolique <code class="filename">/tmp/.s.PGSQL.5432</code> pointant vers le fichier
socket déplacé. Vous pourriez alors avoir besoin de modifier votre script
de nettoyage de <code class="filename">/tmp</code> pour empêcher la suppression du
lien symbolique.
</p><p>
Une autre option pour les connexions de type <code class="literal">local</code> est que
les clients utilisent <a class="link" href="libpq-connect.html#LIBPQ-CONNECT-REQUIREPEER"><code class="literal">requirepeer</code></a>
pour indiquer un propriétaire précis du processus serveur connecté au socket.
</p><p>
Pour éviter l'usurpation sur les connexions TCP, utilisez des certificats SSL,
et assurez-vous que les clients vérifient le certificat du serveur,
ou bien utilisez le chiffrage GSSAPI (ou les deux, s'il s'agit de connexions
séparées).
</p><p>
   Pour éviter l'usurpation avec SSL, le serveur doit être configuré pour
   accepter les connexions <code class="literal">hostssl</code> (<a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a>) et avoir des fichiers SSL clé et certificat
   (<a class="xref" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL">Section 19.9</a>). Le client TCP doit se connecter en utilisant
   <code class="literal">sslmode='verify-ca'</code> ou <code class="literal">verify-full</code> et
   le fichier certificat racine approprié doit y être installé (<a class="xref" href="libpq-ssl.html#LIBQ-SSL-CERTIFICATES" title="34.19.1. Vérification par le client du certificat serveur">Section 34.19.1</a>). Sinon, l'<a class="link" href="libpq-connect.html#LIBPQ-CONNECT-SSLROOTCERT">ensemble CA du système</a>, tel que
   défini par l'implémentation SSL, peut être utilisé avec
   <code class="literal">sslrootcert=system</code> ; dans ce cas,
   <code class="literal">sslmode=verify-full</code> est forcé pour la sécurité car il est
   généralement trivial d'obtenir des certificats qui ont été signés par un CA
   public.
  </p><p>
   Pour éviter l'usurpation de serveur lors de l'utilisation de l'authentification
   <a class="link" href="auth-password.html" title="21.5. Authentification par mot de passe">scram-sha-256</a> sur un réseau, vous devez
   vous assurer que vous vous connectez au serveur en utilisant SSL et une des
   méthodes anti-usurpation décrites dans le paragraphe précédent. De plus,
   l'implémentation SCRAM dans
   <span class="application">libpq</span> ne peut pas protéger l'échange entier
   d'authentification mais, utiliser le paramètre de connexion
   <code class="literal">channel_binding=require</code> atténue le risque d'usurpation du
   serveur. Un attaquant qui utilise un serveur pour intercepter un échange
   SCRAM peut utiliser une analyse hors ligne pour déterminer potentiellement
   le mot de passe haché du client.
</p><p>
Pour éviter l'usurpation avec GSSAPI, le serveur doit être configuré
pour n'accepter que les connexions <code class="literal">hostgssenc</code>
(<a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a>) et l'authentification
<code class="literal">gss</code> avec elles.
Le client TCP doit se connecter en utilisant <code class="literal">gssencmode=require</code>.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="upgrading.html" title="19.6. Mise à jour d&#x27;une instance PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.6. Mise à jour d&#x27;une instance PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/preventing-server-spoofing.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="encryption-options.html" title="19.8. Options de chiffrement">19.8. Options de chiffrement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/preventing-server-spoofing.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
