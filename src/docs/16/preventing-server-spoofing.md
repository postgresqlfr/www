<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.7. Empêcher l'usurpation de serveur (spoofing)</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="upgrading.html" title="19.6. Mise à jour d'une instance PostgreSQL" /><link rel="next" href="encryption-options.html" title="19.8. Options de chiffrement" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Empêcher l'usurpation de serveur (spoofing)</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="upgrading.html" title="19.6. Mise à jour d'une instance PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="encryption-options.html" title="19.8. Options de chiffrement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.6. Mise à jour d'une instance <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.8. Options de chiffrement</td></tr></table></div><div class="sect1" id="PREVENTING-SERVER-SPOOFING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.7. Empêcher l'usurpation de serveur (spoofing) <a href="#PREVENTING-SERVER-SPOOFING" class="id_link">#</a></h2></div></div></div><a id="id-1.6.6.10.2" class="indexterm"></a><p>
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
</p></div></div></body></html>