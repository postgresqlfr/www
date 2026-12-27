---
title: "19.7. Empêcher l'usurpation de serveur (spoofing)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Empêcher l'usurpation de serveur (spoofing)</span><div class="supported-versions">Supported Versions: <a href="../18/preventing-server-spoofing.html">18</a> / <a href="../17/preventing-server-spoofing.html">17</a> / <a href="../16/preventing-server-spoofing.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="upgrading.html" title="19.6. Mise à jour d'une instance PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="encryption-options.html" title="19.8. Options de chiffrement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.6. Mise à jour d'une instance <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.8. Options de chiffrement</td></tr></table></div></div>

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
Pour éviter l'usurpation avec SSL, le serveur doit être configuré
pour accepter les connexions <code class="literal">hostssl</code>
(<a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a>)
et avoir des fichiers SSL clé et certificat
(<a class="xref" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL">Section 19.9</a>). Le client TCP
doit se connecter en utilisant <code class="literal">sslmode='verify-ca'</code> ou
<code class="literal">verify-full</code> et le fichier certificat root approprié
doit y être installé (<a class="xref" href="libpq-ssl.html#LIBQ-SSL-CERTIFICATES" title="34.19.1. Vérification par le client du certificat serveur">Section 34.19.1</a>).
</p><p>
Pour éviter l'usurpation avec GSSAPI, le serveur doit être configuré
pour n'accepter que les connexions <code class="literal">hostgssenc</code>
(<a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a>) et l'authentification
<code class="literal">gss</code> avec elles.
Le client TCP doit se connecter en utilisant <code class="literal">gssencmode=require</code>.
</p></div>
